# PH-SR Studio

[English](README.md) · **简体中文** · [下载 Windows 客户端 · HF Mirror](https://hf-mirror.com/ppphhh26/PH-SR-Studio/resolve/main/client/PH-SR-Studio-Windows.zip?download=true&v=1.1.3) · [Hugging Face 备用](https://huggingface.co/ppphhh26/PH-SR-Studio/resolve/main/client/PH-SR-Studio-Windows.zip?download=true&v=1.1.3) · [Hugging Face](https://huggingface.co/ppphhh26/PH-SR-Studio/blob/main/README.zh.md) · [镜像首页](https://hf-mirror.com/ppphhh26/PH-SR-Studio?v=5b78551af)

PH-SR Studio 是一款视频超分辨率模型，用于提升视频中低清区域的分辨率，重建轮廓和纹理。开源版可在 Windows 客户端或 [ComfyUI](ComfyUI/PH-SR-Hand-ComfyUI) 中使用，无需激活。最新版需在 Windows 客户端中激活。

## v1.1.3 更新说明

- 目标快速移到画面边缘时，裁框会提前减速，减少突然跳动。
- 修复了处理区域数量变化或导出分段衔接时，背景可能短暂闪暗的问题。
- 根据可用显存调整同时处理的窗口数量。在兼容显卡上，客户端先检查注意力计算的精度和速度，再决定是否启用加速。
- 加载底座前先检查可用虚拟内存，余量不足时可提前切换到只读加载。

## 效果对比

从左到右依次为原片、低清输入、开源版和最新版。每段动图展示 5 种低清效果，三行分别对应小、中、大三种低清区域。

### 手部

![手部](web/examples/hand.webp)

[下载高清 MP4](https://github.com/ppph-studio/open-jasna-ltx/releases/download/v1.0.0/PH-SR-Hand-Comparison.mp4)

### 脚部

![脚部](web/examples/testcase.webp)

[下载高清 MP4](https://github.com/ppph-studio/open-jasna-ltx/releases/download/v1.0.0/PH-SR-Feet-Comparison.mp4)

## 最新版有哪些提升？

- **细节更清晰**　对比开源版，最新版能更好地区分相邻的细小轮廓，指尖、关节和阴影的过渡也更接近原片。
- **适用范围更广**　在这两组示例中，即使低清程度和区域大小不同，最新版重建的轮廓和明暗在多数情况下仍更接近原片。

两版使用相同的低清输入。AI 重建的细节可能与原片不同。

## Windows 快速开始

[Windows x64 · v1.1.3 · HF Mirror ZIP](https://hf-mirror.com/ppphhh26/PH-SR-Studio/resolve/main/client/PH-SR-Studio-Windows.zip?download=true&v=1.1.3) · [GitHub 7z](https://github.com/ppph-studio/open-jasna-ltx/releases/download/v1.1.3/PH-SR-Studio-Windows-x64.7z) · [有声中文教程 · 2 分 32 秒](https://huggingface.co/ppphhh26/PH-SR-Studio/blob/main/README.zh.md#windows-快速开始) · [下载 1080p 教程](https://github.com/ppph-studio/open-jasna-ltx/releases/download/v1.0.0/PH-SR-Studio-ZH.mp4)

![Windows 安装与使用](web/tutorial/PH-SR-Studio-ZH.webp)

**从旧版升级**　关闭 Studio，将 v1.1.3 解压到新目录。只需将原来的 `engine/models` 文件夹和已有的版本文件（`Free.safetensors` 或 `Studio.dsm`）复制到新目录的相同位置。启动时会自动校验，无需重复下载模型。

1. 使用 64 位 Windows，配备**至少 16 GB 系统内存**和支持 CUDA 的 NVIDIA 显卡。显存单独检测，支持 12 GB 显存的显卡。为模型预留 17 GiB 空间。
2. 解压客户端，运行 `PH-SR Studio.exe`。确认显卡后选择版本，点击「下载所选」。
3. 进入 Studio，拖入视频，先生成 5 秒预览。

**激活最新版**　无需另行注册 Studio 账号。在准备使用的电脑上选择「最新版」→「授权」，粘贴激活码，点击「联网激活」。之后可在同一台电脑、同一 Windows 账户下离线验证。

首次启动时，客户端会按需下载[模型文件](https://hf-mirror.com/ppphhh26/PH-SR-Studio/tree/main)。如需 ZIP 格式，优先使用 [HF Mirror](https://hf-mirror.com/ppphhh26/PH-SR-Studio/resolve/main/client/PH-SR-Studio-Windows.zip?download=true&v=1.1.3)，也可从 [Hugging Face 主站](https://huggingface.co/ppphhh26/PH-SR-Studio/resolve/main/client/PH-SR-Studio-Windows.zip?download=true&v=1.1.3)下载。

## 遇到问题时如何反馈

如果客户端自动切换到较慢的备用方案，进度条下方会持续显示黄色提示，说明原因和正在使用的方案。任务仍在运行，可以继续等待。

1. 预览或导出失败时，先按状态栏提示重试。如果仍然失败，点击「错误详情」→「复制报错信息提交给作者」。
2. 检查复制的内容后，粘贴到 [GitHub 新问题](https://github.com/ppph-studio/open-jasna-ltx/issues/new)，或在 [Hugging Face 社区](https://huggingface.co/ppphhh26/PH-SR-Studio/discussions)发起讨论。请补充出错前的操作，以及是否每次都能复现。

客户端不会自动上传。复制内容包含任务设置、可读取的显卡信息和去掉私人路径的调用栈。点击「打开本机日志」可查看完整堆栈。最近 10 份错误日志保存在 `%LOCALAPPDATA%\PH-SR Studio\Logs`，可能包含私人文件名和路径，请勿直接公开，也不要发送激活码或许可证文件。

## ComfyUI 开源版

[下载工作流和自定义节点](https://github.com/ppph-studio/open-jasna-ltx/releases/download/v1.0.0/PH-SR-Hand-ComfyUI.zip) · [安装说明](ComfyUI/PH-SR-Hand-ComfyUI/使用说明.md) · [下载低清输入](https://github.com/ppph-studio/open-jasna-ltx/raw/refs/heads/main/ComfyUI/PH-SR-Hand-ComfyUI/input/PH-SR-Hand.mp4) · [下载输出成片](https://github.com/ppph-studio/open-jasna-ltx/raw/refs/heads/main/ComfyUI/PH-SR-Hand-ComfyUI/output/PH-SR-Hand-Result.mp4)

![ComfyUI 手部示例输入和输出对比](web/examples/comfyui.webp)

示例包含手部工作流、自定义节点、固定条件文件、取景轨迹和参考视频。三个模型文件可复用 Studio 开源版已下载的文件，也可以通过安装说明中的 Hugging Face 链接下载。

## 许可

本项目基于 Lightricks Ltd. 的 LTX-2.x 修改并打包。使用和再分发须遵守[社区许可协议](LTX-LICENSE.txt)，包括第 4 节及附件 A 全文。符合协议定义的商业实体，除第 2.2 节规定的例外情形外，须在使用前另向 Lightricks 取得付费许可。

## 赞助当前项目获取最新版

[爱发电](https://afdian.com/a/ppphhh-lab/plan)　·　[引力圈](https://app.unifans.io/c/ppphhh___)　·　[Ko-fi](https://ko-fi.com/s/713afd0a28)

**领取激活码**　任选上方一个平台赞助即可。各平台暂未开通自动发码，作者会在付款成功后 **24 小时内** 手动发送激活码。
