# KugelAudio Clarity: Real-Time Noise Removal

Clarity removes background noise from speech and keeps the voice, for live calls and recordings. It runs on a GPU endpoint in your own AWS account.

This repository has the sample files for the product on AWS Marketplace.

The product is not available on AWS Marketplace yet.

| File | What it is |
|---|---|
| [clarity-sample-notebook.ipynb](clarity-sample-notebook.ipynb) | Creates a GPU endpoint, cleans one file, runs one batch job and deletes what it created |
| [live_stream.py](live_stream.py) | Sends a file to a running endpoint at live speed and saves the cleaned audio |
| [samples/noisy.wav](samples/noisy.wav) | Sample input |
| [samples/clean.wav](samples/clean.wav) | Sample output |
| [clarity-third-party-notices.md](clarity-third-party-notices.md) | Third-party notices and credits |
| [clarity-training-credits.txt](clarity-training-credits.txt) | The credit for every CC BY clip used for training or validation |

## Input and output

- **Input:** a WAV file, 16-, 24- or 32-bit integer or 32-bit float, mono or stereo, 8 to 48 kHz. Content type `audio/wav`.
- **Output:** a WAV file, mono, 16-bit, 24 kHz, as long as the input.

## Live audio

Start an endpoint with the notebook, then run:

```
pip install boto3 "aws-sdk-sagemaker-runtime-http2[awscrt]==0.14.0"
export AWS_REGION=us-east-1
python live_stream.py <endpoint name> samples/noisy.wav clean-live.wav
```

It needs Python 3.12 or newer. One connection carries one live stream:

1. Send this text message first: `{"type": "config", "model": "clarity-1", "task": "noise_removal", "sample_rate_hz": 16000, "encoding": "pcm_s16le"}`. Set `sample_rate_hz` to the rate of your audio.
2. Wait for the text message `{"type": "ready"}`.
3. Send the audio as binary messages: mono, 16-bit PCM. The example sends 100 ms at a time.
4. Read the cleaned audio from the binary messages that come back: mono, 16-bit PCM, 24 kHz.
5. Send `{"type": "end"}` after the last audio and read on until the text message with type `done`. A message with type `error` says what went wrong.

## Setup help

- **Package ARN:** after you subscribe, open the product's launch page on AWS Marketplace and choose **AWS command line interface (CLI)**. Use the ARN for your region.
- **`InsufficientInstanceCapacity`:** AWS has no free GPU instance at that moment. Try again later, or use the other supported instance type or another region.

## Price

Live endpoints cost $0.002 per minute of audio. Each started minute counts as one unit; AWS calls that unit a request. A file of 3 seconds counts as 1, a file of 61 seconds as 2. Batch jobs are charged per hour. AWS charges you separately for the instance.

## Support

hello@kugelaudio.com

## License

The notebook is under the [MIT License](LICENSE). The recordings and the product have their own terms: see the [notices](clarity-third-party-notices.md) and the product page on AWS Marketplace.
