# zaman.js -> captions-en.srt (müzikli tam sese göre). Kullanım: python3 altyazi.py
import json,re,os
D=os.path.dirname(os.path.abspath(__file__))+'/';Z=json.loads(open(D+'zaman.js').read()[9:]);SUB=[]
for S in Z['sec']:
    t,s=S['x'],S['s']
    for m in re.finditer(r'(?:St\.|[^.?!])+[.?!]+"?',t):
        c=m[0].strip();b=m.start()+len(m[0])-len(m[0].lstrip());w=c.split();k=max(1,-(-len(c)//80));hed=len(c)/k;sat=[];cur='';st=b
        for x in w:
            if cur and len(cur)+1+len(x)>hed+8:sat.append((st,cur));st+=len(cur)+1;cur=x
            else:cur=(cur+' '+x).strip()
        sat.append((st,cur))
        for st,cur in sat:SUB.append((s[st],s[min(st+len(cur)-1,len(s)-1)]+.12,cur))
z=lambda x:'%02d:%02d:%02d,%03d'%(x//3600,x//60%60,x%60,round(x%1*1000)%1000)
with open(D+'captions-en.srt','w') as f:
    for n,(a,b,c) in enumerate(SUB,1):
        c=c.replace('Byurling','Björling').replace('Nordenshuld','Nordenskiöld')
        f.write(f"{n}\n{z(a)} --> {z(min(b+.3,SUB[n][0] if n<len(SUB) else 1e9))}\n{c}\n\n")
print(len(SUB),'satır, en uzun',max(len(c) for *_,c in SUB))
