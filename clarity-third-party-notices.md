# KugelAudio Clarity: third-party notices and credits

## Included components

- **Mimi** by Kyutai, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
- **WavLM Base+** by Microsoft ([model](https://huggingface.co/microsoft/wavlm-base-plus)). Microsoft's model card links the [CC BY-SA 3.0 license](https://github.com/microsoft/UniSpeech/blob/main/LICENSE). Microsoft's [code repository](https://github.com/microsoft/unilm) states the MIT license. Nothing in our terms is meant to restrict the rights these licenses give you in the WavLM Base+ file. Microsoft's unchanged file is available at https://huggingface.co/microsoft/wavlm-base-plus/resolve/4c66d4806a428f2e922ccfa1a962776e232d487b/pytorch_model.bin
- **Qwen3-TTS 12 Hz tokenizer** by the Qwen team, Alibaba Group, [Apache License 2.0](https://www.apache.org/licenses/LICENSE-2.0).
- **flash-linear-attention** ([source](https://github.com/fla-org/flash-linear-attention)), adapted:

```text
MIT License

Copyright (c) 2023-2026 Songlin Yang, Yu Zhang, Zhiyuan Li

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
```

## Training and validation data

The recordings below were cut, resampled, changed in level and mixed to train and validate the model. None of them is included in the product.

- **Common Voice 17**, Mozilla, CC0 1.0.
- **LibriTTS-R**, Koizumi et al., [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/), https://www.openslr.org/141/. Also the source of the crowd noise we made.
- **DEMAND: a collection of multi-channel recordings of acoustic noise in diverse environments**, Joachim Thiemann, Nobutaka Ito and Emmanuel Vincent, https://doi.org/10.5281/zenodo.1227121, used under [CC BY-SA 3.0](https://creativecommons.org/licenses/by-sa/3.0/). The source page also states [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
- **FSD50K**, Eduardo Fonseca, Xavier Favory, Jordi Pons, Frederic Font and Xavier Serra, https://doi.org/10.5281/zenodo.4060432. Clips under CC BY 3.0 and CC0 1.0.
- **MUSAN**, David Snyder, Guoguo Chen and Daniel Povey, https://www.openslr.org/17/. Clips under CC BY 3.0 and in the public domain.
- **Free Music Archive**, 61 tracks under CC BY 4.0, CC BY 3.0 and CC0 1.0.
- **OpenSLR 28**, Tom Ko, Vijayaditya Peddinti, Daniel Povey, Michael Seltzer and Sanjeev Khudanpur, [Apache License 2.0](https://www.apache.org/licenses/LICENSE-2.0), https://www.openslr.org/28/. Simulated rooms only. Paper: "A study on data augmentation of reverberant speech for robust speech recognition", ICASSP 2017.

Every CC BY clip from FSD50K, MUSAN and the Free Music Archive is credited in [clarity-training-credits.txt](clarity-training-credits.txt). The file says for each clip whether it was used for training or validation.

## Sample recordings

`samples/noisy.wav`: speech from LibriTTS-R (CC BY 4.0, utterances 4446_2275_000002_000009 and 4446_2275_000016_000001), joined, resampled and mixed with [Freesound 396488](https://freesound.org/s/396488/) by macdaddyno1 (CC0 1.0).

`samples/clean.wav`: the same recording after Clarity.
