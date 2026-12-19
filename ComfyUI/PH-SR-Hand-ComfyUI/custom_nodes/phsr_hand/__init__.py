"""PH-SR Open Source, ComfyUI nodes for the hand example."""
import hashlib
import json
from pathlib import Path

import folder_paths
import comfy.sd
import torch
from safetensors import safe_open
from .video_weights import layout_of, video_model, MERGED

HERE = Path(__file__).resolve().parent
TRACK = json.loads((HERE/'hand_track.json').read_text(encoding='utf8'))
INPUT_SHA = TRACK['input_sha256']


class PHHandBackbone:
    CATEGORY = 'PH-SR'
    RETURN_TYPES = ('MODEL',)
    FUNCTION = 'load'

    @classmethod
    def INPUT_TYPES(cls):
        return {'required':{'unet_name':(folder_paths.get_filename_list('diffusion_models'),)}}

    def load(self,unet_name):
        path = folder_paths.get_full_path_or_raise('diffusion_models',unet_name)
        if layout_of(path)!=MERGED:
            raise ValueError('Select the PH-SR Base.safetensors')
        with video_model(MERGED):
            return (comfy.sd.load_diffusion_model(path, model_options={}),)


class PHHandConditioning:
    CATEGORY = 'PH-SR'
    RETURN_TYPES = ('CONDITIONING','CONDITIONING')
    RETURN_NAMES = ('positive','negative')
    FUNCTION = 'load'

    @classmethod
    def INPUT_TYPES(cls):
        return {'required':{}}

    def load(self):
        with safe_open(str(HERE/'Context.safetensors'),framework='pt',device='cpu') as f:
            text = f.get_tensor('video_prompt_embeds_bfloat16').float().reshape(1,-1,4096)
            mask = f.get_tensor('prompt_attention_mask').float().reshape(1,-1)
        cross = torch.nn.functional.pad(text,(0,2048))
        meta = {'pooled_output':None, 'attention_mask':mask}
        return ([[cross,meta]],[[cross.clone(),dict(meta)]])


def _area_weights(src, dst):
    # Pixel coverage for area resampling. Only PyTorch is needed.
    edge = torch.arange(dst+1, dtype=torch.float64)*(src/dst)
    col = torch.arange(src, dtype=torch.float64)
    left = torch.maximum(edge[:-1,None], col[None,:])
    right = torch.minimum(edge[1:,None], col[None,:]+1)
    return ((right-left).clamp_min(0)*(dst/src)).float()


class PHHandPrepare:
    CATEGORY = 'PH-SR'
    RETURN_TYPES = ('IMAGE','IMAGE')
    RETURN_NAMES = ('guide_121','source_120')
    FUNCTION = 'prepare'

    @classmethod
    def INPUT_TYPES(cls):
        return {'required':{'video':('VIDEO',)}}

    def prepare(self, video):
        src = video.get_stream_source()
        if not isinstance(src,(str,Path)) or hashlib.sha256(Path(src).read_bytes()).hexdigest()!=INPUT_SHA:
            raise ValueError('Use the included PH-SR-Hand.mp4 without re-encoding it. The crop coordinates belong to that clip.')
        clip = video.get_components()
        full = clip.images.cpu()
        if tuple(full.shape)!=(120,720,1280,3) or float(clip.frame_rate)!=24:
            raise ValueError('Expected 120 frames at 1280x720 and 24 fps.')
        x,y,r,b = TRACK['crop_xyxy']
        side = r-x
        pad = side-(b-y)
        scale = _area_weights(side,512)
        frames = []
        for f in full.split(6):
            raw = f[:,y:b,x:r].permute(0,3,1,2).float()
            raw = torch.nn.functional.pad(raw,(0,0,pad//2,pad-pad//2),mode='replicate')
            small = scale @ raw @ scale.T
            frames.append(small.mul_(255).round_().div_(255).permute(0,2,3,1))
        return torch.cat(frames+[frames[-1][-1:]]),full


class PHHandCompose:
    CATEGORY = 'PH-SR'
    RETURN_TYPES = ('IMAGE','IMAGE')
    RETURN_NAMES = ('restored_120','crop_120')
    FUNCTION = 'compose'

    @classmethod
    def INPUT_TYPES(cls):
        return {'required':{'source':('IMAGE',),'generated':('IMAGE',)}}

    def compose(self, source, generated):
        if tuple(generated.shape)!=(121,512,512,3) or tuple(source.shape)!=(120,720,1280,3):
            raise ValueError('Invalid window or source dimensions for PH-SR-Hand.')
        output = source.cpu().clone()
        crop = generated[:120].detach().cpu().clamp(0,1)
        x,y,r,b = TRACK['crop_xyxy']
        side = r-x
        start = (side-(b-y))//2
        xx = torch.arange(x,r,dtype=torch.float32)
        yy = torch.arange(y,b,dtype=torch.float32)
        boxes = torch.tensor(TRACK['paste_xyxy'],dtype=torch.float32)
        for i in range(0,120,6):
            patches = torch.nn.functional.interpolate(crop[i:i+6].permute(0,3,1,2),
                         size=(side,side),mode='bicubic',align_corners=False)
            patches = patches[:,:,start:start+b-y].clamp_(0,1).permute(0,2,3,1)
            x0,y0,x1,y1 = boxes[i:i+6].T.unsqueeze(-1)
            dx = torch.maximum(x0-xx,xx-x1).clamp_min(0)
            dy = torch.maximum(y0-yy,yy-y1).clamp_min(0)
            alpha = (1-torch.hypot(dx[:,None,:],dy[:,:,None])/TRACK['blend_pixels']).clamp_(0,1)
            output[i:i+6,y:b,x:r].lerp_(patches,alpha.unsqueeze(-1))
        return output,crop


NODE_CLASS_MAPPINGS = {c.__name__:c for c in (PHHandBackbone,PHHandConditioning,PHHandPrepare,PHHandCompose)}
NODE_DISPLAY_NAME_MAPPINGS = {
    'PHHandBackbone':'PH-SR · Video model',
    'PHHandConditioning':'PH-SR · Fixed conditioning',
    'PHHandPrepare':'PH-SR · Hand crop',
    'PHHandCompose':'PH-SR · Paste to original frame',
}
