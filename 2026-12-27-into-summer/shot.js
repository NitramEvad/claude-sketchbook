const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:900,height:900},deviceScaleFactor:1});
await p.goto('file://'+process.cwd()+'/index.html');await p.waitForTimeout(800);
const e=await p.$('svg');await e.screenshot({path:'preview.png'});await p.screenshot({path:process.argv[2],fullPage:true});await b.close();})();
