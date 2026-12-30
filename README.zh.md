# PH-SR Studio

[English](README.md) · **简体中文** · [下载 Windows 客户端](https://github.com/ppph-studio/open-jasna-ltx/releases/download/v1.2.5/PH-SR-Studio-Windows.zip) · [Hugging Face](https://huggingface.co/ppphhh26/PH-SR-Studio/blob/main/README.zh.md)

**国内推荐**　请先进入 [HF Mirror 项目首页](https://hf-mirror.com/ppphhh26/PH-SR-Studio)，再点击镜像站页面顶部的「Download for Windows」。

PH-SR Studio 是一款视频超分辨率模型，用于提升视频中低清区域的分辨率，重建轮廓和纹理。开源版可在 Windows 客户端或 [ComfyUI](ComfyUI/PH-SR-Hand-ComfyUI) 中使用，无需激活。最新版需在 Windows 客户端中激活。

## v1.2.5 更新说明

- **之前激活失败的用户，请下载 1.2.5。** 部分电脑在验证设备证书或回传验证结果时遇到了问题。新版会自动补交所需的中间证书。请将新版解压到新目录，在原电脑、原 Windows 账户下打开「最新版」→「授权」。
- **新增「测试激活」，购买前也能用。** 测试无需激活码或模型，不占用授权。建议勾选「测试时自动发送诊断」，方便我们排查。看到「诊断已发送」就不用再手动整理错误信息。测试通过后，用原码点击「联网激活」即可，无需重新购买。已经激活的用户无需重测或重新激活。

### 其他功能

- **挂机模式**　添加多个视频或整个文件夹，选好输出目录后点「开始挂机」。可以暂停、继续，让队列跳过失败项，最后只重试失败的视频。
- **AMD 实验性支持**　部分 Radeon 显卡可使用开源版和已授权的最新版预览、导出。建议先用 AMD A。遇到画面异常时，关闭 Studio，运行 `Runtime.cmd` 切换到 AMD B。
- **按需下载**　启动时检测显卡，按需安装运行库。两版共用底座和 VAE。
- **导出空间预估**　导出前可查看预计成片大小、磁盘占用峰值和可用空间。空间可能不足时会收到提醒。

## 效果对比

[下载手部和脚部测试素材（ZIP，8.45 MiB）](https://github.com/ppph-studio/open-jasna-ltx/raw/refs/heads/main/samples/PH-SR-test-inputs.zip)

从左到右依次为原片、低清输入、开源版和最新版。每段动图展示 5 种低清效果，三行分别对应小、中、大三种低清区域。

### 手部

![手部](web/examples/hand.webp)

[下载高清对比视频](https://github.com/ppph-studio/open-jasna-ltx/releases/download/v1.0.0/PH-SR-Hand-Comparison.mp4)

### 脚部

![脚部](web/examples/testcase.webp)

[下载高清对比视频](https://github.com/ppph-studio/open-jasna-ltx/releases/download/v1.0.0/PH-SR-Feet-Comparison.mp4)

## 最新版有哪些提升？

- **细节更清晰**　对比开源版，最新版能更好地区分相邻的细小轮廓，指尖、关节和阴影的过渡也更接近原片。
- **适用范围更广**　在这两组示例中，即使低清程度和区域大小不同，最新版重建的轮廓和明暗在多数情况下仍更接近原片。

两版使用相同的低清输入。AI 重建的细节可能与原片不同。

## Windows 快速开始

**国内推荐**　请先进入 [HF Mirror 项目首页](https://hf-mirror.com/ppphhh26/PH-SR-Studio)，再点击镜像站页面顶部的「Download for Windows」。

[Windows x64 · v1.2.5 · ZIP · 302.4 MiB](https://github.com/ppph-studio/open-jasna-ltx/releases/download/v1.2.5/PH-SR-Studio-Windows.zip) · [Hugging Face](https://huggingface.co/ppphhh26/PH-SR-Studio/resolve/main/client/PH-SR-Studio-Windows.zip?download=true&v=1.2.5) · [有声中文教程 · 2 分 32 秒](https://huggingface.co/ppphhh26/PH-SR-Studio/blob/main/README.zh.md#windows-快速开始) · [下载 1080p 教程](https://github.com/ppph-studio/open-jasna-ltx/releases/download/v1.0.0/PH-SR-Studio-ZH.mp4)

![Windows 安装与使用](web/tutorial/PH-SR-Studio-ZH.webp)

**从旧版升级**　关闭 Studio，将 v1.2.5 解压到新目录。将原来的 `engine/models` 文件夹和已有的 `Free.safetensors`、`Studio.dsm` 复制到新目录的相同位置即可复用。已激活的用户可继续使用原有授权。

1. 使用 64 位 Windows，配备**至少 16 GB 系统内存**，并更新显卡驱动。建议为安装和模型预留 24 GiB，另留出处理视频的空间。
2. 完整解压，保留 `bootstrap` 目录，运行 `PH-SR Studio.exe`。只检测到一种受支持的 AMD 架构时，客户端自动下载对应运行库（1.40–1.57 GiB）。使用 NVIDIA 或混合显卡时，先确认运行模式。NVIDIA 的 CUDA 运行库约 2.14 GiB。已安装的运行库会自动复用。
3. 打开「显卡与模型」，选择版本并点击「下载所选」。默认在 Hugging Face 和 hf-mirror 间自动测速，支持断点续传。拖入视频，先预览 5 秒，再导出整片。

**AMD 适配范围**包括 RX 7600 系列、7700 XT、7800 XT、7900 系列、9060 系列、9070 系列以及 8050S / 8060S。Radeon 实机整片导出仍待验证。AMD B 由 CPU 辅助检测和最新版投影，主模型仍使用显卡。

**购买前测试**　尚未下载模型也可以直接打开解压目录中的 `Activate.exe`（NVIDIA）或 `ActivateAMD.exe`（AMD），点「测试激活」。测试会向授权服务器提交设备公钥和厂商证书链。如果允许发送诊断，报告包含测试结果、错误阶段与编号、版本、显卡后端、中间证书数量和随机编号，不含激活码、原始证书、视频或文件路径。

**激活最新版**　无需另行注册 Studio 账号。在准备使用的电脑上选择「最新版」→「授权」，粘贴激活码，点击「联网激活」。之后可在同一台电脑、同一 Windows 账户下离线验证。

[模型文件](https://huggingface.co/ppphhh26/PH-SR-Studio/tree/main) · [HF Mirror 项目首页（国内推荐）](https://hf-mirror.com/ppphhh26/PH-SR-Studio)

## 遇到问题时如何反馈

显存紧张时，Studio 可能切换到较慢的处理方式。进度条下方会提示当前状态，任务可以继续运行。

1. 预览或导出失败时，先按状态栏提示重试。如果仍然失败，点击「错误详情」→「复制报错信息提交给作者」。
2. 检查复制的内容后，粘贴到 [GitHub 新问题](https://github.com/ppph-studio/open-jasna-ltx/issues/new)，或在 [Hugging Face 社区](https://huggingface.co/ppphhh26/PH-SR-Studio/discussions)发起讨论。请补充出错前的操作，以及是否每次都能复现。

**可选反馈**　「显卡与模型」中的兼容性测试和错误诊断默认关闭，可分别开启。推荐开启兼容性测试，帮助改进显卡适配和推理性能。开启后，预览或导出会发送显卡、驱动、显存、画质设置、耗时和结果等信息。错误诊断只在出错时发送脱敏信息。两项均不上传视频、文件路径或授权信息，报告保留约 14 天。请勿公开完整本地日志、激活码或许可证。

## ComfyUI 开源版

[下载工作流和自定义节点](https://github.com/ppph-studio/open-jasna-ltx/releases/download/v1.0.0/PH-SR-Hand-ComfyUI.zip) · [安装说明](ComfyUI/PH-SR-Hand-ComfyUI/使用说明.md) · [下载低清输入](https://github.com/ppph-studio/open-jasna-ltx/raw/refs/heads/main/ComfyUI/PH-SR-Hand-ComfyUI/input/PH-SR-Hand.mp4) · [下载输出成片](https://github.com/ppph-studio/open-jasna-ltx/raw/refs/heads/main/ComfyUI/PH-SR-Hand-ComfyUI/output/PH-SR-Hand-Result.mp4)

![ComfyUI 手部示例输入和输出对比](web/examples/comfyui.webp)

示例包含手部工作流、自定义节点、固定条件文件、取景轨迹和参考视频。三个模型文件可复用 Studio 开源版已下载的文件，也可以通过安装说明中的 Hugging Face 链接下载。

## 许可

本项目基于 Lightricks Ltd. 的 LTX-2.x 修改并打包。使用和再分发须遵守[社区许可协议](LTX-LICENSE.txt)，包括第 4 节及附件 A 全文。符合协议定义的商业实体，除第 2.2 节规定的例外情形外，须在使用前另向 Lightricks 取得付费许可。

## 赞助当前项目获取最新版

| 赞助平台 | 付费方式 | 最新版授权 | 发码方式 |
| --- | --- | --- | --- |
| [爱发电（需登录）](https://afdian.com/item/1b523f14ff5611f1820652540083324c) | 单次付费 | 永久激活码 | 自动发码 |
| [引力圈](https://app.unifans.io/c/ppphhh___) | 单次付费 | 永久激活码 | 24 小时内手动发码 |
| [Ko-fi](https://ko-fi.com/s/713afd0a28) | 单次付费 | 永久激活码 | 自动发送至结账邮箱 |

任选一个平台购买即可，无需续费。爱发电和引力圈的激活码请在站内私信中查收。通过 Ko-fi 购买时，请每单购买一份并确认邮箱地址无误。若未收到邮件，请先检查垃圾邮件文件夹。仍未收到激活码，请在购买平台私信作者并附上订单号。
