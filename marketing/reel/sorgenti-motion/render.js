const {chromium}=require('playwright');const {spawn}=require('child_process');
(async()=>{const reel=process.argv[2];const b=await chromium.launch();const p=await b.newPage({viewport:{width:540,height:960},deviceScaleFactor:2});
await p.goto('file://'+process.cwd()+'/motion2.html?reel='+reel);await p.evaluate(()=>document.fonts.ready);
const dur=await p.evaluate(()=>DUR);const out=process.argv[3];
const ff=spawn('ffmpeg',['-loglevel','error','-y','-f','image2pipe','-framerate','30','-c:v','mjpeg','-i','-','-f','lavfi','-i','anullsrc=r=44100:cl=stereo','-t',String(dur),'-c:v','libx264','-pix_fmt','yuv420p','-crf','18','-preset','medium','-c:a','aac','-b:a','128k','-shortest','-movflags','+faststart',out],{stdio:['pipe','inherit','inherit']});
for(let f=0;f<dur*30;f++){await p.evaluate(t=>render(t),f/30);const buf=await p.screenshot({type:'jpeg',quality:93});if(!ff.stdin.write(buf))await new Promise(r=>ff.stdin.once('drain',r));}
ff.stdin.end();await new Promise(r=>ff.on('close',r));await b.close()})();
