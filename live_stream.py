"""Send a recording to a KugelAudio Clarity endpoint at live speed and save the cleaned audio.

Python 3.12 or newer:
    pip install boto3 "aws-sdk-sagemaker-runtime-http2[awscrt]==0.14.0"
    python live_stream.py <endpoint name> samples/noisy.wav clean-live.wav

The input must be a mono, 16-bit WAV file. Use one connection per live stream.
"""

import asyncio
import contextlib
import json
import sys
import wave

import boto3
from aws_sdk_sagemaker_runtime_http2.aio.client import AsyncSageMakerRuntimeHTTP2Client
from aws_sdk_sagemaker_runtime_http2.aio.config import AsyncSageMakerRuntimeHTTP2Config
from aws_sdk_sagemaker_runtime_http2.models import (
    RequestPayloadPart,
    RequestStreamEventPayloadPart,
    ResponseStreamEventPayloadPart,
)
from smithy_http.aio.crt import AWSCRTHTTPClient

CHUNK_SECONDS = 0.1
EXTRA_SECONDS = 90  # time to connect and to receive the last audio


async def connect(endpoint_name):
    session = boto3.Session()
    if not session.region_name:
        sys.exit("Set your AWS region first, for example: export AWS_REGION=us-east-1")
    keys = session.get_credentials().get_frozen_credentials()
    config = await AsyncSageMakerRuntimeHTTP2Config.resolve(
        region=session.region_name,
        aws_access_key_id=keys.access_key,
        aws_secret_access_key=keys.secret_key,
        aws_session_token=keys.token,
        transport=AWSCRTHTTPClient(),
    )
    return await AsyncSageMakerRuntimeHTTP2Client(config).invoke_endpoint_with_bidirectional_stream(
        endpoint_name=endpoint_name,
        model_invocation_path="invocations-bidirectional-stream",
    )


async def send(stream, data):
    """Send a dict as a text message and bytes as audio."""
    text = isinstance(data, dict)
    part = RequestPayloadPart(
        bytes_=json.dumps(data).encode() if text else data,
        data_type="UTF8" if text else "BINARY",
        completion_state="COMPLETE",
    )
    await stream.input_stream.send(RequestStreamEventPayloadPart(value=part))


async def main(endpoint_name, input_file, output_file):
    with wave.open(input_file, "rb") as wav:
        if wav.getnchannels() != 1 or wav.getsampwidth() != 2:
            sys.exit("The input must be a mono, 16-bit WAV file.")
        rate = wav.getframerate()
        pcm = wav.readframes(wav.getnframes())

    stream = await connect(endpoint_name)
    ready = asyncio.Event()

    async def send_audio():
        await ready.wait()
        size = int(rate * CHUNK_SECONDS) * 2
        clock = asyncio.get_running_loop()
        started = clock.time()
        for count, start in enumerate(range(0, len(pcm), size)):
            await asyncio.sleep(started + count * CHUNK_SECONDS - clock.time())
            await send(stream, pcm[start : start + size])
        await send(stream, {"type": "end"})

    await send(
        stream,
        {
            "type": "config",
            "model": "clarity-1",
            "task": "noise_removal",
            "sample_rate_hz": rate,
            "encoding": "pcm_s16le",
        },
    )
    sender = asyncio.create_task(send_audio())
    clean = bytearray()
    finished = False
    try:
        async with asyncio.timeout(len(pcm) / 2 / rate + EXTRA_SECONDS):
            _, events = await stream.await_output()
            async for event in events:
                if not isinstance(event, ResponseStreamEventPayloadPart):
                    raise RuntimeError(f"The stream failed: {event}")
                if event.value.data_type == "BINARY":
                    clean += event.value.bytes_
                    continue
                message = json.loads(event.value.bytes_)
                if message["type"] == "ready":
                    ready.set()
                elif message["type"] == "done":
                    finished = True
                    break
                elif message["type"] == "error":
                    raise RuntimeError(f"Clarity refused the stream: {message}")
    finally:
        sender.cancel()
        with contextlib.suppress(Exception):
            await asyncio.wait_for(stream.close(), 5)
    if not finished:
        raise RuntimeError("The stream ended before all audio was cleaned.")

    with wave.open(output_file, "wb") as wav:
        wav.setnchannels(1)
        wav.setsampwidth(2)
        wav.setframerate(24000)
        wav.writeframes(bytes(clean))


if __name__ == "__main__":
    if len(sys.argv) != 4:
        sys.exit(__doc__)
    asyncio.run(main(*sys.argv[1:]))
