const { chromium } = require('playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1800,height:1400},deviceScaleFactor:1});
await p.goto('file://'+require('path').join(__dirname,'fb.html'));await p.waitForLoadState('networkidle');await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(800);
const out=require('path').join(__dirname,'..','facebook')+'/';
const map={cover:'01-cover-1640x624.png',pf:'02-profilis-nuotrauka-720.png',pf2:'02b-profilis-zenklas-720.png',p1:'post-1-pristatymas.png',p2:'post-2-kelione.png',p3:'post-3-pirtis.png',p4:'post-4-kaip-vedu.png',p5:'post-5-kryptis.png',p6:'post-6-pirtis-sirdis.png',p7:'post-7-keturi-ritualai.png',p8:'post-8-garsas-ir-tyla.png',p9:'post-9-kunas.png'};
for (const [id,f] of Object.entries(map)){await (await p.$('#'+id)).screenshot({path:out+f});}
console.log(await p.evaluate(()=>document.fonts.check('200 40px "Josefin Sans"')));
await b.close();})();
