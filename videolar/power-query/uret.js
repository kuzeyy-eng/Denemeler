// node uret.js kare 1 5 12   -> deneme kareleri | node uret.js -> tam video
const {chromium}=require('playwright'),fs=require('fs'),path=require('path'),{spawn,execFileSync}=require('child_process');
const D=__dirname,T=process.env.GECICI||path.join(D,'gecici'),FPS=30,N=60*FPS,W=4;fs.mkdirSync(T,{recursive:true});
(async()=>{const b=await chromium.launch();
const pg=async()=>{const p=await b.newPage({viewport:{width:1080,height:1920}});p.on('pageerror',e=>{throw e});await p.goto('file://'+D+'/sahneler.html');await p.evaluate(()=>document.fonts.ready);return p};
if(process.argv[2]=='kare'){const p=await pg();for(const t of process.argv.slice(3)){await p.evaluate(t=>render(t),+t);await p.screenshot({path:`${T}/k_${String(t).padStart(5,'0')}.png`})}return b.close()}
const p0=await pg(),M=await p0.evaluate(()=>META);fs.writeFileSync(T+'/meta.json',JSON.stringify(M));
const z=s=>{const m=Math.round(s*1000);return `00:${String(Math.floor(m/60000)).padStart(2,'0')}:${String(Math.floor(m/1000)%60).padStart(2,'0')},${String(m%1000).padStart(3,'0')}`};
fs.writeFileSync(D+'/captions-en.srt',M.CAPS.map((c,i)=>`${i+1}\n${z(c[0])} --> ${z(c[1])}\n${c[2]}\n`).join('\n'));
execFileSync('python3',[D+'/ses.py',T+'/meta.json',T+'/ses.wav'],{stdio:'inherit'});
await Promise.all([...Array(W).keys()].map(async w=>{const p=await pg(),f=spawn('ffmpeg',['-y','-loglevel','error','-f','image2pipe','-framerate',FPS,'-c:v','mjpeg','-i','-','-vf','scale=out_color_matrix=bt709:out_range=tv,format=yuv420p','-c:v','libx264','-crf','17','-preset','medium','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709',`${T}/p${w}.mp4`],{stdio:['pipe','inherit','inherit']});
const end=new Promise((r,j)=>f.on('close',c=>c?j(Error('ffmpeg '+c)):r()));
for(let i=N/W*w;i<N/W*(w+1);i++){await p.evaluate(t=>render(t),i/FPS);if(!f.stdin.write(await p.screenshot({type:'jpeg',quality:96})))await new Promise(r=>f.stdin.once('drain',r))}f.stdin.end();await end}));
await b.close();fs.writeFileSync(T+'/l.txt',[...Array(W).keys()].map(w=>`file 'p${w}.mp4'`).join('\n'));
execFileSync('ffmpeg',['-y','-loglevel','error','-f','concat','-safe','0','-i',T+'/l.txt','-i',T+'/ses.wav','-c:v','copy','-af','loudnorm=I=-16:TP=-1.5:LRA=11','-ar','48000','-c:a','aac','-b:a','192k','-t','60','-movflags','+faststart',D+'/power-query-60s-en.mp4'],{stdio:'inherit'});
})().catch(e=>{console.error(e);process.exit(1)});
