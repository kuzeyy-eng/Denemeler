import fs from 'fs';import {feature} from 'topojson-client';import {geoMercator,geoPath} from 'd3-geo';import {createRequire} from 'module';
const {chromium}=createRequire('/')('playwright');
const w=JSON.parse(fs.readFileSync('node_modules/world-atlas/land-10m.json'));const land=feature(w,w.objects.land);
const pr=geoMercator().center([-6.55,58.0]).scale(21500).translate([1080,560]).clipExtent([[-50,-50],[1970,1130]]);const polys=(land.features||[land]).flatMap(f=>f.geometry.type=='Polygon'?[f.geometry.coordinates]:f.geometry.coordinates).filter(c=>c[0].every(([x,y])=>x>-15&&x<5&&y>49&&y<62));
const d=geoPath(pr)({type:'MultiPolygon',coordinates:polys});
const F=pr([-7.588,58.288]),B=pr([-6.75,58.21]);console.log(F,B);
const defs=`<defs><filter id="r"><feTurbulence baseFrequency=".035" numOctaves="3" seed="4"/><feDisplacementMap in="SourceGraphic" scale="5"/></filter>
<pattern id="h" width="9" height="9" patternUnits="userSpaceOnUse" patternTransform="rotate(38)"><path d="M0 0V9" stroke="#0c1a24" stroke-width="2" opacity=".55"/></pattern>
<radialGradient id="g"><stop offset="0" stop-color="#ffd25e" stop-opacity=".75"/><stop offset="1" stop-color="#ffd25e" stop-opacity="0"/></radialGradient></defs>
<style>text{font-family:Inter;fill:#e8eef0}.b{font-weight:800}.s{fill:#a9bcc5}</style>`;
let waves='';for(let y=40;y<1080;y+=62)for(let x=(y%124?30:95);x<1920;x+=170)waves+=`<path d="M${x} ${y}q11-9 22 0t22 0" stroke="#2b4656" stroke-width="3" fill="none"/>`;
const map=`<svg xmlns="http://www.w3.org/2000/svg" width="1920" height="1080">${defs}<rect width="1920" height="1080" fill="#142a37"/>${waves}
<g filter="url(#r)"><path d="${d}" fill="#7f9490" stroke="#0c1a24" stroke-width="5"/><path d="${d}" fill="url(#h)" opacity=".55"/></g>
<path d="M${B}Q${(F[0]+B[0])/2} ${F[1]-70} ${F}" fill="none" stroke="#ffd25e" stroke-width="6" stroke-dasharray="6 16" stroke-linecap="round"/>
<circle cx="${F[0]}" cy="${F[1]}" r="150" fill="url(#g)"/><circle cx="${F[0]}" cy="${F[1]}" r="11" fill="#ffd25e"/>
<text class="b" x="${F[0]-40}" y="${F[1]-90}" text-anchor="middle" font-size="58">Flannan Isles</text>
<text class="b" x="${B[0]+30}" y="${B[1]-45}" font-size="50" style="fill:#0c1a24">Lewis</text>
<text class="s" x="110" y="${F[1]+260}" font-size="40">Atlantic Ocean</text>
<text class="b" x="110" y="930" font-size="96">20 miles</text><text class="s" x="112" y="990" font-size="40">of open sea to the nearest help</text></svg>`;
// kesit: deniz y=930, 1 ft = 3.3 px
const Y=f=>930-f*3.3;
const ruler=[[70,'70 ft','crane platform'],[110,'110 ft','the box of ropes']].map(([f,a,b])=>`<path d="M250 ${Y(f)}H${f==70?930:1050}" stroke="${f==110?'#ffd25e':'#a9bcc5'}" stroke-width="4" stroke-dasharray="4 14" stroke-linecap="round"/><text class="b" x="225" y="${Y(f)+18}" text-anchor="end" font-size="52" ${f==110?'style="fill:#ffd25e"':''}>${a}</text><text x="262" y="${Y(f)-18}" font-size="36">${b}</text>`).join('');
const sec=`<svg xmlns="http://www.w3.org/2000/svg" width="1920" height="1080">${defs}<rect width="1920" height="1080" fill="#1d3644"/>
<g filter="url(#r)"><path d="M0 300Q400 240 800 300T1920 250V0H0Z" fill="#17303d"/><path d="M0 170Q500 120 900 180T1920 110V0H0Z" fill="#142a37"/>
<path d="M1920 1080V215L1560 230 1390 262 1330 330 1255 385 1215 470 1120 545 1040 567 1010 640 940 699 830 699 800 790 742 842 720 930 700 1080Z" fill="#7f9490" stroke="#0c1a24" stroke-width="6"/>
<path d="M1920 1080V215L1560 230 1390 262 1330 330 1255 385 1215 470 1120 545 1040 567 1010 640 940 699 830 699 800 790 742 842 720 930 700 1080Z" fill="url(#h)" opacity=".5"/>
<path d="M1920 1080V215L1560 230 1390 262 1500 330 1470 520 1560 760 1510 1080Z" fill="#5f7674"/></g>
<circle cx="1690" cy="38" r="190" fill="url(#g)"/>
<g stroke="#0c1a24" stroke-width="5"><path d="M1655 222L1664 74H1716L1725 222Z" fill="#e8eef0"/><rect x="1654" y="62" width="72" height="13" fill="#0c1a24"/><rect x="1670" y="22" width="40" height="40" fill="#ffd25e"/><path d="M1662 22Q1690-10 1718 22Z" fill="#0c1a24"/><path d="M1725 222V172H1822V222Z" fill="#c9d4d6"/><path d="M1718 174L1773 146 1830 174Z" fill="#0c1a24"/></g>
<g stroke="#a9bcc5" stroke-width="8" stroke-linecap="round" fill="none"><path d="M870 696V600L800 560M870 640L838 582"/><path d="M905 696V668M935 694L948 664M900 672Q925 660 955 668" stroke-width="5"/><path d="M948 690L1035 620 1062 560 1120 540 1225 455" stroke="#0c1a24" stroke-width="5" stroke-dasharray="2 13"/></g>
<rect x="1056" y="524" width="56" height="38" fill="#b9793f" stroke="#0c1a24" stroke-width="5"/>
<g fill="#0c1a24"><circle cx="1140" cy="478" r="11"/><path d="M1127 492h26l5 54h-14l-4-26-4 26h-14Z"/><circle cx="1184" cy="446" r="11"/><path d="M1171 460h26l3 46-12 6-5-22-5 26h-12Z"/></g>
<g filter="url(#r)"><path d="M0 935Q120 890 260 930T520 915Q640 880 730 925L712 1080H0Z" fill="#2f5b6e" stroke="#0c1a24" stroke-width="5"/><path d="M0 1000Q160 960 330 1000T716 985V1080H0Z" fill="#244a5b"/></g>
<g stroke="#cfdde2" stroke-width="5" fill="none" stroke-linecap="round"><path d="M640 905q35-38 78-20M60 915q50-24 95-6M330 928q50-22 90-10"/></g>
${ruler}<text class="b" x="110" y="150" font-size="84">The west landing</text><text class="s" x="112" y="212" font-size="38">Heights from the superintendent’s report, 1901</text></svg>`;
const b=await chromium.launch();const p=await b.newPage({viewport:{width:1920,height:1080}});
const O='/home/user/Denemeler/videolar/flannan/';for(const [n,s] of [['stil-1-harita',map],['stil-2-bati-iskelesi',sec]]){await p.setContent('<body style="margin:0">'+s);await p.screenshot({path:O+n+'.png'})}await b.close();
