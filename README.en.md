# PH-SR Studio

**English** · [简体中文](README.zh.md) · [Download for Windows](https://github.com/ppph-studio/open-jasna-ltx/releases/download/v1.2.5/PH-SR-Studio-Windows.zip) · [Hugging Face](https://huggingface.co/ppphhh26/PH-SR-Studio)

**国内推荐**　请先进入 [HF Mirror 项目首页](https://hf-mirror.com/ppphhh26/PH-SR-Studio)，再点击镜像站页面顶部的「Download for Windows」。

PH-SR Studio is a video super-resolution model that increases the resolution of low-detail regions in videos by reconstructing edges and textures. Open Source runs in the Windows app or [ComfyUI](ComfyUI/PH-SR-Hand-ComfyUI) without activation. Activate Latest in the Windows app.

## What's new in v1.2.5

- **If activation failed, download 1.2.5.** Some PCs had trouble verifying device certificates or returning a response. Studio can now send the required intermediate certificates. Extract the new ZIP to a fresh folder. On the original PC and Windows account, open **Latest → License**.
- **Try Test activation before buying.** No code or model is required, and the test does not use a license. We recommend enabling **Send test diagnostics automatically**. Once you see “Diagnostics sent”, there is no need to copy error details. If the test passes, enter your original code and select **Activate**. No new purchase is needed. Already activated? You can skip both steps.

### More features

- **Batch export.** Add videos or folders, set an output folder and start the queue. Pause and resume, skip failed videos or retry just the failures.
- **Experimental AMD support.** Preview and export with Open Source or licensed Latest on selected Radeon GPUs. Start with AMD A. If you see rendering errors, close Studio and use `Runtime.cmd` to switch to AMD B.
- **On-demand setup.** The Windows ZIP is 302.4 MiB. Studio detects your GPU and installs the matching runtime on demand. Both editions share the base model and VAE.
- **Disk space estimates.** Before exporting, check the expected output size, peak disk usage and available space. Studio warns you if space looks tight.

## Comparisons

[Download hand and feet test videos (ZIP, 8.45 MiB)](https://github.com/ppph-studio/open-jasna-ltx/raw/refs/heads/main/samples/PH-SR-test-inputs.zip)

The columns show the original, the low-resolution input, Open Source and Latest. Each animation shows five types of detail loss. The rows show small, medium and large low-resolution regions.

### Hand

![Hand](web/examples/hand.webp)

[Download full-resolution comparison](https://github.com/ppph-studio/open-jasna-ltx/releases/download/v1.0.0/PH-SR-Hand-Comparison.mp4)

### Feet

![Feet](web/examples/testcase.webp)

[Download full-resolution comparison](https://github.com/ppph-studio/open-jasna-ltx/releases/download/v1.0.0/PH-SR-Feet-Comparison.mp4)

## What improves in Latest?

- **Finer detail.** Compared with Open Source, Latest separates closely spaced contours more clearly and better reproduces subtle shading around fingertips and joints.
- **More consistent results across inputs.** In these examples, Latest generally preserves outlines and shading more accurately across different levels of detail loss and different region sizes.

Both editions use the same low-resolution input. AI-generated details can differ from the original.

## Windows quick start

**For users in mainland China**, open the [HF Mirror project page](https://hf-mirror.com/ppphhh26/PH-SR-Studio) and click **Download for Windows** at the top of the mirror page.

[Windows x64 · v1.2.5 · ZIP · 302.4 MiB](https://github.com/ppph-studio/open-jasna-ltx/releases/download/v1.2.5/PH-SR-Studio-Windows.zip) · [Hugging Face](https://huggingface.co/ppphhh26/PH-SR-Studio/resolve/main/client/PH-SR-Studio-Windows.zip?download=true&v=1.2.5) · [Tutorial with audio · 2 min 23 sec](https://huggingface.co/ppphhh26/PH-SR-Studio#windows-quick-start) · [Download 1080p MP4](https://github.com/ppph-studio/open-jasna-ltx/releases/download/v1.0.0/PH-SR-Studio-EN.mp4)

![Windows setup and export](web/tutorial/PH-SR-Studio-EN.webp)

**Upgrading?** Close Studio and extract v1.2.5 into a new folder. To reuse your models, copy `engine/models` and any existing `Free.safetensors` or `Studio.dsm` to the same locations. Your existing license still works.

1. Use 64-bit Windows, **at least 16 GB of system RAM** and an up-to-date graphics driver. Allow about 24 GiB for setup and models, plus space for your videos.
2. Extract the entire ZIP, keep the `bootstrap` folder and open `PH-SR Studio.exe`. On first launch, Studio automatically downloads the runtime for a single supported AMD architecture (1.40–1.57 GiB). Confirm the GPU on mixed systems or for NVIDIA (CUDA, 2.14 GiB). Installed runtimes are reused.
3. In **GPU & models**, select an edition and click **Download**. Studio compares Hugging Face and hf-mirror and can resume interrupted downloads. Open a video and try a five-second preview before starting a long export.

**Radeon models to try** include the RX 7600 series, 7700 XT, 7800 XT, 7900, 9060 and 9070 series, and 8050S / 8060S. Full video exports on physical Radeon hardware are still awaiting validation. Mode B uses the CPU for detection and Latest projections while keeping the main model on the GPU.

**Before buying**　You can run `Activate.exe` (NVIDIA) or `ActivateAMD.exe` (AMD) directly from the extracted folder and choose **Test activation** without downloading models. Verification sends the device public key and manufacturer certificate chain to the license server. Optional reports include the test result, error stage and numbers, app version, GPU backend, intermediate certificate count and a random reference. They exclude codes, certificates, video and file paths.

**Activate Latest**　You don’t need a separate Studio account. On the PC you plan to use, select **Latest → License**, paste your code and click **Activate** while online. You can then verify your license offline on the same PC with the same Windows account.

[Model files](https://huggingface.co/ppphhh26/PH-SR-Studio/tree/main) · [Alternative ZIP on Hugging Face](https://huggingface.co/ppphhh26/PH-SR-Studio/resolve/main/client/PH-SR-Studio-Windows.zip?download=true&v=1.2.5)

## Report a problem

If Studio switches to a slower fallback, an amber message explains why and which method is running. You can let the job continue.

1. If a preview or export fails, try the suggestion in the status bar. If the problem persists, open **Error details** and select **Copy error report for the author**.
2. Review the copied text, then paste it into a [GitHub issue](https://github.com/ppph-studio/open-jasna-ltx/issues/new) or a new discussion in the [Hugging Face Community](https://huggingface.co/ppphhh26/PH-SR-Studio/discussions). Include the steps that led to the error and whether it happens every time.

**Optional feedback.** In **GPU & models**, compatibility reporting and error diagnostics are separate and off by default. We recommend enabling compatibility reporting to improve GPU support and performance. It sends hardware, driver, memory, settings, timing and result data after previews and exports. Diagnostics send sanitized details on errors. Both exclude media, paths and license data. Reports are kept for about 14 days. Keep full local logs, activation codes and license files private.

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

| Platform | Payment | Latest edition | Code delivery |
| --- | --- | --- | --- |
| [Afdian (sign in required)](https://afdian.com/item/1b523f14ff5611f1820652540083324c) | One-time payment | Permanent activation code | Automatic |
| [UniFans](https://app.unifans.io/c/ppphhh___) | One-time payment | Permanent activation code | Manual, within 24 hours |
| [Ko-fi](https://ko-fi.com/s/713afd0a28) | One-time payment | Permanent activation code | Automatic email to your checkout address |

Choose one platform. No renewal is required. For Afdian and UniFans, check your private messages on the platform. On Ko-fi, buy one copy per order and confirm your email address at checkout. If the email is missing, check your spam folder. If you still need help, message the creator on the platform where you paid and include your order number.
