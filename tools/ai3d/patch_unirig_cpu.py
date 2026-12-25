"""Make a UniRig clone run without an NVIDIA GPU (same weights, slower). usage: patch_unirig_cpu.py UniRig_dir [--gpu]
--gpu only applies the checkpoint-loading fix."""
import sys, pathlib
R = pathlib.Path(sys.argv[1])
def sub(f, *pairs):
    p = R/f; s = p.read_text()
    for a, b in pairs:
        if b in s: continue
        assert a in s, (f, a); s = s.replace(a, b)
    p.write_text(s)
# the skin checkpoint stores its config as box.Box (a dict); allow just that class
sub("run.py", ("import torch\n", "import torch\nimport box; torch.serialization.add_safe_globals([box.box.Box])\n"))
if "--gpu" in sys.argv: sys.exit()
for t in ("quick_inference_skeleton_articulationxl_ar_256", "quick_inference_unirig_skin"):
    sub(f"configs/task/{t}.yaml", ("precision: bf16-mixed", "precision: 32-true"), ("accelerator: gpu", "accelerator: cpu"))
sub("configs/model/unirig_ar_350m_1024_81920_float32.yaml", ("flash_attention_2", "sdpa"))
# flash_attn cannot be built without CUDA: same layer names (so the weights load), PyTorch attention inside
sub("src/model/unirig_skin.py", ("from flash_attn.modules.mha import MHA\n", '''class MHA(nn.Module):
    def __init__(self, embed_dim, num_heads, cross_attn=True):
        super().__init__()
        self.h = num_heads
        self.Wq, self.Wkv = nn.Linear(embed_dim, embed_dim), nn.Linear(embed_dim, 2 * embed_dim)
        self.out_proj = nn.Linear(embed_dim, embed_dim)
    def forward(self, x, x_kv):
        f = lambda t: t.unflatten(-1, (self.h, -1)).transpose(1, 2)
        k, v = self.Wkv(x_kv).chunk(2, dim=-1)
        y = torch.nn.functional.scaled_dot_product_attention(f(self.Wq(x)), f(k), f(v))
        return self.out_proj(y.transpose(1, 2).flatten(2))
'''))
sub("src/model/pointcept/models/PTv3Object.py",
    ("feat = flash_attn.flash_attn_varlen_qkvpacked_func(\n                qkv.half()", "feat = _varlen_attn(\n                qkv.float()"),
    ('            assert flash_attn is not None, "Make sure flash_attn is installed."\n', "            # flash_attn not needed: see _varlen_attn\n"),
    ("from .utils.misc import offset2bincount\n", '''from .utils.misc import offset2bincount
def _varlen_attn(qkv, cu_seqlens, max_seqlen=None, dropout_p=0, softmax_scale=None):
    out, c = [], cu_seqlens.tolist()
    for a, b in zip(c[:-1], c[1:]):
        q, k, v = qkv[a:b].permute(1, 2, 0, 3).unsqueeze(1).unbind(0)
        out.append(torch.nn.functional.scaled_dot_product_attention(q, k, v, scale=softmax_scale)[0].transpose(0, 1))
    return torch.cat(out)
'''))
# spconv on CPU only supports adding the bias after the convolution, which is its training path (same result)
sub("src/model/pointcept/models/PTv3Object.py", ("import spconv.pytorch as spconv\n", '''import spconv.pytorch as spconv
_conv_forward = spconv.SubMConv3d.forward
def _cpu_conv_forward(self, x):
    was, self.training = self.training, True
    try: return _conv_forward(self, x)
    finally: self.training = was
spconv.SubMConv3d.forward = _cpu_conv_forward
'''))
print("patched", R)
