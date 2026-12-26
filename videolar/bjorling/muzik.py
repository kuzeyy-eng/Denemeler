# Uyku öncesi arka fon müziği üretir ve 10 anlatım parçasıyla karıştırır (telifsiz, tamamen kodla)
# Kullanım: python3 muzik.py PARCA_KLASORU CIKTI_KLASORU
import sys,json,re,subprocess,wave,numpy as np
G,C=sys.argv[1:3];R=44100;BAS,ARA,SON=4.0,2.2,10.0
FARK=22      # müzik anlatımdan kaç dB (LUFS) aşağıda
SES=-16.0    # anlatım hedefi (stereo)
def lufs(f):
    e=subprocess.run(['ffmpeg','-hide_banner','-i',f,'-af','ebur128=peak=true','-f','null','-'],capture_output=True,text=True).stderr
    return float(re.findall(r'I:\s+(-?[\d.]+) LUFS',e)[-1]),float(re.findall(r'Peak:\s+(-?[\d.]+)',e)[-1])
def yaz(f,x):
    w=wave.open(f,'wb');w.setnchannels(x.shape[1]);w.setsampwidth(2);w.setframerate(R);w.writeframes((np.clip(x,-1,1)*32767).astype('<i2').tobytes());w.close()
par=[np.zeros(int(BAS*R),np.float32)];n=len(par[0]);Z=[]
for i in range(1,11):
    a=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f'{G}/{i:02}.mp3','-ar',str(R),'-ac','1','-f','f32le','-'],capture_output=True).stdout,np.float32)
    d=json.load(open(f'{G}/{i:02}.json'));t0=n/R
    Z.append({'no':i,'t0':round(t0,3),'metin':d['metin'],'s':[round(t0+x,3) for x in d['s']],'e':[round(t0+x,3) for x in d['e']]})
    g=np.zeros(int((ARA if i<10 else SON)*R),np.float32);par+=[a,g];n+=len(a)+len(g)
v=np.concatenate(par);N=len(v);T=N/R
hz=lambda m:440*2**((m-69)/12);rng=np.random.default_rng(1892)
mz=np.zeros((N,2));AK=[[50,57,62,66,69],[47,54,59,62,69],[43,50,59,62,66],[45,52,57,62,64]];L=18.0;x0=0.;q=0
while x0<T:
    a=int(x0*R);k=min(int((L+7)*R),N-a);u=np.arange(k)/R;env=np.sin(np.pi/2*np.minimum(1,u/7))**2*np.sin(np.pi/2*np.clip((L+7-u)/7,0,1))**2
    for j,m in enumerate(AK[q%4]):
        f=hz(m);pan=.5+.28*np.sin(j*2.1+q)
        nefes=1+.18*np.sin(2*np.pi*u/(9+j*1.7)+j)
        for ch,det in((0,.9988),(1,1.0012)):
            s=np.sin(2*np.pi*f*det*u+j)+.22*np.sin(4*np.pi*f*det*u)+.06*np.sin(6*np.pi*f*det*u)
            mz[a:a+k,ch]+=s*env*nefes*(1-pan if ch==0 else pan)*(.9 if j<2 else .75)*.12
    for w in ([5.5,13.0] if q%2 else [9.0]):   # seyrek, yumuşak notalar
        m=AK[q%4][2+rng.integers(3)]+12;b=a+int((w+rng.random()*1.5)*R);k2=min(int(7*R),N-b)
        if k2>0:
            u=np.arange(k2)/R;s=(np.sin(2*np.pi*hz(m)*u)+.2*np.sin(4*np.pi*hz(m)*u)*np.exp(-2*u))*np.exp(-.75*u)*np.minimum(1,u/.05)*np.clip((7-u)/1.5,0,1)*.075
            p=.35+.3*rng.random();mz[b:b+k2,0]+=s*(1-p);mz[b:b+k2,1]+=s*p
    x0+=L;q+=1
r=int(4*R);mz[:r]*=np.linspace(0,1,r)[:,None]**2;r=int(8*R);mz[-r:]*=np.linspace(1,0,r)[:,None]**2
mz*=.5/np.abs(mz).max();yaz(C+'/m.wav',mz);yaz(C+'/v.wav',v[:,None])
lv=lufs(C+'/v.wav')[0]+3.01;lm,_=lufs(C+'/m.wav');gv=10**((SES-lv)/20);gm=10**((SES-FARK-lm)/20)
v2=v*gv;tepe=.80;ust=np.abs(v2)>tepe;v2=np.where(ust,np.sign(v2)*(tepe+(1-tepe)*.7*np.tanh((np.abs(v2)-tepe)/((1-tepe)*.7))),v2)
yaz(C+'/muzik.wav',mz*gm);yaz(C+'/tam.wav',v2[:,None]+mz*gm)
json.dump(Z,open(C+'/bjorling-zaman.json','w'),ensure_ascii=False)
for a,b in(('tam','bjorling-tam-muzikli'),('muzik','bjorling-yalniz-muzik')):
    subprocess.run(['ffmpeg','-y','-v','error','-i',f'{C}/{a}.wav','-b:a','192k',f'{C}/{b}.mp3'],check=True)
print('süre',f'{int(T//60)}:{int(T%60):02}','| yumuşatılan tepe örneği',int(ust.sum()))
print('tam',lufs(C+'/tam.wav'),'müzik',lufs(C+'/muzik.wav'))
for z in Z:print(f"{int(z['t0']//60)}:{int(z['t0']%60):02}",z['no'],end=' | ')
