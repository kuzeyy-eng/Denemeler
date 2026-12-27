// Björling kapağı: node kapak.js -> kapak.png (1280x720)
const {chromium}=require('playwright');(async()=>{const b=await chromium.launch(),p=await b.newPage({viewport:{width:1920,height:1080},deviceScaleFactor:2/3});p.on('pageerror',e=>{throw e});await p.goto('file://'+__dirname+'/../flannan/film.html');await p.evaluate(()=>document.fonts.ready);
await p.evaluate(()=>{Kr.setAttribute('opacity',0);E.innerHTML='';sr=42;
// taş yığını (cairn): alttan üste daralan taşlar
let y=905,tas='';const R=[[4,150],[4,132],[3,140],[3,112],[2,124],[2,92],[1,104]];
R.forEach(([n,w],k)=>{const h=76-k*3,W=n*w;for(let i=0;i<n;i++){const x=1430-W/2+i*w+(rnd()-.5)*12,g=['#8b9da1','#76898e','#9aabae','#687c82'][(i+k*2)%4];tas+=`<path d="${puruz([[x+10,y],[x+2,y-h*.45],[x+18,y-h],[x+w-20,y-h+4],[x+w-3,y-h*.5],[x+w-12,y],[x+10,y]],7,40)}Z" fill="${g}" stroke="${C.k}" stroke-width="7" stroke-linejoin="round"/>`}y-=h-4});
const kar=`<path d="M0 930Q500 850 1000 890T1920 850V1080H0Z" fill="#dfe8ea" stroke="${C.k}" stroke-width="7"/><path d="M0 1010Q600 950 1200 990T1920 960V1080H0Z" fill="#c3d2d7"/>`;
const buz=`<g fill="#7f9aa5" stroke="${C.k}" stroke-width="5"><path d="M-20 800L90 735 190 765 300 705 430 765 560 735 700 800Z"/><path d="M1650 800L1750 700 1850 745 1960 660V800Z"/></g>`;
const mektup=`<g transform="translate(1120 830) rotate(-9)"><rect width="215" height="140" fill="#f3efe2" stroke="${C.k}" stroke-width="7"/><path d="M0 0L108 78 215 0" fill="none" stroke="${C.k}" stroke-width="6"/><circle cx="108" cy="78" r="19" fill="${C.r}" stroke="${C.k}" stroke-width="5"/></g>`;
Yn.setAttribute('opacity',1);Yn.innerHTML=gok('#1d3644','#24424f','#142a37')+yildiz(3)+buz+`<rect y="795" width="1920" height="200" fill="${C.d2}"/>`+kar+tas+mektup+TB(80,270,'HIS NEXT',178)+TB(80,450,'LETTER',178,{c:C.y})+TB(80,620,'NEVER CAME',150)});
await p.screenshot({path:__dirname+'/kapak.png'});await b.close()})()
