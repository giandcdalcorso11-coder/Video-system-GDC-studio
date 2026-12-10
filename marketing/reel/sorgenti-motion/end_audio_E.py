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
