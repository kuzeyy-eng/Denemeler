// Kapak: node kapak.js -> kapak.png (1280x720)
const {chromium}=require('playwright');(async()=>{const b=await chromium.launch(),p=await b.newPage({viewport:{width:1920,height:1080},deviceScaleFactor:2/3});await p.goto('file://'+__dirname+'/film.html');
await p.evaluate(()=>{Kr.setAttribute('opacity',0);E.innerHTML='';Yn.setAttribute('opacity',1);Yn.innerHTML=gok('#1d3644','#24424f','#142a37')+yildiz(3)+`<g transform="translate(1420 900) scale(1.35)">${fener(20,-238,1.55,0)}<path d="${ADAP}" fill="#4a5f5e" stroke="#0c1a24" stroke-width="5"/></g>`+deniz(3,900)+`<rect width="1920" height="1080" fill="#0c1a24" opacity=".25"/>`+TB(80,560,'11',620,{c:C.y})+TB(95,740,'NIGHTS',190)+TB(95,920,'DARK',190)});
await p.screenshot({path:__dirname+'/kapak.png'});await b.close()})()
