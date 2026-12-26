import numpy as np, wave
FS=44100
rng=np.random.default_rng(3)
def note(f,dur,amp=0.3):
    t=np.arange(int(dur*FS))/FS
    env=np.exp(-t*3.0)*(1-np.exp(-t*400))
    s=sum((0.6**(h-1))*np.sin(2*np.pi*f*h*t+h)*np.exp(-t*(h*0.8)) for h in range(1,8))
    return amp*env*s
def midi(m): return 440*2**((m-69)/12)
def write(name,x):
    x=x/np.max(np.abs(x))*0.9
    with wave.open(name,'wb') as w:
        w.setnchannels(1);w.setsampwidth(2);w.setframerate(FS);w.writeframes((x*32767).astype('<i2').tobytes())
# piano piece: original melody in C major, 4/4 at 100 bpm
beat=0.6
mel=[(76,1),(79,1),(81,2),(79,1),(76,1),(74,2),(72,1),(74,1),(76,1),(79,1),(77,2),(76,2),
     (76,1),(79,1),(84,2),(83,1),(81,1),(79,2),(77,1),(76,1),(74,1),(72,1),(72,4)]
chords=[[48,55,64],[45,52,60],[41,48,57],[43,50,59],[48,55,64],[45,52,60],[41,48,57],[43,50,55],[48,55,64]]
L=int((sum(d for _,d in mel)*beat+3)*FS); piano=np.zeros(L)
t=0
for m,d in mel:
    s=note(midi(m),d*beat+1.2,0.35); i=int(t*FS); piano[i:i+len(s)]+=s[:L-i]; t+=d*beat
for k,ch in enumerate(chords):
    i=int(k*4*beat*FS)
    for m in ch:
        s=note(midi(m),4*beat+1.5,0.18); piano[i:i+len(s)]+=s[:L-i]
write('piano_clean.wav',piano)
# plucked guitar (Karplus-Strong) arpeggio
def pluck(f,dur):
    n=int(FS/f); buf=rng.uniform(-1,1,n); out=np.zeros(int(dur*FS))
    for i in range(len(out)):
        out[i]=buf[i%n]; buf[i%n]=0.996*0.5*(buf[i%n]+buf[(i+1)%n])
    return out
seq=[52,56,59,64,59,56, 50,54,57,62,57,54, 45,52,57,61,57,52, 47,54,59,63,59,54, 52,56,59,64,68,71]
L2=int((len(seq)*0.28+2.5)*FS); gtr=np.zeros(L2)
for k,m in enumerate(seq):
    s=pluck(midi(m),2.2)*0.4; i=int(k*0.28*FS); gtr[i:i+len(s)]+=s[:L2-i]
write('guitar_clean.wav',gtr)
# noisy piano: 0.8 s lead of noise only, then music; hum 50 Hz + harmonics, fan rumble, light hiss, SNR 5 dB
lead=int(0.8*FS); clean=np.concatenate([np.zeros(lead),piano/np.max(np.abs(piano))*0.9])
n=len(clean); tt=np.arange(n)/FS
hum=sum(np.sin(2*np.pi*50*k*tt+k)/k for k in range(1,7))
w=rng.standard_normal(n); from scipy.signal import lfilter
fan=lfilter([0.015],[1,-0.985],w); fan=lfilter([0.1],[1,-0.9],fan)*(1+0.15*np.sin(2*np.pi*2.5*tt))
hiss=rng.standard_normal(n)
nz=hum/np.std(hum)+fan/np.std(fan)+0.3*hiss/np.std(hiss)
Pc=np.mean(clean**2); k=np.sqrt(Pc/(np.mean(nz**2)*10**(5/10)))
write('piano_noisy_hum_fan.wav',clean+k*nz)
