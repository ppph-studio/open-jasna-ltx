# PH-SR Studio

**English** · [简体中文](README.zh.md) · [Download for Windows](https://github.com/ppph-studio/open-jasna-ltx/releases/tag/v1.1.3) · [Hugging Face](https://huggingface.co/ppphhh26/PH-SR-Studio) · [HF Mirror](https://hf-mirror.com/ppphhh26/PH-SR-Studio?v=5b78551af)

PH-SR Studio is a video super-resolution model that increases the resolution of low-detail regions in videos by reconstructing edges and textures. Open Source runs in the Windows app or [ComfyUI](ComfyUI/PH-SR-Hand-ComfyUI) without activation. Activate Latest in the Windows app.

## What's new in v1.1.3

- Smoother framing when a moving region stops near the edge of the video.
- Fixed a background brightness flash that could occur when the number of regions changed or two export segments met.
- Studio now adapts how many windows it processes together to available GPU memory. On compatible GPUs it checks attention performance and accuracy before enabling the faster path.
- Studio checks available virtual memory before loading the base model and can switch to read-only loading earlier.

## Comparisons

The columns show the original, the low-resolution input, Open Source and Latest. Each animation shows five types of detail loss. The rows show small, medium and large low-resolution regions.

### Hand

![Hand](web/examples/hand.webp)

[Download full-resolution MP4](https://github.com/ppph-studio/open-jasna-ltx/releases/download/v1.0.0/PH-SR-Hand-Comparison.mp4)

### Feet

![Feet](web/examples/testcase.webp)

[Download full-resolution MP4](https://github.com/ppph-studio/open-jasna-ltx/releases/download/v1.0.0/PH-SR-Feet-Comparison.mp4)

## What improves in Latest?

- **Finer detail.** Compared with Open Source, Latest separates closely spaced contours more clearly and better reproduces subtle shading around fingertips and joints.
- **More consistent results across inputs.** In these examples, Latest generally preserves outlines and shading more accurately across different levels of detail loss and different region sizes.

Both editions use the same low-resolution input. AI-generated details can differ from the original.

## Windows quick start

[Windows x64 · v1.1.3](https://github.com/ppph-studio/open-jasna-ltx/releases/tag/v1.1.3) · [Tutorial with audio · 2 min 23 sec](https://huggingface.co/ppphhh26/PH-SR-Studio#windows-quick-start) · [Download 1080p MP4](https://github.com/ppph-studio/open-jasna-ltx/releases/download/v1.0.0/PH-SR-Studio-EN.mp4)

![Windows setup and export](web/tutorial/PH-SR-Studio-EN.webp)

**Upgrading from an earlier version?** Close Studio and extract v1.1.3 into a new folder. Copy only `engine/models` and the edition files you already have (`Free.safetensors` or `Studio.dsm`) to the same locations in the new folder. Studio verifies and reuses the models. You don’t need to download them again.

1. Use 64-bit Windows with **at least 16 GB of system RAM** and a CUDA-capable NVIDIA GPU. Studio checks VRAM separately and supports 12 GB GPUs. Allow 17 GiB of storage for the models.
2. Extract the app and run `PH-SR Studio.exe`. Check the selected GPU, choose an edition and click **Download**.
3. Open Studio, drag in a video and try a five-second preview.

**Activate Latest**　You don’t need a separate Studio account. On the PC you plan to use, select **Latest → License**, paste your code and click **Activate** while online. You can then verify your license offline on the same PC with the same Windows account.

The app downloads the selected [model files](https://huggingface.co/ppphhh26/PH-SR-Studio/tree/main) on first use. If you prefer ZIP, [download it from Hugging Face](https://huggingface.co/ppphhh26/PH-SR-Studio/resolve/main/client/PH-SR-Studio-Windows.zip?download=true&v=1.1.3).

## Report a problem

If Studio switches to a slower fallback, an amber message explains why and which method is running. You can let the job continue.

1. If a preview or export fails, try the suggestion in the status bar. If the problem persists, open **Error details** and select **Copy error report for the author**.
2. Review the copied text, then paste it into a [GitHub issue](https://github.com/ppph-studio/open-jasna-ltx/issues/new) or a new discussion in the [Hugging Face Community](https://huggingface.co/ppphhh26/PH-SR-Studio/discussions). Include the steps that led to the error and whether it happens every time.

Studio does not upload anything automatically. The report includes the settings, GPU information when available and a stack trace with private paths removed. **Open local log** shows the full traceback. The last ten error logs are in `%LOCALAPPDATA%\PH-SR Studio\Logs`. They may contain file names and paths. Keep them private and never post activation codes or license files.

## ComfyUI Open Source

[Download workflow and custom nodes](https://github.com/ppph-studio/open-jasna-ltx/releases/download/v1.0.0/PH-SR-Hand-ComfyUI.zip) · [Setup guide](ComfyUI/PH-SR-Hand-ComfyUI/README.md) · [Download low-resolution input](https://github.com/ppph-studio/open-jasna-ltx/raw/refs/heads/main/ComfyUI/PH-SR-Hand-ComfyUI/input/PH-SR-Hand.mp4) · [Download output](https://github.com/ppph-studio/open-jasna-ltx/raw/refs/heads/main/ComfyUI/PH-SR-Hand-ComfyUI/output/PH-SR-Hand-Result.mp4)

![ComfyUI hand example, input and output](web/examples/comfyui.webp)

The hand example includes the workflow, custom nodes, fixed conditioning, crop coordinates and reference videos. Reuse the three Studio Open Source model files or follow the Hugging Face links in the setup guide.

## License

PH-SR Studio modified and packaged these derivatives of LTX-2.x by Lightricks Ltd.
The [LTX-2.x Community License Agreement](LTX-LICENSE.txt), including Section 4 and
Attachment A in full, governs use and redistribution. Commercial Entities
as defined in that agreement must obtain a separate paid license from Lightricks
before use except as provided in Section 2.2.

## Support this project to get the Latest edition

[Afdian](https://afdian.com/a/ppphhh-lab/plan)　·　[UniFans](https://app.unifans.io/c/ppphhh___)　·　[Ko-fi](https://ko-fi.com/s/713afd0a28)

**Getting your code**　Choose one of the platforms above. The author sends activation codes manually **within 24 hours** of payment. Delivery is not automatic.
