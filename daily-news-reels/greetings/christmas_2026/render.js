// node render.js <assets dir> card | still t.. | video <n> <f0> <f1>   (assets: Mounta.ttf Baloo2.ttf logo.png)
const {chromium}=require('playwright'),fs=require('fs'),{spawn}=require('child_process');const[,,A,mode,...a]=process.argv;
(async()=>{const b=await chromium.launch();const p=await b.newPage();p.on('pageerror',e=>{console.error(e.message);process.exit(1)});const d=f=>fs.readFileSync(A+'/'+f).toString('base64');
await p.setContent('<canvas id=k width=1080 height=1920></canvas>');await p.addScriptTag({content:fs.readFileSync(__dirname+'/scene.js','utf8')});
await p.evaluate(async([m,o,l])=>{for(const[n,s,w]of[['MoC',m,'700'],['Baloo',o,'400 800']]){const f=new FontFace(n,`url(data:font/ttf;base64,${s})`,{weight:w});await f.load();document.fonts.add(f)}window.L=new Image();L.src='data:image/png;base64,'+l;await L.decode()},[d('Mounta.ttf'),d('Baloo2.ttf'),d('logo.png')]);
const fr=(t,card,type,k=1)=>p.evaluate(([t,card,type,k])=>{const e=document.getElementById('k'),H=card?1350:1920;e.width=1080*k;e.height=H*k;const x=e.getContext('2d');x.setTransform(k,0,0,k,0,0);draw(x,t,{H,card,logo:L});return e.toDataURL(type,.95).split(',')[1]},[t,card,type,k]).then(s=>Buffer.from(s,'base64'));
if(mode==='card')fs.writeFileSync(A+'/card.png',await fr(3.4,true,'image/png',2));
else if(mode==='still')for(const t of a)fs.writeFileSync(`${A}/s_${(+t).toFixed(1).padStart(4,'0')}.jpg`,await fr(+t,false,'image/jpeg'));
else{const[n,f0,f1]=a.map(Number);const e=spawn('ffmpeg',['-v','error','-y','-f','image2pipe','-c:v','mjpeg','-r','30','-i','-','-c:v','libx264','-threads','1','-preset','fast','-crf','17','-pix_fmt','yuv420p','-color_range','tv','-vf','scale=out_range=tv',`${A}/v${n}.mp4`],{stdio:['pipe','inherit','inherit']});
 for(let i=f0;i<f1;i++)if(!e.stdin.write(await fr(i/30,false,'image/jpeg')))await new Promise(r=>e.stdin.once('drain',r));e.stdin.end();await new Promise(r=>e.on('close',r))}
await b.close()})()
