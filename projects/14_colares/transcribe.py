"""Hindi word times for the voiceover, in overlapping pieces cut at pauses (whisper skips less that way)."""
import json,re,sys
from concurrent.futures import ProcessPoolExecutor
def cuts():
    s=[(float(e)-float(d)/2) for e,d in re.findall(r'silence_end: ([\d.]+) \| silence_duration: ([\d.]+)',open('build/sil.txt').read())]
    o=[0]
    while o[-1]<384.2-32:o.append(max([x for x in s if o[-1]+12<x<=o[-1]+27] or [o[-1]+27]))
    return o+[384.28]
def run(js):
    from faster_whisper import WhisperModel,decode_audio
    a=decode_audio('audio/vo_raw.mp3',sampling_rate=16000);m=WhisperModel('large-v3-turbo',device='cpu',compute_type='int8',cpu_threads=2);o=[]
    for s,e in js:
        g,_=m.transcribe(a[int(s*16000):int(e*16000)],language='hi',word_timestamps=True,beam_size=2,condition_on_previous_text=False)
        o.append(dict(s=s,e=e,w=[[round(w.start+s,2),round(w.end+s,2),w.word.strip()] for x in g for w in x.words]));print(round(s),round(e),' '.join(x[2] for x in o[-1]['w']),flush=True)
    return o
if __name__=='__main__':
    c=cuts();j=list(zip(c,c[1:]))
    with ProcessPoolExecutor(2) as p:r=sum(p.map(run,[j[::2],j[1::2]]),[])
    r.sort(key=lambda x:x['s']);json.dump(r,open('build/words.json','w'),ensure_ascii=False);print('DONE')
