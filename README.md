# PH-SR Studio

**简体中文** · [English](README.en.md) · [下载 Windows 客户端](https://github.com/ppph-studio/open-jasna-ltx/releases/tag/v1.0.0) · [Hugging Face](https://huggingface.co/ppphhh26/PH-SR-Studio)

PH-SR Studio 在本地重建视频中的马赛克区域。开源版可在 Windows 客户端或 [ComfyUI](ComfyUI/PH-SR-Hand-ComfyUI) 中使用，无需激活。最新版需在 Windows 客户端中激活。

## 效果对比

从左到右依次为原片、打码输入、开源版和最新版。从上到下依次为小、中、大三种打码范围。点击封面查看视频。

| 手部 | 脚部 |
|:---:|:---:|
| [![手部](web/examples/hand.jpg)](web/examples/hand.mp4) | [![脚部](web/examples/testcase.jpg)](web/examples/testcase.mp4) |
| [查看对比](web/examples/hand.mp4) · [高清版](https://github.com/ppph-studio/open-jasna-ltx/releases/download/v1.0.0/PH-SR-Hand-Comparison.mp4) | [查看对比](web/examples/testcase.mp4) · [高清版](https://github.com/ppph-studio/open-jasna-ltx/releases/download/v1.0.0/PH-SR-Feet-Comparison.mp4) |

## 最新版有哪些提升？

- **细节更清晰**　对比开源版，最新版能更好地区分相邻的细小轮廓，指尖、关节和阴影的过渡也更接近原片。
- **适用范围更广**　在这两组素材中，换用不同大小的马赛克块、改变打码范围后，最新版的轮廓和明暗在多数情况下仍更接近原片。

两版使用相同的打码输入。AI 重建的细节可能与原片不同。

## Windows 快速开始

[下载 Windows x64 客户端](https://github.com/ppph-studio/open-jasna-ltx/releases/tag/v1.0.0) · [中文教程 · 2 分 32 秒](web/tutorial/PH-SR-Studio-ZH.mp4) · [下载 1080p 教程](https://github.com/ppph-studio/open-jasna-ltx/releases/download/v1.0.0/PH-SR-Studio-ZH.mp4)

[![Windows 安装与使用](web/tutorial/PH-SR-Studio-ZH.jpg)](web/tutorial/PH-SR-Studio-ZH.mp4)

1. 使用 64 位 Windows 和支持 CUDA 的 NVIDIA 显卡，为模型预留 17 GiB 空间。
2. 解压客户端，运行 `PH-SR Studio.exe`。确认显卡后选择版本，点击「下载所选」。
3. 进入 Studio，拖入视频，先生成 5 秒预览。

最新版需要兼容的 TPM 2.0 和设备证书。在「最新版 → 授权」中联网激活一次，之后可在同一台电脑、同一 Windows 账户下离线验证。

首次启动时，客户端会按需下载 [Hugging Face 上的模型](https://huggingface.co/ppphhh26/PH-SR-Studio/tree/main)。如需 ZIP 格式，可从 [Hugging Face 下载客户端](https://huggingface.co/ppphhh26/PH-SR-Studio/resolve/main/client/PH-SR-Studio-Windows.zip?download=true)。

## ComfyUI 开源版

[下载工作流和自定义节点](https://github.com/ppph-studio/open-jasna-ltx/releases/download/v1.0.0/PH-SR-Hand-ComfyUI.zip) · [安装说明](ComfyUI/PH-SR-Hand-ComfyUI/使用说明.md) · [打码输入](ComfyUI/PH-SR-Hand-ComfyUI/input/PH-SR-Hand.mp4) · [输出成片](ComfyUI/PH-SR-Hand-ComfyUI/output/PH-SR-Hand-Result.mp4)

[![手部示例输入和输出对比](ComfyUI/PH-SR-Hand-ComfyUI/output/PH-SR-Hand-Compare.jpg)](ComfyUI/PH-SR-Hand-ComfyUI/output/PH-SR-Hand-Compare.mp4)

示例包含手部工作流、自定义节点、固定条件文件、取景轨迹和参考视频。三个模型文件可复用 Studio 开源版已下载的文件，也可以通过安装说明中的 Hugging Face 链接下载。

## 许可

本项目基于 Lightricks Ltd. 的 LTX-2.x 修改并打包。使用和再分发须遵守[社区许可协议](LTX-LICENSE.txt)，包括第 4 节及附件 A 全文。符合协议定义的商业实体，除第 2.2 节规定的例外情形外，须在使用前另向 Lightricks 取得付费许可。

## 赞助当前项目获取最新版

[爱发电](https://afdian.com/a/ppphhh-lab/plan)　·　[引力圈](https://app.unifans.io/c/ppphhh___)　·　[Ko-fi](https://ko-fi.com/ppphhhlab)

**激活码发放说明**　以上平台暂未接入自动发码。付款成功后，作者会在 **24 小时内**手动发送激活码。
