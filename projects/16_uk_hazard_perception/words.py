"""Word times for each voice line (Whisper), to check the voice and time the captions."""
import json,sys
from faster_whisper import WhisperModel
m=WhisperModel(sys.argv[1] if len(sys.argv)>1 else "large-v3-turbo",device="cpu",compute_type="int8",cpu_threads=4)
o={}
for l in json.load(open(sys.argv[2] if len(sys.argv)>2 else "script.json"))["takes"][0]["lines"]:
    s,_=m.transcribe(f"{sys.argv[3] if len(sys.argv)>3 else 'audio/lines'}/{l['id']:02d}.wav",language=sys.argv[4] if len(sys.argv)>4 else "hi",word_timestamps=True,beam_size=3)
    w=[(x.word.strip(),round(x.start,2),round(x.end,2)) for g in s for x in g.words]; o[l["key"]]=w; print(l["id"]," ".join(f"{a}@{b}" for a,b,c in w),flush=True)
json.dump(o,open((sys.argv[3] if len(sys.argv)>3 else "audio")+"/words.json","w"),ensure_ascii=False)
