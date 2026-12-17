const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:720,height:1280}});
for(const s of [2,3,5,6]){await p.goto('file://'+process.cwd()+'/card.html#'+s);await p.reload();await p.waitForTimeout(400);await p.screenshot({path:`s${s}.png`});}
await b.close();})();
