# Bölümleri nefes boşluklarıyla birleştirir; müzik ve deniz sesini üretir; zaman.js ve altyazı yazar
import json,re,subprocess,os,wave,numpy as np
D=os.path.dirname(os.path.abspath(__file__))+'/';R=44100
PARA,BOL,BAS,SON=.75,1.9,4.1,9.0  # BAS: ilk 3-4 saniyede kapak görünür
def oku(f):return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-af','loudnorm=I=-17:TP=-2:LRA=9','-ar',str(R),'-ac','1','-f','f32le','-'],capture_output=True).stdout,np.float32)
par=[np.zeros(int(BAS*R),np.float32)];T=BAS;SEC=[];SUB=[]
GERI={'Ellan More':'Eilean Mòr','Arktor':'Archtor'}
for i in range(1,11):
    d=json.load(open(f'{D}ses/{i:02}.json'));t=d['metin'];s=np.array(d['s']);e=np.array(d['e']);a=oku(f'{D}ses/{i:02}.mp3')
    off=np.zeros(len(t));bas=T;son=0;ek=0
    for m in re.finditer(r'\n\n',t):
        kes=(e[m.start()-1]+s[m.end()])/2;n=int(kes*R);p=a[son:n].copy();f=min(400,len(p)//2);p[-f:]*=np.linspace(1,0,f)
        par+=[p,np.zeros(int(PARA*R),np.float32)];son=n;ek+=PARA;off[m.end():]=ek
    par+=[a[son:],np.zeros(int(BOL*R),np.float32)]
    S=(bas+s+off).round(3);E=(bas+e+off).round(3);T=bas+len(a)/R+ek+BOL
    SEC.append({'t0':round(bas,3),'t1':round(T,3),'x':t,'s':S.tolist()})
    for m in re.finditer(r'[^.?!]+[.?!]+"?',t):
        c=m[0].strip();b=m.start()+len(m[0])-len(m[0].lstrip())
        # uzun cümleyi en fazla 80 karakterlik satırlara böl
        w=c.split(' ');sat=[];cur='';q=b;st=b
        k=max(1,-(-len(c)//80));hed=len(c)/k
        for x in w:
            if cur and len(cur)+1+len(x)>hed+8:sat.append((st,cur));st+=len(cur)+1;cur=x
            else:cur=(cur+' '+x).strip()
        sat.append((st,cur))
        for st,cur in sat:SUB.append((S[st],E[min(st+len(cur)-1,len(E)-1)],cur))
par.append(np.zeros(int(SON*R),np.float32));v=np.concatenate(par);TOP=len(v)/R
open(D+'zaman.js','w').write('window.Z='+json.dumps({'top':round(TOP,3),'sec':SEC},ensure_ascii=False))
z=lambda x:f"{int(x//3600):02}:{int(x//60)%60:02}:{int(x)%60:02},{int(round(x%1*1000))%1000:03}"
with open(D+'captions-en.srt','w') as f:
    for n,(a,b,c) in enumerate(SUB,1):
        for x,y in GERI.items():c=c.replace(x,y)
        nx=SUB[n][0] if n<len(SUB) else 1e9;f.write(f"{n}\n{z(a)} --> {z(min(b+.25,nx))}\n{c}\n\n")
# --- müzik + deniz (tamamen kodla, telifsiz)
N=len(v);rng=np.random.default_rng(5);t=np.arange(N)/R
def lp(x,c):
    X=np.fft.rfft(x);f=np.fft.rfftfreq(len(x),1/R);return np.fft.irfft(X/(1+(f/c)**2),len(x))
nz=rng.standard_normal(R*47);deniz=lp(nz,420);deniz/=deniz.std();deniz=np.tile(deniz,N//len(deniz)+1)[:N]*(.35+.65*(.5+.5*np.sin(2*np.pi*t/9.3)*np.cos(2*np.pi*t/23.1)))
muz=np.zeros(N);AK=[[38,45,50,53],[34,41,46,50],[36,43,48,51],[33,40,45,52]];hz=lambda m:440*2**((m-69)/12);L=14.0;q=0;x0=0.
while x0<TOP-1:
    n=int((L+5)*R);a=int(x0*R);n=min(n,N-a);u=np.arange(n)/R;env=np.minimum(1,u/5)*np.clip((L+5-u)/5,0,1)
    for m in AK[q%4]:
        for det in(.998,1.003):muz[a:a+n]+=env*(np.sin(2*np.pi*hz(m)*det*u)+.25*np.sin(4*np.pi*hz(m)*det*u))*.12
    m=AK[q%4][(q*2+1)%4]+24;b=a+int(6.5*R);n2=min(int(5*R),N-b)
    if n2>0:u=np.arange(n2)/R;muz[b:b+n2]+=.12*np.sin(2*np.pi*hz(m)*u)*np.exp(-1.1*u)*np.minimum(1,u/.02)
    x0+=L;q+=1
def an(i,ph):s=SEC[i-1];return s['s'][s['x'].index(ph)]
g=np.ones(N)
def bosluk(a,b,sv):
    r=int(.8*R);i,j=int(a*R),int(b*R);g[i:i+r]*=np.linspace(1,sv,r);g[i+r:j]*=sv;g[j:j+r]*=np.linspace(sv,1,r)
bosluk(an(1,'went dark'),an(1,'When a boat'),.05);bosluk(an(5,'Moore ran.')-.8,an(5,'He came back'),.1);bosluk(an(9,'He ran.')-.6,an(9,'It fits.'),.1)
def dalga(a,g0,d=5):
    n=int(d*R);u=np.arange(n)/R;w=lp(rng.standard_normal(n),900);w/=w.std();i=int(a*R);mix[i:i+n]+=g0*w*np.minimum(1,(u/1.6)**2)*np.exp(-np.maximum(0,u-1.7)*1.3)
mix=v.astype(float)+.020*deniz+.085*muz*g
dalga(an(9,'came down')-1.2,.10);dalga(an(9,'He ran.')+1.2,.10)
f=int(4*R);mix[-f:]*=np.linspace(1,0,f);pk=np.abs(mix).max();mix*=min(1,.95/pk)
w=wave.open(D+'ses/tam.wav','wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(R);w.writeframes((mix*32767).astype('<i2').tobytes())
print('toplam',round(TOP/60,2),'dk',len(SUB),'altyazı satırı; en uzun',max(len(c) for *_,c in SUB))
