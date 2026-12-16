# KugelAudio Clarity: Real-Time Noise Removal

Clarity removes background noise from speech and keeps the voice, for live calls and recordings. It runs on a GPU endpoint in your own AWS account.

This repository has the sample files for the product on AWS Marketplace.

The product is not available on AWS Marketplace yet.

| File | What it is |
|---|---|
| [clarity-sample-notebook.ipynb](clarity-sample-notebook.ipynb) | Creates a GPU endpoint, cleans one file, runs one batch job and deletes what it created |
| [samples/noisy.wav](samples/noisy.wav) | Sample input |
| [samples/clean.wav](samples/clean.wav) | Sample output |
| [clarity-third-party-notices.md](clarity-third-party-notices.md) | Third-party notices and credits |
| [clarity-training-credits.txt](clarity-training-credits.txt) | The credit for every CC BY clip used for training or validation |

## Input and output

- **Input:** a WAV file, 16-, 24- or 32-bit integer or 32-bit float, mono or stereo, 8 to 48 kHz. Content type `audio/wav`.
- **Output:** a WAV file, mono, 16-bit, 24 kHz, as long as the input.

## Price

Live endpoints cost $0.002 per minute of audio. Each started minute counts as one unit; AWS calls that unit a request. A file of 3 seconds counts as 1, a file of 61 seconds as 2. Batch jobs are charged per hour. AWS charges you separately for the instance.

## Support

hello@kugelaudio.com

## License

The notebook is under the [MIT License](LICENSE). The recordings and the product have their own terms: see the [notices](clarity-third-party-notices.md) and the product page on AWS Marketplace.
