const {chromium}=require('playwright'),http=require('http'),fs=require('fs');
const srv=http.createServer((q,r)=>{const p='.'+q.url.split('?')[0].replace(/\/$/,'/index.html');if(p.includes('..')||!fs.existsSync(p)){r.writeHead(404);return r.end()}r.writeHead(200,{'content-type':p.endsWith('.js')?'text/javascript':p.endsWith('.html')?'text/html':'font/ttf'});r.end(fs.readFileSync(p))}).listen(+process.env.PORT||8123);
(async()=>{const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});const g=await b.newPage({viewport:{width:1080,height:1920}});g.on('console',m=>m.type()=='error'&&console.log(m.text()));g.on('pageerror',e=>console.log(e.message));
await g.goto(`http://localhost:${+process.env.PORT||8123}/`);await g.waitForFunction('window.ready',null,{timeout:60000});
const a=process.argv.slice(2);let ls=a[0]=='all'?Array.from({length:480},(_,i)=>i).filter(i=>i%+a[2]==+a[1]):a.map(x=>Math.round(x*30));
const t0=Date.now();for(const i of ls){const d=await g.evaluate(t=>draw(t),i/30);fs.writeFileSync(`fr/${String(i).padStart(4,'0')}.jpg`,Buffer.from(d.split(',')[1],'base64'))}
console.log(ls.length,'frames',(Date.now()-t0)/1000,'s');await b.close();srv.close()})();
