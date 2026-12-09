import numpy as np, wave
SR=44100;DUR=20.3;N=int(SR*DUR)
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
# --- Grid 120 BPM
B=.5
roots=[45,41,48,43]  # A F C G (midi basso)
chords=[[57,60,64],[53,57,60],[60,64,67],[55,59,62]]
def bar_of(t):return int(t//2)%4
# intro 0-1.8: drone leggero + tick e whoosh al testo
add(pad([note(m) for m in chords[0]],2.4,.12),0)
add(whoosh(.5,.3),.3)
for k in range(4):add(tick(.3),.4+k*.18)
# loading 1.8-9.0: hat ottavi, basso, arpeggio crescenti
t=1.8
while t<9.0-1e-6:
    bi=bar_of(t);prog=(t-1.8)/7.2
    add(hat(.04,.15+.2*prog),t)
    if abs((t*2)%1)<1e-6 or True: pass
    add(bass(note(roots[bi]+12*0),.45,.35),t) if int(round(t/B))%2==0 else None
    if t>=3.0:
        arp=[chords[bi][i%3]+12*(i//3 if i<6 else 1) for i in range(8)]
        add(pluck(note(arp[int(round(t/B))%8]+12),.3,.2*min(1,prog*2)),t)
    t+=B/2 if t>=3.5 else B
# pad continuo 1.8-9
for bar in range(1,5):
    s0=bar*2.0
    if 1.8<=s0<9: add(pad([note(m) for m in chords[bar%4]],2.05,.1),s0)
# riser 4-9
add(riser(5.0,.26),4.0)
# stallo 99% 7.0-8.5: battito cardiaco
for k in range(3):
    add(kick(.5),7.0+k*.5);add(kick(.35),7.0+k*.5+.18)
# bacchetta si alza 8.5-8.9: tick di scatto
add(tick(.6),8.5);add(tick(.5),8.7)
# colpo 9.0: clapboard + flash + scatto
add(clapboard(1.0),9.0)
add(shutter(.9),9.0)
add(flash(.5),8.62)  # carica del flash che culmina a 9.0 circa
# botto: sub + rumore
sub=sine(50,1.2)*np.exp(-tt(1.2)/.4)*1.0;add(sub,9.0,.7)
add(fft_f(noise(1.2),hi=3000)*np.exp(-tt(1.2)/.35),9.0,.35)
# logo reveal 9.4: secondo scatto e whoosh
add(shutter(.6),9.4);add(whoosh(.5,.35),9.3)
# sezione piena 9.0-11.0: kick 4/4, hat, basso, arpeggio
def full(t0,t1,g=1.0):
    t=t0
    while t<t1-1e-6:
        bi=bar_of(t);beat=int(round((t-t0)/B))
        add(kick(.9*g),t)
        add(hat(.05,.25*g),t+B/2)
        if beat%2==1:add(clap(.35*g),t)
        add(bass(note(roots[bi]),.45,.5*g),t+B/2)
        for h in range(2):
            ai=(beat*2+h)%8;arp=[chords[bi][i%3]+12*(i//3) for i in range(8)]
            add(pluck(note(arp[ai]+12),.25,.22*g),t+h*B/2)
        t+=B
full(9.0,11.0)
add(pad([note(m) for m in chords[0]],2.0,.14),9.0)
# rewind pellicola 11.0-14.2
add(film(3.2,.55),11.0)
sweep=fft_f(noise(3.2),lo=300,hi=1500)*np.sin(np.pi*tt(3.2)/3.2)**2*.35;add(sweep,11.0)
# rumore musicale ridotto: pad che scende
add(pad([note(m-12) for m in chords[1]],3.4,.18),11.0)
for k in range(6):add(tick(.25),11.0+k*.5)
# approdo 14.2: scatto + colpo
add(shutter(.9),14.2);add(clapboard(.6),14.2);add(sub[:int(.8*SR)],14.2,.5)
# testi: pop
for tx in (14.8,16.2):add(whoosh(.3,.25),tx-.05);add(tick(.5),tx+.1)
# outro: pad + arpeggio dolce
add(pad([note(m) for m in chords[0]],3.0,.16),14.4)
add(pad([note(m) for m in chords[3]],3.0,.14),16.4)
for k in range(8):add(pluck(note([69,72,76,72][k%4]),.5,.12),15.0+k*.5)
for k in range(3):add(bass(note(45),1.2,.3),14.6+k*2.0)
add(tick(.3),17.4)
# fade out
fo=np.ones(N);i=int((DUR-1.2)*SR);fo[i:]=np.linspace(1,0,N-i);mix*=fo
mix=np.tanh(mix*1.1)
mix/=np.max(np.abs(mix))/.89
st=np.stack([mix,mix],1)
# leggero stereo: ritardo di 12ms
d=int(.012*SR);st[d:,1]=mix[:-d]*.98
pcm=(st*32767).astype('<i2')
with wave.open('audio.wav','wb') as w:
    w.setnchannels(2);w.setsampwidth(2);w.setframerate(SR);w.writeframes(pcm.tobytes())
print('ok',DUR)
