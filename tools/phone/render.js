// node render.js story.json out.mp4 beat.wav : renders one phone style Story (30 fps, 1080x1920)
const{chromium}=require('playwright'),{spawn}=require('child_process'),fs=require('fs'),path=require('path');
(async()=>{const[,,j,out,wav,sheet]=process.argv,s=JSON.parse(fs.readFileSync(j)),b=await chromium.launch(),p=await b.newPage({viewport:{width:1080,height:1920}});let bad;p.on('pageerror',e=>{bad=e.message});
await p.goto('file://'+path.join(__dirname,'index.html'));await p.evaluate(()=>Promise.all([...document.images].map(i=>i.decode())));const D=await p.evaluate(s=>init(s),s);await p.waitForTimeout(300);
if(wav=='dur'){console.log(D);await b.close();return}
const only=process.env.PREVIEW;const n=Math.round(D*30);const N=s.scenes.length;
if(only){for(let i=0;i<=N;i++){const t=i<N?i*2.9+2.5:D-.3;await p.evaluate(t=>draw(t),t);await p.screenshot({path:`${out}_${i}.png`})}await b.close();return}
const f=spawn('ffmpeg',['-v','error','-y','-f','image2pipe','-c:v','mjpeg','-r','30','-i','-','-i',wav,'-c:v','libx264','-preset','medium','-crf','20','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-shortest','-movflags','+faststart',out],{stdio:['pipe','inherit','inherit']});
for(let i=0;i<n;i++){await p.evaluate(t=>draw(t),i/30);const im=await p.screenshot({type:'jpeg',quality:93});if(!f.stdin.write(im))await new Promise(r=>f.stdin.once('drain',r))}
f.stdin.end();const c=await new Promise(r=>f.on('close',r));await b.close();if(bad||c)throw Error(bad||'ffmpeg '+c);console.log(out,D+'s')})().catch(e=>{console.error(e.message);process.exit(1)});
