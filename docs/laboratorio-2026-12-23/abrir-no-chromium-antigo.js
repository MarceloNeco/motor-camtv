// Minimal CDP driver for the old Chromium: open a URL, collect console + exceptions, optionally eval an expression.
const { spawn } = require('child_process'); const WebSocket = require('ws'); const http = require('http');
function getJSON(u){return new Promise((ok,ko)=>http.get(u,r=>{let b='';r.on('data',d=>b+=d);r.on('end',()=>{try{ok(JSON.parse(b))}catch(e){ko(e)}})}).on('error',ko));}
async function run({exe, url, waitMs=8000, evalExpr=null, port=9333, extra=[]}){
  const p = spawn(exe, ['--headless','--no-sandbox','--disable-gpu-sandbox','--use-gl=swiftshader','--remote-debugging-port='+port,'--user-data-dir='+require('os').tmpdir()+'/perfil-chromium-'+port,'--autoplay-policy=no-user-gesture-required','--window-size=1920,1080',...extra,'about:blank'],{stdio:'ignore'});
  let tabs; for(let i=0;i<40;i++){ try{ tabs=await getJSON('http://127.0.0.1:'+port+'/json'); if(tabs.length) break; }catch(e){} await new Promise(r=>setTimeout(r,250)); }
  const ws = new WebSocket(tabs.find(t=>t.type==='page').webSocketDebuggerUrl); await new Promise(r=>ws.on('open',r));
  let id=0; const pend={}; const out={console:[],errors:[],result:null};
  const send=(method,params={})=>new Promise(ok=>{const i=++id;pend[i]=ok;ws.send(JSON.stringify({id:i,method,params}));});
  ws.on('message',m=>{const d=JSON.parse(m); if(d.id&&pend[d.id]){pend[d.id](d.result||d.error);delete pend[d.id];return;}
    if(d.method==='Runtime.consoleAPICalled') out.console.push(d.params.type+': '+d.params.args.map(a=>a.value!==undefined?a.value:(a.description||a.type)).join(' ').slice(0,300));
    if(d.method==='Runtime.exceptionThrown'){const e=d.params.exceptionDetails; out.errors.push(((e.exception&&e.exception.description)||e.text||'').split('\n')[0].slice(0,220)+' @ '+(e.url||'').split('/').slice(-2).join('/')+':'+e.lineNumber);}
    if(d.method==='Log.entryAdded'&&d.params.entry.level==='error') out.errors.push('log: '+d.params.entry.text.slice(0,200)+' @ '+(d.params.entry.url||'').split('/').slice(-2).join('/'));
  });
  await send('Runtime.enable'); await send('Log.enable'); await send('Page.enable'); await send('Page.navigate',{url});
  await new Promise(r=>setTimeout(r,waitMs));
  if(evalExpr){ const r=await send('Runtime.evaluate',{expression:evalExpr,awaitPromise:true,returnByValue:true}); out.result=r&&r.result?r.result.value:r; }
  ws.close(); p.kill('SIGKILL'); return out;
}
module.exports={run};
if(require.main===module){ run({exe:process.argv[2],url:process.argv[3],waitMs:+process.argv[4]||8000,evalExpr:process.argv[5]||null}).then(o=>{console.log(JSON.stringify(o,null,1));process.exit(0)}); }
