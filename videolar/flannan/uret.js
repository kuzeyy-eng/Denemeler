// node uret.js kare [saniye...] : deneme kareleri (boşsa her sahnenin sonu) | node uret.js parca K N : N parçanın K'sı | node uret.js birlestir N
const {chromium}=require('playwright'),fs=require('fs'),{spawn,execFileSync}=require('child_process');
const D=__dirname,T=process.env.GECICI||D+'/gecici',FPS=24;fs.mkdirSync(T,{recursive:true});const[,,M,...A]=process.argv;
const TOP=JSON.parse(fs.readFileSync(D+'/zaman.js','utf8').slice(9)).top,N=Math.floor(TOP*FPS);
(async()=>{
if(M=='birlestir'){fs.writeFileSync(T+'/l.txt',[...Array(+A[0]).keys()].map(k=>`file 'p${k}.mp4'`).join('\n'));return execFileSync('ffmpeg',['-y','-loglevel','error','-f','concat','-safe','0','-i',T+'/l.txt','-i',D+'/ses/tam.wav','-c:v','copy','-af','loudnorm=I=-14:TP=-1.5:LRA=11','-ar','48000','-c:a','aac','-b:a','192k','-shortest','-movflags','+faststart',T+'/flannan.mp4'],{stdio:'inherit'})}
const b=await chromium.launch(),p=await b.newPage({viewport:{width:1920,height:1080}});p.on('pageerror',e=>{console.error(e);process.exit(1)});await p.goto('file://'+D+'/film.html');await p.evaluate(()=>document.fonts.ready);
if(M=='kare'){const Q=A.length?A.map(Number):await p.evaluate(()=>SAH.map((s,i)=>(SAH[i+1]?SAH[i+1].b:Z.top-1.6)-.15));for(let i=0;i<Q.length;i++){await p.evaluate(t=>render(t),Q[i]);await p.screenshot({path:`${T}/k${String(i).padStart(2,'0')}.jpg`,type:'jpeg',quality:85})}console.log(Q.map((q,i)=>i+':'+q.toFixed(1)).join(' '));return b.close()}
const k=+A[0],n=+A[1],f=spawn('ffmpeg',['-y','-loglevel','error','-f','image2pipe','-framerate',FPS,'-c:v','mjpeg','-i','-','-vf','scale=out_color_matrix=bt709:out_range=tv,format=yuv420p','-c:v','libx264','-threads','1','-crf','19','-preset','veryfast','-tune','animation','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709',`${T}/p${k}.mp4`],{stdio:['pipe','inherit','inherit']});
const end=new Promise((r,j)=>f.on('close',c=>c?j(Error('ffmpeg '+c)):r()));
for(let i=Math.floor(N*k/n);i<Math.floor(N*(k+1)/n);i++){await p.evaluate(t=>render(t),i/FPS);if(!f.stdin.write(await p.screenshot({type:'jpeg',quality:93})))await new Promise(r=>f.stdin.once('drain',r))}
f.stdin.end();await end;await b.close()})().catch(e=>{console.error(e);process.exit(1)});
