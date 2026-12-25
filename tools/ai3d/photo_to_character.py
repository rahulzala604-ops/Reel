"""One photo -> 3D character shape (.glb, no texture) with Hunyuan3D-2mini turbo.
usage: ~/.venvs/hunyuan3d/bin/python photo_to_character.py photo.png out.glb [octree=256] [steps=5]"""
import sys, time, torch
from PIL import Image
from hy3dgen.rembg import BackgroundRemover
from hy3dgen.shapegen import Hunyuan3DDiTFlowMatchingPipeline, FaceReducer, FloaterRemover, DegenerateFaceRemover
src, out = sys.argv[1:3]; octree = int(sys.argv[3]) if len(sys.argv) > 3 else 256; steps = int(sys.argv[4]) if len(sys.argv) > 4 else 5
gpu = torch.cuda.is_available(); t = time.time()
img = Image.open(src)
if img.mode != "RGBA" or img.getextrema()[3][0] == 255: img = BackgroundRemover()(img.convert("RGB"))
pipe = Hunyuan3DDiTFlowMatchingPipeline.from_pretrained("tencent/Hunyuan3D-2mini", subfolder="hunyuan3d-dit-v2-mini-turbo", use_safetensors=True,
    device="cuda" if gpu else "cpu", dtype=torch.float16 if gpu else torch.float32)
pipe.enable_flashvdm(mc_algo="mc")  # fast decoder, minutes -> seconds on CPU
pipe.vae.to(dtype=pipe.dtype)  # the fast decoder loads as fp16, which the CPU cannot mix
mesh = pipe(image=img, num_inference_steps=steps, octree_resolution=octree, num_chunks=20000, generator=torch.manual_seed(1))[0]
for f in (FloaterRemover(), DegenerateFaceRemover(), FaceReducer()): mesh = f(mesh)
mesh.export(out); print("saved", out, "faces", len(mesh.faces), f"{time.time()-t:.0f}s")
