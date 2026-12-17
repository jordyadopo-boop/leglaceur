const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1333,height:2000},deviceScaleFactor:+process.argv[3]||1});
await p.goto('file:///home/user/leglaceur/affiches/dejeuner-nouvel-an/index.html',{waitUntil:'networkidle'});
await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(500);
await p.locator('.poster').screenshot({path:process.argv[2]});await b.close();})();
