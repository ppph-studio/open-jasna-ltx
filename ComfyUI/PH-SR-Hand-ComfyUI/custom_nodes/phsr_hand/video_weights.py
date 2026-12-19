"""Video-only LTXAV variant for Studio's fixed, precomputed text conditioning."""
from contextlib import contextmanager

FORMAT = 'phsr-video-v1'
MERGED = 'phsr-2step-v1'
CONNECTORS = ('audio_embeddings_connector', 'video_embeddings_connector')
AUDIO = ('audio_attn1', 'audio_attn2', 'audio_ff', 'audio_to_video_attn',
         'video_to_audio_attn', 'audio_scale_shift_table', 'audio_prompt_scale_shift_table',
         'scale_shift_table_a2v_ca_audio', 'scale_shift_table_a2v_ca_video')


def layout_of(path):
    from safetensors import safe_open
    with safe_open(str(path), framework='pt', device='cpu') as f:
        layout = (f.metadata() or {}).get('studio_layout')
    if layout not in (None, FORMAT, MERGED):
        raise ValueError('不支持的 Studio 底座格式')
    return layout


@contextmanager
def video_model(layout):
    if layout is None:  # Existing, complete packages remain usable.
        yield
        return
    import comfy.ldm.lightricks.av_model as av
    original = av.LTXAVModel

    class VideoOnly(original):
        def __init__(self, *args, **kwargs):
            super().__init__(*args, **kwargs)
            for name in CONNECTORS:
                delattr(self, name)
            for block in self.transformer_blocks:
                for name in AUDIO:
                    delattr(block, name)

        def preprocess_text_embeds(self, context, unprocessed=False):
            if unprocessed or context.shape[-1] != self.cross_attention_dim + self.audio_cross_attention_dim:
                raise ValueError('精简底座仅支持预计算的 Studio 文本条件')
            return context

        def _process_input(self, x, *args, **kwargs):
            if (len(x) > 1 and x[1].numel()) or kwargs.get('ref_audio') is not None:
                raise ValueError('精简底座不支持音频生成')
            return super()._process_input(x, *args, **kwargs)

    # Comfy's LTXAV factory resolves the class at construction. Scope this
    # substitution to the single model load in the serial Studio worker.
    av.LTXAVModel = VideoOnly
    try:
        yield
    finally:
        av.LTXAVModel = original
