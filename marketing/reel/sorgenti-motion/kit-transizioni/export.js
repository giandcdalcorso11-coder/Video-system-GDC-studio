const {chromium}=require('playwright');const fs=require('fs');const {execSync}=require('child_process');
const CL=[
 ['K01_etichetta-camera-1-panoramica','label',3,{n:1,name:'Panoramica'}],
 ['K01_etichetta-camera-2-stampante','label',3,{n:2,name:'Stampante'}],
 ['K01_etichetta-camera-3-pc','label',3,{n:3,name:'PC'}],
 ['K01_etichetta-camera-4-tu','label',3,{n:4,name:'Tu'}],
 ['K02_anello-di-fuoco','focus',2,{}],
 ['K03_scatto-flash','shutter',.6,{}],
 ['K04_glitch','glitch',.5,{}],
 ['K05_time-lapse-x12-barra-stampa','speed',3.5,{x:12}],
 ['K06_chiusura-ciak-logo','logo',3.6,{}]
];
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:540,height:960},deviceScaleFactor:2});
await p.goto('file://'+process.cwd()+'/kit.html');await p.evaluate(()=>document.fonts.ready);
for(const [name,kind,dur,par] of CL){const dir='out/'+name;fs.mkdirSync(dir,{recursive:true});const n=Math.round(dur*30);par.dur=dur;
 for(let f=0;f<n;f++){await p.evaluate(([k,t,pp])=>render(k,t,pp),[kind,f/30,par]);await p.screenshot({path:`${dir}/${name}_${String(f+1).padStart(4,'0')}.png`,omitBackground:true});}
 execSync(`ffmpeg -loglevel error -y -framerate 30 -i ${dir}/${name}_%04d.png -c:v libvpx-vp9 -pix_fmt yuva420p -auto-alt-ref 0 -b:v 0 -crf 22 out/${name}.webm`);
 console.log('ok',name,n);}
await b.close()})();
