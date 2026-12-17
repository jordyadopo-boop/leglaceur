const {chromium}=require('playwright');
(async()=>{const [,,html,out,sc]=process.argv;const b=await chromium.launch();const p=await b.newPage({viewport:{width:1333,height:2400},deviceScaleFactor:+sc||1});
await p.goto('file:///home/user/leglaceur/affiches/bapteme-nathanael/'+html,{waitUntil:'networkidle'});
await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(500);
await p.locator('.poster').screenshot({path:out});await b.close();})();
