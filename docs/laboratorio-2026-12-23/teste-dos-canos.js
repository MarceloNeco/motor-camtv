const {run}=require('./abrir-no-chromium-antigo.js'); const {chromium}=require('playwright'); const fs=require('fs');
(async()=>{ const room='r'+Date.now(); const out=process.env.OUT;
  const tvP=run({exe:process.env.OLD,url:'http://127.0.0.1:8090/p/tv.html?room='+room,waitMs:34000,port:9444,evalExpr:'JSON.stringify(R)'});
  await new Promise(r=>setTimeout(r,3000));
  const br=await chromium.launch(); const pg=await br.newPage(); await pg.goto('http://127.0.0.1:8090/p/phone.html?room='+room);
  await pg.waitForFunction('window.DONE===true',null,{timeout:30000}).catch(e=>console.log('phone timeout'));
  const ph=await pg.evaluate('JSON.stringify(R)'); await br.close(); const tv=await tvP;
  console.log('PHONE',ph); console.log('TV',tv.result); console.log('TV errors',JSON.stringify(tv.errors.slice(0,5)));
  process.exit(0); })();
