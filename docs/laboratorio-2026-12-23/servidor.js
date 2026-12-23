// Static server (multiple roots) + tiny WebSocket relay by room + report sink.
const http=require('http'),fs=require('fs'),path=require('path'),WebSocket=require('ws');
const roots=JSON.parse(process.env.ROOTS||'{}'); const port=+process.env.PORT||8090; const reports=[];
const types={'.html':'text/html; charset=utf-8','.js':'application/javascript','.mjs':'application/javascript','.css':'text/css','.json':'application/json','.wasm':'application/wasm','.svg':'image/svg+xml','.png':'image/png','.webm':'video/webm','.mp4':'video/mp4','.task':'application/octet-stream','.glb':'model/gltf-binary'};
const s=http.createServer((q,r)=>{
  if(q.url==='/report'&&q.method==='POST'){let b='';q.on('data',d=>b+=d);q.on('end',()=>{reports.push(b);fs.appendFileSync(process.env.OUT||'reports.jsonl',b+'\n');r.end('ok')});return;}
  let u=decodeURIComponent(q.url.split('?')[0]); const seg=u.split('/')[1]; const root=roots[seg]; if(!root){r.statusCode=404;return r.end('no root');}
  let f=path.join(root,u.split('/').slice(2).join('/')); if(fs.existsSync(f)&&fs.statSync(f).isDirectory()) f=path.join(f,'index.html');
  fs.readFile(f,(e,d)=>{if(e){r.statusCode=404;return r.end('404');} r.setHeader('content-type',types[path.extname(f)]||'application/octet-stream'); r.setHeader('accept-ranges','none'); r.end(d);});
});
const wss=new WebSocket.Server({server:s}); const rooms={};
wss.on('connection',(c,q)=>{const room=(q.url.split('room=')[1]||'x'); (rooms[room]=rooms[room]||[]).push(c); c.on('message',(m,isBin)=>{rooms[room].forEach(o=>{if(o!==c&&o.readyState===1)o.send(m,{binary:isBin});});}); c.on('close',()=>{rooms[room]=rooms[room].filter(o=>o!==c);});});
s.listen(port,()=>console.log('up '+port));
