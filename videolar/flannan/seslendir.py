# Senaryoyu bölüm bölüm okutur, kelime zamanlarını kaydeder. Kullanım: python3 seslendir.py SES_ID [bölüm no ...]
import json,re,subprocess,sys,base64,os
from concurrent.futures import ThreadPoolExecutor
D=os.path.dirname(os.path.abspath(__file__));V=sys.argv[1]
s=open(D+'/senaryo.md').read().split('## Anlatım ve sahneler')[1].split('## Kaynak kontrolü')[0]
B=[re.sub(r'(?m)^\*Görsel.*$','',b.split('\n',1)[1]).strip() for b in re.split(r'\n### ',s)[1:]]
SOY={'Eilean Mòr':'Ellan More','Archtor':'Arktor'}  # yalnızca okunuş
def yap(i):
    t=B[i-1]
    for a,b in SOY.items():t=t.replace(a,b)
    j=f'{D}/ses/{i:02}';json.dump({"text":t,"model_id":"eleven_v4","voice_settings":{"stability":.5,"similarity_boost":.75}},open(j+'.istek','w'))
    r=subprocess.run(['curl','-sS','--max-time','170','-H','Content-Type: application/json','--data','@'+j+'.istek',f'https://api.elevenlabs.io/v1/text-to-speech/{V}/with-timestamps?output_format=mp3_44100_128'],capture_output=True,text=True)
    os.remove(j+'.istek')
    try:d=json.loads(r.stdout)
    except Exception:return i,'HATA',r.stderr+r.stdout[:200]
    if 'audio_base64' not in d:return i,'HATA',str(d)[:300]
    open(j+'.mp3','wb').write(base64.b64decode(d['audio_base64']));a=d['alignment']
    json.dump({'metin':t,'k':a['characters'],'s':a['character_start_times_seconds'],'e':a['character_end_times_seconds']},open(j+'.json','w'))
    return i,'tamam',len(t),round(a['character_end_times_seconds'][-1],1)
with ThreadPoolExecutor(3) as p:
    for r in p.map(yap,[int(x) for x in sys.argv[2:]] or range(1,len(B)+1)):print(*r,flush=True)
