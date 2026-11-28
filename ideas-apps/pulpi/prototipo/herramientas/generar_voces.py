# Genera las frases del juego con voz de España (Piper, es_ES-sharvard-medium, hablante F)
# con entonación según la puntuación y la voz de cada personaje.
import re, sys, json, subprocess, numpy as np, soundfile as sf, pyworld as pw
from piper import PiperVoice, SynthesisConfig
D='.'  # carpeta del prototipo; el modelo de voz va en piper/es_ES-sharvard-medium.onnx
voice=PiperVoice.load(D+'/piper/es_ES-sharvard-medium.onnx')
FS=voice.config.sample_rate
CHAR={
 'pulpi':dict(length=0.9, expr=1.55, f0=1.72, formant=1.22),
 'posi': dict(length=1.08, expr=1.25, f0=0.94, formant=0.97),
}
PAUSE={'.':0.38,'!':0.32,'?':0.45,',':0.0}
def synth(text, length):
    cfg=SynthesisConfig(speaker_id=1, length_scale=length, noise_scale=0.72, noise_w_scale=0.85)
    chunks=[c.audio_float_array for c in voice.synthesize(text, syn_config=cfg)]
    return np.concatenate(chunks).astype(np.float64)
def warp(env,a):
    n=env.shape[1]; idx=np.arange(n)/a; lo=np.minimum(np.floor(idx).astype(int),n-1); hi=np.minimum(lo+1,n-1); fr=idx-lo
    return np.ascontiguousarray(env[:,lo]*(1-fr)+env[:,hi]*fr)
def prosody(x, kind, c):
    x=np.ascontiguousarray(x); f0,sp,ap=pw.wav2world(x,FS)
    v=f0>0
    if v.sum()>5:
        med=np.median(f0[v]); logm=np.log(med); k=c['expr']*(1.15 if kind=='!' else 1.0)
        f0[v]=np.exp(logm+(np.log(f0[v])-logm)*k)              # más melodía
        f0[v]=np.clip(f0[v], med*0.78, med*1.65)                # sin hundirse ni dispararse
        idx=np.where(v)[0]
        if kind=='?':                                            # las preguntas suben al final
            start=idx[int(len(idx)*0.62)]
            ramp=np.clip((np.arange(len(f0))-start)/max(1,(idx[-1]-start)),0,1)
            target=med*(1+0.55*ramp)
            sel=v&(ramp>0); f0[sel]=np.maximum(f0[sel]*0.5+target[sel]*0.5, target[sel])
        else:                                                    # final de frase con caída suave, no al fondo
            start=idx[int(len(idx)*0.8)]
            sel=v&(np.arange(len(f0))>=start); f0[sel]=np.maximum(f0[sel], med*0.85)
        if kind=='!': f0[v]*=1.04
    y=pw.synthesize(np.ascontiguousarray(f0*c['f0']), warp(sp,c['formant']), warp(ap,c['formant']), FS)
    if kind=='!': y*=1.12
    return y
def line(text, who):
    c=CHAR[who]; parts=re.findall(r'[^.!?]+[.!?]+', text.strip()) or [text]
    out=[np.zeros(int(.08*FS))]
    for p in parts:
        p=p.strip(); kind=p[-1]
        out.append(prosody(synth(p,c['length']),kind,c)); out.append(np.zeros(int(PAUSE.get(kind,.3)*FS)))
    y=np.concatenate(out); y=y/np.max(np.abs(y))*0.92
    return y
LINES=json.load(open(sys.argv[1]))
for key,(who,text) in LINES.items():
    y=line(text,who); wav=f'{D}/audio/voz/{key}.wav'; sf.write(wav,y,FS)
    subprocess.run(['ffmpeg','-loglevel','error','-y','-i',wav,'-af','loudnorm=I=-18:TP=-2','-ac','1','-b:a','64k',wav[:-4]+'.mp3'],check=True)
    import os; os.remove(wav)
    print(key, round(len(y)/FS,1),'s')
