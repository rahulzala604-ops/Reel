"""Photos -> coloured 3D point cloud / mesh (.glb) with MapAnything (Apache-2.0 weights).
usage: ~/.venvs/mapanything/bin/python photos_to_world.py out.glb photo1.jpg photo2.jpg ..."""
import os, sys, time, numpy as np, torch
_dino, _load = os.path.expanduser("~/ai3d/dinov2"), torch.hub.load
if os.path.isdir(_dino):  # use the local clone instead of asking github.com
    torch.hub.load = lambda repo, *a, **k: _load(*((_dino, *a) if "dinov2" in repo else (repo, *a)), **({**k, "source": "local"} if "dinov2" in repo else k))
from mapanything.models import MapAnything
from mapanything.utils.image import load_images
from mapanything.utils.viz import predictions_to_glb
out, photos = sys.argv[1], sys.argv[2:]
dev = "cuda" if torch.cuda.is_available() else "cpu"
t = time.time()
model = MapAnything.from_pretrained("facebook/map-anything-apache").to(dev)
preds = model.infer(load_images(photos), memory_efficient_inference=True, minibatch_size=1, use_amp=True, amp_dtype="bf16", apply_mask=True, mask_edges=True)
data = {k: np.stack([p[s][0].float().cpu().numpy() for p in preds]) for k, s in
        {"world_points": "pts3d", "images": "img_no_norm", "extrinsic": "camera_poses"}.items()}
data["final_masks"] = np.stack([p["mask"][0].squeeze(-1).cpu().numpy() for p in preds]).astype(bool)
predictions_to_glb(data, as_mesh=True).export(out)
print("saved", out, "points", int(data["final_masks"].sum()), f"{time.time()-t:.0f}s")
