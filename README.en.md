# PH-SR Studio

[简体中文](README.md) · **English** · [Download for Windows](https://github.com/ppph-studio/open-jasna-ltx/releases/tag/v1.0.0) · [Hugging Face](https://huggingface.co/ppphhh26/PH-SR-Studio/blob/main/README.en.md)

PH-SR Studio reconstructs pixelated regions in videos locally. Open Source runs in the Windows app or [ComfyUI](ComfyUI/PH-SR-Hand-ComfyUI) without activation. Activate Latest in the Windows app.

## Comparisons

Each clip shows the original, the pixelated input and the two editions side by side. The rows show small, medium and large mosaic areas. Select a thumbnail to open the video.

| Hand | Feet |
|:---:|:---:|
| [![Hand](web/examples/hand.jpg)](web/examples/hand.mp4) | [![Feet](web/examples/testcase.jpg)](web/examples/testcase.mp4) |
| [Play comparison](web/examples/hand.mp4) · [Full resolution](https://github.com/ppph-studio/open-jasna-ltx/releases/download/v1.0.0/PH-SR-Hand-Comparison.mp4) | [Play comparison](web/examples/testcase.mp4) · [Full resolution](https://github.com/ppph-studio/open-jasna-ltx/releases/download/v1.0.0/PH-SR-Feet-Comparison.mp4) |

## What improves in Latest?

- **Finer detail.** Compared with Open Source, Latest separates closely spaced contours more clearly and better reproduces subtle shading around fingertips and joints.
- **More consistent results across inputs.** In these two clips, Latest generally stayed closer to the original outlines and shading as the mosaic block size and coverage changed.

Both editions use the same pixelated input. AI-generated details can differ from the original.

## Windows quick start

[Windows x64 client](https://github.com/ppph-studio/open-jasna-ltx/releases/tag/v1.0.0) · [Video tutorial · 2 min 23 sec](web/tutorial/PH-SR-Studio-EN.mp4) · [1080p download](https://github.com/ppph-studio/open-jasna-ltx/releases/download/v1.0.0/PH-SR-Studio-EN.mp4)

[![Windows setup](web/tutorial/PH-SR-Studio-EN.jpg)](web/tutorial/PH-SR-Studio-EN.mp4)

1. Use 64-bit Windows with a CUDA-capable NVIDIA GPU. Allow 17 GiB of storage for the models.
2. Extract the app and run `PH-SR Studio.exe`. Check the selected GPU, choose an edition and click **Download**.
3. Open Studio, drag in a video and try a five-second preview.

Latest requires a compatible TPM 2.0 and device certificate. Activate online once under **Latest → License**. You can then verify your license offline on the same PC and Windows account.

The app downloads the selected [model files](https://huggingface.co/ppphhh26/PH-SR-Studio/tree/main) on first use. If you prefer ZIP, [download it from Hugging Face](https://huggingface.co/ppphhh26/PH-SR-Studio/resolve/main/client/PH-SR-Studio-Windows.zip?download=true).

## ComfyUI Open Source

[Download workflow and custom nodes](https://github.com/ppph-studio/open-jasna-ltx/releases/download/v1.0.0/PH-SR-Hand-ComfyUI.zip) · [Setup guide](ComfyUI/PH-SR-Hand-ComfyUI/README.md) · [Input clip](ComfyUI/PH-SR-Hand-ComfyUI/input/PH-SR-Hand.mp4) · [Full output](ComfyUI/PH-SR-Hand-ComfyUI/output/PH-SR-Hand-Result.mp4)

[![Compare the input and the output](ComfyUI/PH-SR-Hand-ComfyUI/output/PH-SR-Hand-Compare.jpg)](ComfyUI/PH-SR-Hand-ComfyUI/output/PH-SR-Hand-Compare.mp4)

The hand example includes the workflow, custom nodes, fixed conditioning, crop coordinates and reference videos. Reuse the three Studio Open Source model files or follow the Hugging Face links in the setup guide.

## License

PH-SR Studio modified and packaged these derivatives of LTX-2.x by Lightricks Ltd.
The [LTX-2.x Community License Agreement](LTX-LICENSE.txt), including Section 4 and
Attachment A in full, governs use and redistribution. Commercial Entities
as defined in that agreement must obtain a separate paid license from Lightricks
before use except as provided in Section 2.2.

## Support this project to get the Latest edition

[Afdian](https://afdian.com/a/ppphhh-lab/plan)　·　[UniFans](https://app.unifans.io/c/ppphhh___)　·　[Ko-fi](https://ko-fi.com/ppphhhlab)

**Activation code delivery**　Automatic delivery is not yet available on any of these platforms. The author will send your activation code manually **within 24 hours** of successful payment.
