import numpy as np, wave
from scipy.signal import resample_poly, lfilter
def rd(n):
    with wave.open(n) as w: return np.frombuffer(w.readframes(w.getnframes()),'<i2').astype(float)/32767
def wr(n,x,fs=16000):
    with wave.open(n,'wb') as w: w.setnchannels(1);w.setsampwidth(2);w.setframerate(fs);w.writeframes((np.clip(x,-1,1)*32767).round().astype('<i2').tobytes())
FS=16000;rng=np.random.default_rng(3)
p=resample_poly(rd('piano_clean.wav'),160,441)
clean=np.concatenate([np.zeros(int(0.8*FS)),p]);n=len(clean);tt=np.arange(n)/FS
hum=sum(np.sin(2*np.pi*50*k*tt+k)/k for k in range(1,7))
fan=lfilter([0.1],[1,-0.9],lfilter([0.015],[1,-0.985],rng.standard_normal(n)))*(1+0.15*np.sin(2*np.pi*2.5*tt))
nz=hum/np.std(hum)+fan/np.std(fan)+0.3*rng.standard_normal(n)
k=np.sqrt(np.mean(clean**2)/(np.mean(nz**2)*10**0.5));noisy=clean+k*nz
s=0.9/np.max(np.abs(noisy))
wr('/home/claude/dsp-lab/piano_noisy.wav',noisy*s);wr('/home/claude/dsp-lab/piano_clean.wav',clean*s)
c2=clean*s;y2=np.round(noisy*s*32767)/32767;c2=np.round(c2*32767)/32767
print('true snr',10*np.log10(np.sum(c2**2)/np.sum((y2-c2)**2)),'len s',n/FS)
