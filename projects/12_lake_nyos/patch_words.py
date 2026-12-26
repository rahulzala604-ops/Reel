"""re-transcribe stretches that whisper skipped and splice them into build/words.json"""
import json
from faster_whisper import WhisperModel, decode_audio
a=decode_audio('audio/vo_raw.mp3',sampling_rate=16000);m=WhisperModel('large-v3-turbo',device='cpu',compute_type='int8',cpu_threads=4)
W=[w for g in json.load(open('build/words.json')) for w in g['w']]
for s,e in((27.3,48.2),(69.2,86.3),(119.9,131.95),(345.7,360.8)):
    seg,_=m.transcribe(a[int(s*16000):int(e*16000)],language='hi',word_timestamps=True,beam_size=5,condition_on_previous_text=False)
    n=[[round(w.start+s,2),round(w.end+s,2),w.word.strip()] for g in seg for w in g.words];print(s,e,n[0][0],n[-1][1],' '.join(x[2] for x in n))
    W=[w for w in W if not s-.05<=(w[0]+w[1])/2<=e]+n
W.sort();json.dump([dict(w=W)],open('build/words.json','w'),ensure_ascii=False)
