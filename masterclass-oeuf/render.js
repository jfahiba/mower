const {chromium}=require('playwright'); const {spawn}=require('child_process');
const [,, out, fpsArg, onlyArg]=process.argv; const fps=+fpsArg||30;
(async()=>{
 const b=await chromium.launch(); const p=await b.newPage({viewport:{width:1080,height:1920},deviceScaleFactor:1});
 p.on('pageerror',e=>console.error('ERR',e.message));
 await p.goto('file:///home/user/mower/masterclass-oeuf/index.html?t=0'); await p.waitForTimeout(1500);
 await p.evaluate(()=>document.fonts.ready);
 const total=await p.evaluate(()=>window.__total()); const N=Math.round(total*fps);
 const times= onlyArg? onlyArg.split(',').map(Number) : null;
 if(times){ for(const t of times){ await p.evaluate(t=>window.__render(t),t); await p.waitForTimeout(50);
   await p.screenshot({path:`${out}_${t}.jpg`,type:'jpeg',quality:80}); } await b.close(); return; }
 const ff=spawn('ffmpeg',['-v','error','-y','-f','image2pipe','-framerate',String(fps),'-c:v','mjpeg','-i','-','-c:v','libx264','-preset','medium','-crf','19','-pix_fmt','yuv420p',out],{stdio:['pipe','inherit','inherit']});
 for(let f=0;f<N;f++){ await p.evaluate(t=>window.__render(t),f/fps);
   const buf=await p.screenshot({type:'jpeg',quality:90});
   if(!ff.stdin.write(buf)) await new Promise(r=>ff.stdin.once('drain',r));
   if(f%150===0) console.log('frame',f,'/',N); }
 ff.stdin.end(); await new Promise(r=>ff.on('close',r)); console.log('done',total); await b.close();
})();
