import numpy as np, wave
SR=44100;DUR=27.0;N=int(SR*DUR)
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
OUTWAV='audio5.wav';E=5.0
add(pad([note(m) for m in chords[0]],2.0,.1),0);add(whoosh(.5,.3),.3)
for k in range(3):add(tick(.3),.5+k*.2)
full(1.8,22.6,.7)
add(pad([note(m) for m in chords[0]],3.0,.12),1.8)
for x in (1.8,3.9,5.8,15.0,17.4,20.2):add(whoosh(.35,.28),x-.12);add(tick(.5),x)
for i in range(4):
    for k in range(6):add(tick(.25),2.3+i*.4+k*.1)
add(tick(.9),4.2);add(ping(note(76),.25),4.2);add(tick(.9),4.7);add(ping(note(81),.25),4.7);add(tick(.9),5.2);add(ping(note(88),.3),5.2)
# viste
add(tick(.8),6.4);add(ping(note(79),.2),6.9);add(tick(.8),6.9);add(ping(note(83),.2),7.2);add(tick(.8),7.2);add(ping(note(86),.25),7.7)
add(whoosh(.3,.3),8.0);add(tick(.7),8.1)
add(tick(.9),9.2);add(ping(note(84),.25),9.2);add(whoosh(.35,.3),9.4)
add(whoosh(.3,.3),10.0);add(tick(.7),10.1)
for tw in (10.8,11.5):add(whoosh(.35,.3),tw);add(tick(.7),tw+.3)
add(whoosh(.3,.3),12.4);add(tick(.7),12.5)
add(tick(.9),13.2);add(whoosh(.5,.25),13.2);add(tick(.9),13.7)
add(tick(.9),13.9);tt_=tt(1.0);add(np.sin(2*np.pi*np.cumsum(400+900*(tt_/1.0))/SR)*np.sin(np.pi*tt_/1.0)*.14,13.95);add(ping(note(88),.3),14.9)
# tema
add(tick(.9),15.6);add(flash(.3),15.75);add(tick(.9),16.3);add(tick(.9),16.9);add(ping(note(84),.2),16.9)
# sicurezza
for i in range(3):add(ping(note(81+[0,4,7][i]),.35),17.7+i*.8);add(shutter(.3),17.7+i*.8)
# cloud
t=tt(1.2);add(np.sin(2*np.pi*np.cumsum(500+700*(t/1.2))/SR)*np.sin(np.pi*t/1.2)*.15,20.3)
add(pad([note(m+12) for m in chords[0]],2.0,.12),20.2)
# chiusura comune con offset E
add(tick(.6),17.9+E);add(tick(.5),18.1+E);add(riser(.8,.2),17.5+E)
add(flash(.4),17.95+E);add(clapboard(.9),18.3+E);add(shutter(.9),18.3+E);add(sub,18.3+E,.7)
add(fft_f(noise(1.2),hi=3000)*np.exp(-tt(1.2)/.35),18.3+E,.3)
add(shutter(.6),18.7+E);add(whoosh(.5,.35),18.6+E)
add(pad([note(m) for m in chords[0]],3.6,.16),18.7+E)
for k in range(7):add(pluck(note([69,72,76,72][k%4]),.5,.12),19.2+E+k*.5)
add(bass(note(45),2.0,.3),18.7+E);add(bass(note(45),1.5,.25),20.7+E)
add(tick(.3),20.4+E);add(tick(.3),21.1+E)
fo=np.ones(N);i=int((DUR-1.3)*SR);fo[i:]=np.linspace(1,0,N-i);mix*=fo
mix=np.tanh(mix*1.1);mix/=np.max(np.abs(mix))/.89
st=np.stack([mix,mix],1);d=int(.012*SR);st[d:,1]=mix[:-d]*.98
pcm=(st*32767).astype('<i2')
with wave.open(OUTWAV,'wb') as w:
    w.setnchannels(2);w.setsampwidth(2);w.setframerate(SR);w.writeframes(pcm.tobytes())
print('ok')
