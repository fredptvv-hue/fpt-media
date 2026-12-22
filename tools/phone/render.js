// node render.js story.json out.mp4 beat.wav : renders one phone style Story (30 fps, 1080x1920)
const{chromium}=require('playwright'),{spawn}=require('child_process'),fs=require('fs'),path=require('path');
(async()=>{const[,,j,out,wav,sheet]=process.argv,s=JSON.parse(fs.readFileSync(j)),b=await chromium.launch(),p=await b.newPage({viewport:{width:1080,height:1920}});let bad;p.on('pageerror',e=>{bad=e.message});
await p.goto('file://'+path.join(__dirname,'index.html'));await p.evaluate(()=>Promise.all([...document.images].filter(i=>i.getAttribute("src")).map(i=>i.decode())));const D=await p.evaluate(s=>init(s),s);await p.waitForTimeout(300);
if(wav=='dur'){console.log(D);await b.close();return}
const only=process.env.PREVIEW;const n=Math.round(D*30);const N=s.scenes.length;
let im=()=>null;if(s.clip){const c=s.clip,dir=fs.mkdtempSync(require('os').tmpdir()+'/fpt'),src=path.join(process.env.FPT_CLIPS||'clips',c.src),sp=c.speed||1,K=c.cuts.length;if(!fs.existsSync(src))throw Error('Missing clip '+src);
c.cuts.forEach(([st,x,y,w],k)=>{const last=k==K-1,dur=last?D-k*2.9+.2:2.95,h=Math.round(w*16/9/2)*2;const vf=`scale=1080:1920,${(c.mask?(Array.isArray(c.mask[0])?c.mask:[c.mask]):[]).map(m=>`delogo=x=${m[0]}:y=${m[1]}:w=${m[2]}:h=${m[3]},`).join('')}crop=${w}:${h}:${x}:${y},scale=1080:1920:flags=lanczos,setpts=PTS/${sp},fps=30,format=gray,eq=contrast=1.12:brightness=${c.bright||0},tpad=stop_mode=clone:stop_duration=12`;
const r=require('child_process').spawnSync('ffmpeg',['-v','error','-ss',st,'-i',src,'-t',dur,'-vf',vf,'-q:v','3',`${dir}/${k}_%04d.jpg`]);if(r.status)throw Error(String(r.stderr))});
im=t=>{const k=Math.min(K-1,Math.floor(t/2.9+1e-6)),f=Math.floor((t-k*2.9)*30+1e-6)+1;return `file://${dir}/${k}_${String(f).padStart(4,'0')}.jpg`}}
if(only){for(let i=0;i<=N;i++){const t=i<N?i*2.9+2.5:D-.3;await p.evaluate(([t,i])=>draw(t,i),[t,im(t)]);await p.screenshot({path:`${out}_${i}.png`})}await b.close();return}
const f=spawn('ffmpeg',['-v','error','-y','-f','image2pipe','-c:v','mjpeg','-r','30','-i','-','-i',wav,'-c:v','libx264','-preset','medium','-crf','20','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-shortest','-movflags','+faststart',out],{stdio:['pipe','inherit','inherit']});
for(let i=0;i<n;i++){await p.evaluate(([t,i])=>draw(t,i),[i/30,im(i/30)]);const shot=await p.screenshot({type:'jpeg',quality:93});if(!f.stdin.write(shot))await new Promise(r=>f.stdin.once('drain',r))}
f.stdin.end();const c=await new Promise(r=>f.on('close',r));await b.close();if(bad||c)throw Error(bad||'ffmpeg '+c);console.log(out,D+'s')})().catch(e=>{console.error(e.message);process.exit(1)});
