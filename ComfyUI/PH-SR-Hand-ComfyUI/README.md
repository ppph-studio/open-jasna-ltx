# PH-SR Open Source · Hand example

[中文说明](使用说明.md) · [Low-resolution input](input/PH-SR-Hand.mp4) · [Full output](output/PH-SR-Hand-Result.mp4) · [Model window](output/PH-SR-Hand-Result-Crop.mp4) · [Comparison](output/PH-SR-Hand-Compare.mp4)

## Run in ComfyUI

1. Copy the entire `custom_nodes/phsr_hand` folder into ComfyUI’s `custom_nodes` directory. Keep the conditioning file and crop coordinates with the four nodes.
2. Copy `input/PH-SR-Hand.mp4` to ComfyUI’s `input` directory without re-encoding it.
3. The ZIP excludes model weights. Place the following files under ComfyUI or reuse the same files from Studio Open Source.

| File | Directory under ComfyUI |
|---|---|
| [Base.safetensors](https://huggingface.co/ppphhh26/PH-SR-Studio/resolve/main/Base.safetensors) | `models/diffusion_models/` |
| [Video.safetensors](https://huggingface.co/ppphhh26/PH-SR-Studio/resolve/main/Video.safetensors) | `models/vae/` |
| [Free.safetensors](https://huggingface.co/ppphhh26/PH-SR-Studio/resolve/main/Free.safetensors) | `models/loras/` |

4. Restart ComfyUI, drag in the [UI workflow](workflows/PH-SR-Hand.json) and click Run. For API use, put the contents of the [API workflow](workflows/PH-SR-Hand.api.json) in the `prompt` field of `POST /prompt`.
5. Find the full 1280 × 720 output and the 512 × 512 model window in `output/PH-SR`. Both contain 120 frames at 24 fps.

## Scope

This workflow checks the input file hash and uses coordinates specific to this example. Other clips or re-encoded inputs need their own crop and placement data.

The workflow crops a 732 × 720 region, pads the top and bottom by six pixels each, resizes to 512 × 512 and repeats the last frame once. It removes the extra frame and padding before blending the result into the source with a 24-pixel transition.

Verified on a clean ComfyUI source tree under WSL using an existing Python environment and model files. Only the four included custom nodes were added. Both UI and API submissions succeeded. The second submission reused cached results. See the [manifest](manifest.json) for versions and hashes.

[LTX-2.x license](LTX-LICENSE.txt)
