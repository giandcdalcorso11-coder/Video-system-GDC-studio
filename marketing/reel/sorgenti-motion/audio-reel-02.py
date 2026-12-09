import numpy as np, wave
SR=44100;DUR=29.0;N=int(SR*DUR)
rng=np.random.default_rng(7)
mix=np.zeros(N)
def tt(d):return np.arange(int(SR*d))/SR
def add(x,t0,g=1.0):
    i=int(t0*SR);j=min(N,i+len(x))
    if i<N and j>i: mix[i:j]+=x[:j-i]*g
def env(n,a,d):
    t=np.arange(n)/SR;e=np.minimum(1,t/max(a,1e-4))*np.exp(-t/d);return e
def fft_f(x,lo=None,hi=None):
    X=np.fft.rfft(x);f=np.fft.rfftfreq(len(x),1/SR);m=np.ones_like(f)
    if lo:m*=1/(1+(lo/np.maximum(f,1))**4)
    if hi:m*=1/(1+(f/hi)**4)
    return np.fft.irfft(X*m,len(x))
def noise(d):return rng.standard_normal(int(SR*d))
def kick(g=1):
    t=tt(.35);f=45+110*np.exp(-t*28);ph=2*np.pi*np.cumsum(f)/SR
    return np.sin(ph)*np.exp(-t/.11)*g
def hat(d=.05,g=.3):
    n=noise(d);n=fft_f(n,lo=7000);return n*np.exp(-tt(d)/(d/4))*g
def clap(g=.6):
    n=fft_f(noise(.25),lo=900,hi=6000);e=np.exp(-tt(.25)/.05)
    return n*e*g
def saw(f,d,g=1):
    t=tt(d);return (2*((t*f)%1)-1)*g
def sine(f,d):return np.sin(2*np.pi*f*tt(d))
def note(m):return 440*2**((m-69)/12)
def pluck(f,d=.35,g=.3):
    x=saw(f,d)+.5*saw(f*1.005,d);x=fft_f(x,hi=2500);return x*env(len(x),.003,d/3)*g
def bass(f,d=.5,g=.5):
    x=sine(f,d)+.4*saw(f,d);x=fft_f(x,hi=500);return x*env(len(x),.005,d/1.5)*g
def pad(fs,d,g=.12):
    x=sum(saw(f,d)+saw(f*1.004,d) for f in fs);x=fft_f(x,hi=1800);t=tt(d);e=np.minimum(1,t/.8)*np.minimum(1,(d-t)/.8);return x*e*g/len(fs)
# --- SFX
def shutter(g=.8):
    c1=fft_f(noise(.03),lo=1500,hi=7000)*np.exp(-tt(.03)/.006)
    c2=fft_f(noise(.05),lo=900,hi=5000)*np.exp(-tt(.05)/.012)
    x=np.zeros(int(SR*.16));x[:len(c1)]+=c1*1.0;x[int(.07*SR):int(.07*SR)+len(c2)]+=c2*.8
    thunk=sine(180,.05)*np.exp(-tt(.05)/.01)*.5;x[int(.07*SR):int(.07*SR)+len(thunk)]+=thunk
    return x*g
def flash(g=.7): # carica e pop del flash
    d=.55;t=tt(d);f=2000+4500*(t/d)**2;ph=2*np.pi*np.cumsum(f)/SR
    x=np.sin(ph)*np.minimum(1,t/.05)*(t/d)*.25
    pop=fft_f(noise(.25),lo=2500)*np.exp(-tt(.25)/.05)
    out=np.zeros(int(SR*.85));out[:len(x)]+=x;out[len(x):len(x)+len(pop)]+=pop*1.2
    return out*g
def clapboard(g=1):
    n=fft_f(noise(.2),lo=600,hi=7000)*np.exp(-tt(.2)/.03)
    wood=(sine(900,.12)+.5*sine(1650,.12))*np.exp(-tt(.12)/.02)*.5
    x=n*1.0;x[:len(wood)]+=wood;return x*g
def film(d,g=.5): # rullino/pellicola che scorre: ratchet + fruscio
    n=int(SR*d);x=np.zeros(n)
    rate=24;t0=0
    while t0<d:
        k=fft_f(noise(.012),lo=1500,hi=6000)*np.exp(-tt(.012)/.003)
        i=int(t0*SR);x[i:i+len(k)]+=k[:max(0,min(len(k),n-i))]*(.9+.2*rng.random())
        t0+=1/rate*(1+.04*rng.standard_normal())
    wh=fft_f(noise(d),lo=300,hi=2200)*(.25+.1*np.sin(2*np.pi*24*tt(d)))
    sw=np.minimum(1,tt(d)/.2)*np.minimum(1,(d-tt(d))/.3)
    return (x*.8+wh*.8)*sw*g
def riser(d,g=.5):
    t=tt(d);n=noise(d);f=300+7000*(t/d)**2.2
    # rumore filtrato che sale: somma di bande
    x=np.zeros(len(t))
    for lo in range(0,8):
        c=fft_f(n,lo=200*2**lo*.7,hi=200*2**lo*1.6)
        x+=c*np.clip((t/d)*8-lo+1,0,1)*.5
    s=np.sin(2*np.pi*np.cumsum(120+900*(t/d)**2)/SR)*.15
    return (x+s)*(t/d)**1.5*g
def whoosh(d=.4,g=.3):
    t=tt(d);x=fft_f(noise(d),lo=400,hi=5000);e=np.sin(np.pi*t/d)**2;return x*e*g
def tick(g=.4):return sine(1800,.03)*np.exp(-tt(.03)/.006)*g
B=.5
roots=[45,41,48,43]
chords=[[57,60,64],[53,57,60],[60,64,67],[55,59,62]]
bar_of=lambda t:int(t//2)%4
def beep(f=1200,d=.09,g=.3):return sine(f,d)*np.exp(-tt(d)/.03)*g
def ping(f,g=.25):return (sine(f,.4)+.3*sine(f*2,.4))*np.exp(-tt(.4)/.12)*g
sub=sine(50,1.2)*np.exp(-tt(1.2)/.4)
# 0-2.5 intro
add(pad([note(m) for m in chords[0]],2.8,.1),0);add(whoosh(.5,.3),.3)
for k in range(4):add(tick(.3),.5+k*.2)
# 2.5-6.5 problema: drone teso, REC che scattano
add(pad([note(m-12) for m in [57,60,63]],4.2,.16),2.4)
for i,tr in enumerate((3.0,3.6,4.2)):
    add(beep(1500,.09,.35),tr);add(shutter(.5),tr+.02);add(bass(note(33),.5,.25),tr)
add(tick(.3),2.5);add(tick(.3),2.62);add(tick(.3),2.74)
# 4.8 e dispersione 4.9-5.9
add(fft_f(noise(1.0),lo=500,hi=6000)*np.sin(np.pi*tt(1.0)/1.0)**2*.35,4.9)
for k in range(6):add(tick(.4),4.95+k*.15)
add(whoosh(.7,.4),4.85)
# 6.4-8.5 silenzio teso + riser
add(riser(2.1,.3),6.4);add(pad([note(m) for m in chords[0]],2.4,.1),6.4)
for k in range(4):add(kick(.5),7.2+k*.3) if False else None
add(tick(.5),6.6);add(tick(.5),7.0)
# 8.5 drop: beat pieno fino a 13.8
def full(t0,t1,g=1.0,arp=True):
    t=t0
    while t<t1-1e-6:
        bi=bar_of(t);beat=int(round((t-t0)/B))
        add(kick(.9*g),t);add(hat(.05,.25*g),t+B/2)
        if beat%2==1:add(clap(.35*g),t)
        add(bass(note(roots[bi]),.45,.5*g),t+B/2)
        if arp:
            for h in range(2):
                ai=(beat*2+h)%8;ar=[chords[bi][i%3]+12*(i//3) for i in range(8)]
                add(pluck(note(ar[ai]+12),.25,.22*g),t+h*B/2)
        t+=B
add(sub,8.5,.6);add(shutter(.6),8.5);add(flash(.35),8.1)
full(8.5,13.8)
for bar in range(4,8):
    s0=bar*2.0+.5
    if 8.5<=s0<13.8:add(pad([note(m) for m in chords[bar%4]],2.05,.1),s0)
# camere che arrivano e si agganciano
for i,ta in enumerate((8.7,8.95,9.2,9.45)):add(whoosh(.3,.25),ta);
for i,tl in enumerate((9.2,9.45,9.7,9.95)):add(ping(note(81+[0,4,7,12][i]),.3),tl)
# 11.0 REC su tutte: scatti in sequenza + colpo
add(whoosh(.5,.3),10.3);add(tick(.9),10.85);add(beep(900,.2,.4),10.85);add(sub,10.85,.55);add(flash(.3),10.5)
for i in range(4):add(shutter(.6),10.88+i*.08)
# 13.8-16.4 file: pellicola e atterraggi
add(whoosh(.5,.35),13.7);add(film(2.2,.5),14.2)
for i in range(4):
    add(shutter(.5),15.3+i*.3-.0);add(clapboard(.35),15.3+i*.3)
# 16.4-18.4 DaVinci: pad che sale + arpeggio sospeso
add(whoosh(.5,.35),16.3);add(pad([note(m) for m in chords[0]],2.4,.18),16.3)
for i in range(4):add(tick(.5),16.8+i*.18);add(ping(note(84),.12),16.8+i*.18)
for k in range(6):add(pluck(note([69,72,76,81,76,72][k]),.5,.14),16.5+k*.33)
add(riser(2.0,.28),16.6)
# 18.6 motto: tre colpi + flash
for k,tm in enumerate((18.6,18.95,19.3)):
    add(kick(1.0),tm);add(clap(.5),tm);add(flash(.3),tm-.3) if k==0 else None
    add(sine(note(57+[0,3,7][k]),.35)*np.exp(-tt(.35)/.15),tm,.4)
full(19.6,21.0,.9)
# 21.0 logo: flash, scatto, boom
add(flash(.4),20.65);add(shutter(.9),21.0);add(clapboard(.6),21.0);add(sub,21.0,.7)
add(fft_f(noise(1.2),hi=3000)*np.exp(-tt(1.2)/.35),21.0,.3)
add(whoosh(.5,.3),20.9)
# trasformazione GDC -> Ciak 22.6-25.6: pellicola, sweep, colpo a 24.1
add(film(3.0,.5),22.6);add(fft_f(noise(3.0),lo=300,hi=1500)*np.sin(np.pi*tt(3.0)/3.0)**2*.3,22.6)
add(pad([note(m-12) for m in chords[1]],3.0,.16),22.6)
for k in range(6):add(tick(.25),22.6+k*.5)
add(shutter(.9),24.1);add(clapboard(.7),24.1);add(sub,24.1,.6);add(fft_f(noise(1.2),hi=3000)*np.exp(-tt(1.2)/.35),24.1,.28)
add(shutter(.6),25.6);add(whoosh(.5,.3),25.5)
# outro
add(pad([note(m) for m in chords[0]],4.0,.16),21.0)
add(pad([note(m) for m in chords[0]],3.6,.16),25.4)
for k in range(5):add(pluck(note([69,72,76,72][k%4]),.5,.12),21.5+k*.5)
for k in range(7):add(pluck(note([69,72,76,72][k%4]),.5,.12),25.6+k*.5)
add(bass(note(45),2.0,.3),21.0);add(bass(note(45),2.0,.25),23.0);add(bass(note(45),2.0,.3),25.6)
add(tick(.3),26.2);add(tick(.3),26.8)
fo=np.ones(N);i=int((DUR-1.3)*SR);fo[i:]=np.linspace(1,0,N-i);mix*=fo
mix=np.tanh(mix*1.1);mix/=np.max(np.abs(mix))/.89
st=np.stack([mix,mix],1);d=int(.012*SR);st[d:,1]=mix[:-d]*.98
pcm=(st*32767).astype('<i2')
with wave.open('audio2.wav','wb') as w:
    w.setnchannels(2);w.setsampwidth(2);w.setframerate(SR);w.writeframes(pcm.tobytes())
print('ok')
