# Özgün, telifsiz arka plan müziği ve tıklama sesleri (tamamen kodla üretilir)
import sys,json,wave,numpy as np
M=json.load(open(sys.argv[1]));R=48000;n=60*R;o=np.zeros(n+3*R);rng=np.random.default_rng(3)
def add(t,s,g):
    i=int(t*R);o[i:i+len(s)]+=s[:len(o)-i]*g
hz=lambda m:440*2**((m-69)/12)
def pluck(m,d=.7):
    t=np.arange(int(d*R))/R;f=hz(m);return (np.sin(2*np.pi*f*t)*np.exp(-6*t)+.3*np.sin(2*np.pi*4*f*t)*np.exp(-22*t))*np.minimum(1,t/.004)
def pad(m,d):
    t=np.arange(int(d*R))/R;e=np.minimum(1,t/.4)*np.minimum(1,(d-t)/.5);return sum(np.sin(2*np.pi*hz(m)*k*t)/k**2 for k in(1.002,2,3))*e
def kick():
    t=np.arange(int(.25*R))/R;return np.sin(2*np.pi*(48*t+3.2*(1-np.exp(-30*t))))*np.exp(-14*t)
B=.6;ch=[[57,60,64,67],[53,57,60,64],[48,55,60,64],[55,59,62,67]]  # 100 bpm
for b in range(25):
    c=ch[b%4];t0=b*4*B
    for m in c:add(t0,pad(m,4*B+.3),.035)
    add(t0,pad(c[0]-12,4*B),.09)
    for i,x in enumerate([0,2,1,3,2,1,3,2]):add(t0+i*B/2,pluck(c[x]+12),.10 if i%2 else .14)
    if 14<=t0+.01:
        for i in range(4):add(t0+i*B,kick(),.28 if i%2==0 else .14)
def noise(d,k):
    s=rng.standard_normal(int(d*R));return np.convolve(s,np.ones(k)/k,'same')
for c in M['CLICKS']:
    s=noise(.03,3)*np.exp(-np.arange(int(.03*R))/R*220);add(c,s,.5);add(c+.09,s,.25)
for s0 in M['SC'][1:-1]:
    s=noise(.4,24);s*=np.sin(np.linspace(0,np.pi,len(s)))**2;add(s0-.2,s,.35)
o=o[:n];o[-2*R:]*=np.linspace(1,0,2*R);o/=np.abs(o).max()*1.2
w=wave.open(sys.argv[2],'wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(R);w.writeframes((o*32767).astype('<i2').tobytes())
