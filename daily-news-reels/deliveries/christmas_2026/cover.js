// node cover.js <video frame png> <fonts dir> <out jpg>: 9:16 cover from the chairperson's own video frame
const {chromium}=require('playwright'),fs=require('fs');const[,,F,A,O]=process.argv,d=f=>fs.readFileSync(f).toString('base64');
(async()=>{const b=await chromium.launch(),p=await b.newPage({viewport:{width:1080,height:1920}});
await p.setContent(`<style>@font-face{font-family:M;src:url(data:font/ttf;base64,${d(A+'/Mounta.ttf')})}@font-face{font-family:B;font-weight:400 800;src:url(data:font/ttf;base64,${d(A+'/Baloo2.ttf')})}
*{margin:0}body{width:1080px;height:1920px;position:relative;overflow:hidden;background:url(data:image/png;base64,${d(F)}) 0 0/1080px 1920px}
div,img{position:absolute;left:0;width:1080px;text-align:center}img{left:4px;top:6px;width:410px}
.m{font:180px/1 M;color:#fff;-webkit-text-stroke:26px #c4131f;paint-order:stroke fill;filter:drop-shadow(0 8px 16px #0009)}
.p{top:440px}.p span{display:inline-block;background:#b5121f;color:#fff;font:800 50px/1.5 B;padding:4px 44px;border-radius:50px;box-shadow:0 6px 20px #0008}</style>
<img src="data:image/png;base64,${d(A+'/logo.png')}"><div class=p><span>CockroachBiceps परिवार की तरफ़ से</span></div><div class=m style="top:1300px">Merry</div><div class=m style="top:1470px">Christmas</div>`);
await p.evaluate(()=>document.fonts.ready);await p.screenshot({path:O,type:'jpeg',quality:93});await b.close()})()
