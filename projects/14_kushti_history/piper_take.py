"""One take in Hindi with Piper: blank-line separated lines in, WAV out, with a clear pause between lines."""
import sys,wave,pathlib
import numpy as np
from piper import PiperVoice,SynthesisConfig
v=PiperVoice.load(str(pathlib.Path.home()/".piper/models/hi_IN-pratham-medium.onnx"));sr=v.config.sample_rate
gap=lambda s:np.zeros(int(sr*s),np.int16);out=[]
for line in pathlib.Path(sys.argv[1]).read_text().strip().split("\n\n"):
    for i,c in enumerate(v.synthesize(line,SynthesisConfig(length_scale=1.05))):
        out+=[gap(.22)]*(i>0)+[np.frombuffer(c.audio_int16_bytes,np.int16)]
    out.append(gap(.75))
with wave.open(sys.argv[2],"wb") as w:w.setnchannels(1);w.setsampwidth(2);w.setframerate(sr);w.writeframes(np.concatenate(out).tobytes())
