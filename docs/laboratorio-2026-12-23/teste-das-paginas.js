const {run}=require('./abrir-no-chromium-antigo.js'); const {chromium}=require('playwright');
const pages=process.argv.slice(2);
(async()=>{
  const br=await chromium.launch(); 
  for(const u of pages){
    const url='http://127.0.0.1:8090'+u;
    const o=await run({exe:process.env.OLD,url,waitMs:7000,evalExpr:'JSON.stringify({t:document.title,len:document.body?document.body.innerText.length:0,canv:document.querySelectorAll("canvas").length})'});
    const pg=await br.newPage(); const errs=[]; pg.on('pageerror',e=>errs.push(String(e.message).split('\n')[0].slice(0,160))); pg.on('console',m=>{if(m.type()==='error')errs.push('console: '+m.text().slice(0,160))});
    try{await pg.goto(url,{waitUntil:'load',timeout:20000});}catch(e){errs.push('goto '+e.message.slice(0,80))} await pg.waitForTimeout(3500); const info=await pg.evaluate(()=>JSON.stringify({t:document.title,len:document.body?document.body.innerText.length:0,canv:document.querySelectorAll('canvas').length})); await pg.close();
    console.log('\n### '+u); console.log(' 79  :',o.result,'| erros:',o.errors.length); [...new Set(o.errors)].slice(0,6).forEach(e=>console.log('    - '+e));
    console.log(' novo:',info,'| erros:',errs.length); [...new Set(errs)].slice(0,3).forEach(e=>console.log('    - '+e));
  }
  await br.close(); process.exit(0);
})();
