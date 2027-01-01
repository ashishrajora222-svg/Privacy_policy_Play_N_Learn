// Christmas greeting: draw(ctx,t,{H,card}) paints one frame; W is always 1080
const W=1080,TAU=Math.PI*2,cl=(x,a=0,b=1)=>Math.min(b,Math.max(a,x)),sm=x=>{x=cl(x);return x*x*(3-2*x)},R=n=>{const s=Math.sin(n*127.1+311.7)*43758.5453;return s-Math.floor(s)},seg=(t,a,d)=>sm((t-a)/d);
const lerp=(a,b,u)=>a+(b-a)*u;
let c;
const lin=(y0,y1,...s)=>{const g=c.createLinearGradient(0,y0,0,y1);s.forEach((k,i)=>g.addColorStop(i/(s.length-1),k));return g};
const glow=(x,y,r,col,a)=>{if(a<=0)return;c.save();c.globalCompositeOperation='lighter';c.globalAlpha=a;const g=c.createRadialGradient(x,y,0,x,y,r);g.addColorStop(0,col);g.addColorStop(.35,col+'66');g.addColorStop(1,col+'00');c.fillStyle=g;c.fillRect(x-r,y-r,2*r,2*r);c.restore()};
const hill=(y,amp,f,ph,col,H)=>{c.beginPath();c.moveTo(0,H);for(let x=0;x<=W;x+=12)c.lineTo(x,y+Math.sin(x*f+ph)*amp+Math.sin(x*f*2.3+ph*2)*amp*.35);c.lineTo(W,H);c.closePath();c.fillStyle=col;c.fill()};
const pine=(x,y,h,col,snow)=>{for(let k=0;k<4;k++){const w=h*(.17+.085*k),yy=y-h+h*.2*k,hh=h*.36;c.beginPath();c.moveTo(x,yy);c.lineTo(x+w,yy+hh);c.quadraticCurveTo(x,yy+hh*.86,x-w,yy+hh);c.closePath();c.fillStyle=col;c.fill();c.beginPath();c.moveTo(x,yy);c.lineTo(x+w*.45,yy+hh*.45);c.quadraticCurveTo(x+w*.1,yy+hh*.34,x-w*.12,yy+hh*.5);c.quadraticCurveTo(x-w*.25,yy+hh*.35,x-w*.45,yy+hh*.45);c.closePath();c.fillStyle=snow;c.fill()}};
const WARM='#ffc561';
function house(x,y,w,h,wall,lit,o={}){           // y = ground line
  const rh=h*.62; glow(x+w/2,y-h*.4,w*1.15,'#ff9d3c',.34*lit);
  c.fillStyle='#5a3a35';c.fillRect(x+w*.72,y-h-rh*.75,w*.1,rh*.6);c.fillStyle='#eef4ff';c.fillRect(x+w*.705,y-h-rh*.79,w*.13,8);
  c.fillStyle=wall;c.fillRect(x,y-h,w,h);c.fillStyle='rgba(10,18,45,.35)';c.fillRect(x+w*.62,y-h,w*.38,h);
  c.beginPath();c.moveTo(x-w*.12,y-h+6);c.lineTo(x+w/2,y-h-rh);c.lineTo(x+w*1.12,y-h+6);c.closePath();c.fillStyle=lin(y-h-rh,y-h,'#ffffff','#c3d4f1');c.fill();
  c.beginPath();c.moveTo(x-w*.12,y-h+4);for(let i=0;i<=8;i++){const a=x-w*.12+w*1.24*i/8;c.quadraticCurveTo(a-w*.07,y-h+16+8*R(i+x),a,y-h+4)}c.fillStyle='#e6eefc';c.fill();
  const win=(a,b,ww,hh)=>{const on=lit;c.fillStyle='#1d2748';c.fillRect(a,b,ww,hh);c.globalAlpha=on;c.fillStyle=lin(b,b+hh,'#fff0b8','#ffb347');c.fillRect(a,b,ww,hh);c.globalAlpha=1;c.strokeStyle='#40261f';c.lineWidth=4;c.strokeRect(a,b,ww,hh);c.beginPath();c.moveTo(a+ww/2,b);c.lineTo(a+ww/2,b+hh);c.moveTo(a,b+hh/2);c.lineTo(a+ww,b+hh/2);c.lineWidth=3;c.stroke();c.fillStyle='#eef4ff';c.fillRect(a-4,b+hh,ww+8,6);glow(a+ww/2,b+hh/2,ww*1.5,WARM,.4*on)};
  win(x+w*.1,y-h*.76,w*.22,h*.34);win(x+w*.68,y-h*.76,w*.22,h*.34);
  const dx=x+w*.4,dw=w*.2,dh=h*.6,op=o.door||0;c.fillStyle='#6e2320';c.fillRect(dx,y-dh,dw,dh);if(op>0){c.globalAlpha=op;c.fillStyle='#ffe6a0';c.fillRect(dx,y-dh,dw,dh);c.globalAlpha=1;glow(dx+dw/2,y-dh/2,w*.7,WARM,.7*op)}
  c.beginPath();c.arc(dx+dw/2,y-dh*1.12,w*.055,0,TAU);c.strokeStyle='#2f7d46';c.lineWidth=7;c.stroke();c.fillStyle='#e2242f';c.beginPath();c.arc(dx+dw/2,y-dh*1.12+w*.055,4.5,0,TAU);c.fill();
}
function church(x,y,s,lit){glow(x,y-90*s,190*s,'#ff9d3c',.28*lit);c.fillStyle='#8d9cc4';c.fillRect(x-60*s,y-95*s,120*s,95*s);c.beginPath();c.moveTo(x-74*s,y-93*s);c.lineTo(x,y-160*s);c.lineTo(x+74*s,y-93*s);c.fillStyle='#f3f7ff';c.fill();c.fillStyle='#a5b2d6';c.fillRect(x-22*s,y-205*s,44*s,205*s);c.beginPath();c.moveTo(x-30*s,y-203*s);c.lineTo(x,y-285*s);c.lineTo(x+30*s,y-203*s);c.fillStyle='#f3f7ff';c.fill();c.strokeStyle='#ffe2a0';c.lineWidth=5*s;c.beginPath();c.moveTo(x,y-325*s);c.lineTo(x,y-283*s);c.moveTo(x-12*s,y-311*s);c.lineTo(x+12*s,y-311*s);c.stroke();
  const ar=(a,b,w,h)=>{const p=()=>{c.beginPath();c.moveTo(a-w,b);c.lineTo(a-w,b-h);c.arc(a,b-h,w,Math.PI,0);c.lineTo(a+w,b);c.closePath()};p();c.fillStyle='#26315a';c.fill();c.globalAlpha=lit;p();c.fillStyle='#ffd070';c.fill();c.globalAlpha=1};ar(x,y-150*s,8*s,22*s);ar(x-41*s,y-28*s,8*s,28*s);ar(x+41*s,y-28*s,8*s,28*s);ar(x,y,13*s,40*s)}
const BC=['#ff3b3b','#ffd23f','#3fd0ff','#5cf07a','#ff8a1f'];
function star(x,y,r,a,t){glow(x,y,r*5,'#ffd766',.75*a);c.save();c.translate(x,y);c.beginPath();for(let i=0;i<10;i++){const q=-Math.PI/2+i*Math.PI/5,k=i%2?r*.45:r;c.lineTo(Math.cos(q)*k,Math.sin(q)*k)}c.closePath();c.fillStyle=a>.05?`rgb(${lerp(120,255,a)},${lerp(110,221,a)},${lerp(90,95,a)})`:'#7a7060';c.fill();c.restore()}
function tree(x,y,h,lit,t){
  c.fillStyle='#4a2a1b';c.fillRect(x-h*.035,y-h*.1,h*.07,h*.12);c.fillStyle='#dfe9fb';c.beginPath();c.ellipse(x,y+4,h*.2,h*.028,0,0,TAU);c.fill();
  const L=6;for(let k=L-1;k>=0;k--){const u=k/(L-1),top=y-h+h*.125*k,w=h*(.1+.3*u),bh=h*.27,n=5+k*2;
    c.beginPath();c.moveTo(x,top);c.quadraticCurveTo(x+w*.35,top+bh*.65,x+w,top+bh);for(let i=1;i<=n;i++){const a=x+w-2*w*i/n;c.quadraticCurveTo(a+w/n,top+bh+h*.035,a,top+bh+(i%2?-h*.004:h*.004))}c.quadraticCurveTo(x-w*.35,top+bh*.65,x,top);c.closePath();
    c.fillStyle=lin(top,top+bh,'#2f8a55','#0e4a34');c.fill();c.save();c.clip();c.fillStyle='rgba(4,20,34,.32)';c.fillRect(x+w*.15,top,w,bh*1.3);c.strokeStyle='rgba(240,247,255,.85)';c.lineWidth=h*.014;c.lineCap='round';c.beginPath();c.moveTo(x-w*.12,top+bh*.28);c.quadraticCurveTo(x-w*.3,top+bh*.66,x-w*.86,top+bh*.93);c.stroke();c.restore();}
  for(let k=1;k<L;k++){const u=k/(L-1),w=h*(.1+.3*u)*.8,yy=y-h+h*.125*k+h*.185;const n=3+k*2;for(let i=0;i<n;i++){const v=n>1?i/(n-1):.5,bx=x-w+2*w*v,by=yy+Math.sin(v*Math.PI)*h*.035,on=cl(lit*1.6-(k/L)*.6),tw=on*(.55+.45*Math.sin(t*3.2+i*2.1+k*1.7)),col=BC[(i+k*2)%5];c.fillStyle='#16382c';c.beginPath();c.arc(bx,by,h*.0125,0,TAU);c.fill();c.globalAlpha=.25+.75*on;c.fillStyle=col;c.beginPath();c.arc(bx,by,h*.0115,0,TAU);c.fill();c.globalAlpha=1;glow(bx,by,h*.055,col,.75*tw)}}
  star(x,y-h-h*.015,h*.045,lit,t)}
function worker(x,y,s,t,walk){                     // miner with helmet lamp, seen from the side, walking left
  c.save();c.translate(x,y);c.scale(s,s);const a=walk?Math.sin(t*7.5)*.5:0;c.translate(0,walk?-Math.abs(Math.sin(t*7.5))*3:0);
  c.lineCap='round';for(const q of[-1,1]){c.strokeStyle=q<0?'#1c2440':'#27315a';c.lineWidth=15;c.beginPath();c.moveTo(0,-52);c.lineTo(Math.sin(a*q)*42,-3);c.stroke()}
  c.fillStyle='#e8622a';c.beginPath();c.roundRect(-20,-118,40,72,14);c.fill();c.fillStyle='#ffe58a';c.fillRect(-20,-88,40,7);
  c.strokeStyle='#c94f1f';c.lineWidth=12;c.beginPath();c.moveTo(2,-104);c.lineTo(-Math.sin(a)*26-4,-66);c.stroke();
  c.strokeStyle='#7d5a3a';c.lineWidth=4;c.beginPath();c.moveTo(-Math.sin(a)*26-4,-64);c.lineTo(-Math.sin(a)*26-4,-52);c.stroke();c.fillStyle='#d8303a';c.fillRect(-Math.sin(a)*26-16,-52,24,20);c.fillStyle='#ffd76a';c.fillRect(-Math.sin(a)*26-6,-52,4,20);
  c.fillStyle='#8a5a3c';c.beginPath();c.arc(-2,-134,15,0,TAU);c.fill();c.fillStyle='#ffcf2e';c.beginPath();c.arc(-1,-138,18,Math.PI,0);c.fill();c.fillRect(-26,-140,45,6);c.fillStyle='#fffbe0';c.beginPath();c.arc(-18,-147,5,0,TAU);c.fill();c.restore();
  const lx=x-18*s,ly=y-147*s;glow(lx,ly,70*s,'#fff2b0',.8);c.save();c.globalCompositeOperation='lighter';const g=c.createLinearGradient(lx,0,lx-230*s,0);g.addColorStop(0,'rgba(255,240,170,.38)');g.addColorStop(1,'rgba(255,240,170,0)');c.fillStyle=g;c.beginPath();c.moveTo(lx,ly);c.lineTo(lx-230*s,ly+20*s);c.lineTo(lx-230*s,ly+150*s);c.closePath();c.fill();c.restore()}
function sleigh(x,y,s){c.save();c.translate(x,y);c.rotate(-.1);c.scale(s,s);c.fillStyle=c.strokeStyle='#0a1330';
  for(let i=0;i<3;i++){c.save();c.translate(100+i*78,-i*3);c.beginPath();c.ellipse(0,0,24,10,0,0,TAU);c.fill();c.lineWidth=4;c.beginPath();c.moveTo(18,-4);c.lineTo(32,-24);c.moveTo(-14,6);c.lineTo(-30,22);c.moveTo(-8,8);c.lineTo(-14,26);c.moveTo(14,6);c.lineTo(32,18);c.moveTo(18,6);c.lineTo(26,26);c.stroke();c.beginPath();c.ellipse(36,-26,10,6,.3,0,TAU);c.fill();c.lineWidth=2.5;c.beginPath();c.moveTo(32,-30);c.lineTo(24,-48);c.moveTo(28,-40);c.lineTo(36,-50);c.moveTo(33,-30);c.lineTo(40,-46);c.stroke();c.restore()}
  c.lineWidth=2;c.beginPath();c.moveTo(20,-12);c.lineTo(290,-14);c.stroke();c.beginPath();c.moveTo(-42,-30);c.quadraticCurveTo(-46,14,-10,14);c.lineTo(28,14);c.quadraticCurveTo(44,8,36,-16);c.quadraticCurveTo(20,-4,0,-6);c.quadraticCurveTo(-22,-8,-28,-34);c.closePath();c.fill();c.lineWidth=4;c.beginPath();c.moveTo(-40,26);c.lineTo(34,26);c.quadraticCurveTo(50,24,48,10);c.stroke();c.beginPath();c.arc(-24,-34,20,0,TAU);c.fill();c.beginPath();c.arc(6,-22,16,0,TAU);c.fill();c.beginPath();c.arc(8,-44,10,0,TAU);c.fill();c.beginPath();c.moveTo(-2,-48);c.lineTo(-12,-66);c.lineTo(17,-50);c.fill();c.restore()}
function garland(y,a,t){if(a<=0)return;c.save();c.translate(0,-170*(1-a));const pts=[];for(let i=0;i<=150;i++){const x=W*i/150,u=(x%360)/360;pts.push([x,y+Math.sin(u*Math.PI)*82])}
  pts.forEach(([x,yy],i)=>{for(let k=0;k<7;k++){const q=R(i*7+k)*TAU,l=24+R(i+k*31)*20;c.strokeStyle=['#0f5a3a','#1d7a4c','#2f9a5e'][k%3];c.lineWidth=4.5;c.beginPath();c.moveTo(x,yy);c.lineTo(x+Math.cos(q)*l,yy+Math.sin(q)*l*.85);c.stroke()}});
  pts.forEach(([x,yy],i)=>{if(i%7!==3)return;const col=BC[(i/7|0)%5];c.fillStyle=col;c.beginPath();c.ellipse(x,yy+22,9,13,0,0,TAU);c.fill();glow(x,yy+22,60,col,.45+.4*Math.sin(t*3+i))});
  for(const x of[0,360,720,1080])bow(x,y+4,1.05);c.restore()}
function bow(x,y,s){c.save();c.translate(x,y);c.scale(s,s);for(const q of[-1,1]){c.fillStyle='#b5121f';c.beginPath();c.moveTo(0,4);c.lineTo(q*34,66);c.lineTo(q*18,58);c.lineTo(q*8,70);c.closePath();c.fill();c.beginPath();c.moveTo(0,0);c.bezierCurveTo(q*26,-46,q*78,-34,q*62,2);c.bezierCurveTo(q*74,34,q*24,30,0,0);c.fillStyle='#e01f2d';c.fill();c.beginPath();c.moveTo(q*10,0);c.bezierCurveTo(q*26,-20,q*50,-18,q*46,0);c.bezierCurveTo(q*46,14,q*26,14,q*10,0);c.fillStyle='#8f0c18';c.fill()}c.fillStyle='#ff4654';c.beginPath();c.roundRect(-13,-15,26,30,8);c.fill();c.restore()}
function bauble(x,y,r,ang,logo,t){c.save();c.translate(x,-60);c.rotate(ang);const L=y+60;c.strokeStyle='#f2cf6b';c.lineWidth=5;c.beginPath();c.moveTo(0,0);c.lineTo(0,L-r-26);c.stroke();
  c.translate(0,L);glow(0,0,r*1.75,'#ffcf6b',.5);c.fillStyle=lin(-r-44,-r+10,'#ffe9a6','#b98117');c.beginPath();c.roundRect(-30,-r-36,60,46,8);c.fill();c.strokeStyle='#e8bf55';c.lineWidth=6;c.beginPath();c.arc(0,-r-40,14,0,TAU);c.stroke();
  const g=c.createLinearGradient(-r,-r,r,r);g.addColorStop(0,'#fff0b5');g.addColorStop(.5,'#d99a24');g.addColorStop(1,'#8a5a0c');c.fillStyle=g;c.beginPath();c.arc(0,0,r+15,0,TAU);c.fill();
  c.save();c.beginPath();c.arc(0,0,r,0,TAU);c.clip();c.drawImage(logo,-r,-r,2*r,2*r);const s=c.createRadialGradient(-r*.25,-r*.3,r*.5,0,0,r*1.05);s.addColorStop(0,'rgba(40,20,0,0)');s.addColorStop(1,'rgba(60,30,0,.28)');c.fillStyle=s;c.fillRect(-r,-r,2*r,2*r);c.restore();
  c.strokeStyle='rgba(255,255,255,.75)';c.lineWidth=11;c.lineCap='round';c.beginPath();c.arc(0,0,r*.93,Math.PI*1.06,Math.PI*1.27);c.stroke();bow(0,-r-14,.95);c.restore()}
function snow(t,H,front){const N=front?46:190;for(let i=0;i<N;i++){const z=front?1.7+R(i)*1.5:.35+R(i)*1.1,v=(front?150:62)*z,y=(R(i+500)*(H+80)+t*v)%(H+80)-40,x=(R(i+900)*W+Math.sin(t*(.5+R(i+7))+i)*26*z+W)%W;c.globalAlpha=front?.42:.35+.5*R(i+3);c.fillStyle='#fff';c.beginPath();c.arc(x,y,front?3.6*z:3*z,0,TAU);c.fill()}c.globalAlpha=1}
function txt(s,x,y,font,col,a,o={}){if(a<=0)return;c.save();c.globalAlpha=a;c.font=font;c.textAlign='center';c.textBaseline='alphabetic';c.shadowColor=o.sh||'rgba(4,10,35,.85)';c.shadowBlur=o.b??26;c.shadowOffsetY=4;if(o.st){c.lineJoin='round';c.lineWidth=o.w||14;c.strokeStyle=o.st;c.strokeText(s,x,y);c.shadowBlur=0;c.shadowOffsetY=0}c.fillStyle=col;c.fillText(s,x,y);c.restore()}
const LINES=[[.9,5.6,['साल भर हमने','सवाल पूछे।']],[6.1,11.2,['इस Christmas,','बस एक दुआ है…']],[11.8,16.3,['हर घर में','रोशनी रहे,']],[16.9,21.9,['हर मेहनतकश सही-सलामत','अपने घर लौटे,']],[22.4,26.1,['और हर दिल में','इंसानियत रहे।']]];
const END=26.4;
function draw(ctx,t,{H,card,logo}){c=ctx;c.globalAlpha=1;c.clearRect(0,0,W,H);const F=card?H-1920+140:0,G=1510+F;          // ground line of the village
  const all=card?1:0,pan=card?1:seg(t,END-.7,2.2);
  c.fillStyle=lin(0,G,'#081634','#14306a','#44548f','#c98a86');c.fillRect(0,0,W,H);
  for(let i=0;i<150;i++){c.globalAlpha=(.35+.65*R(i+77))*(.6+.4*Math.sin(t*2+i));c.fillStyle='#fff';c.beginPath();c.arc(R(i)*W,R(i+200)*(G-330),1+R(i+40)*2.1,0,TAU);c.fill()}c.globalAlpha=1;
  const mx=card?905:835,my=card?300:330,ma=card?1:1-pan;c.save();c.globalAlpha=ma;glow(mx,my,330,'#fff0c8',.5*ma);const mg=c.createRadialGradient(mx-25,my-25,10,mx,my,96);mg.addColorStop(0,'#fffdf2');mg.addColorStop(1,'#f3dfae');c.fillStyle=mg;c.beginPath();c.arc(mx,my,card?72:92,0,TAU);c.fill();c.restore();
  if(!card&&t>5.4&&t<12.4){const u=(t-5.4)/7;sleigh(-330+1750*u,470-190*u+Math.sin(t*2)*8,.95)}
  hill(G-190,46,.006,1.2,'#6f86c4',H);hill(G-128,30,.008,3.4,'#7f96cf',H);for(let i=0;i<17;i++)pine(i*70-10+R(i)*30,G-72+R(i+5)*26,110+R(i+9)*80,'#24486b','#dce8fb');
  hill(G-66,18,.007,.6,'#90a6da',H);
  const w=i=>card?1:Math.max(.0,seg(t,[11.7,12.5,13.3,14.1][i],.5));
  church(610,G-36,card?.6:1.02,w(3));house(735,G-6,150,98,'#a86a55',w(1));house(925,G+22,168,112,'#5e7aa6',w(2));
  hill(G+6,10,.006,2.2,'#a6b9e6',H);
  const walk=cl((t-16.6)/4.6),door=card?1:seg(t,20.6,.7);house(398,G+92,212,142,'#c98c4e',card?1:Math.max(w(0),0),{door:door});
  c.beginPath();c.moveTo(482,G+92);c.lineTo(526,G+92);c.bezierCurveTo(560,G+150,900,G+140,1090,G+196);c.lineTo(1090,G+262);c.bezierCurveTo(860,G+196,470,G+190,482,G+92);c.fillStyle='#7f97cd';c.fill();
  if(card)worker(720,G+178,1,.21,1);else if(t>16.4&&t<21.7){const u=walk,px=lerp(1150,508,u),py=lerp(G+232,G+104,sm(cl((u-.05)/.95)*.98)),q=1-seg(t,21.15,.4);c.globalAlpha=q;if(q>.02)worker(px,py,lerp(1.18,.78,u),t,u<1)}c.globalAlpha=1;
  hill(G+236,16,.005,4.2,'#c2d0f0',H);
  const tl=card?1:.0+seg(t,22.2,1.8);const dy=card?-112:0;tree(205,G+300+dy,card?435:620,tl,t);
  for(const[x,y,s,a,b]of[[330,300+dy,1,'#d8232f','#ffd45a'],[402,318+dy,.72,'#1f8a4d','#fff'],[92,322+dy,.8,'#2b62c9','#ffd45a']]){const k=66*s;c.fillStyle='rgba(40,60,110,.22)';c.beginPath();c.ellipse(x,G+y+4,k*.8,9,0,0,TAU);c.fill();c.fillStyle=a;c.fillRect(x-k/2,G+y-k,k,k);c.fillStyle='rgba(0,0,0,.16)';c.fillRect(x+k*.12,G+y-k,k*.38,k);c.fillStyle=b;c.fillRect(x-6*s,G+y-k,12*s,k);c.fillRect(x-k/2,G+y-k*.6,k,11*s);c.strokeStyle=b;c.lineWidth=6*s;for(const q of[-1,1]){c.beginPath();c.ellipse(x+q*13*s,G+y-k-9*s,13*s,8*s,q*-.5,0,TAU);c.stroke()}}
  snow(t+20,H,false);
  if(!card)for(const[a,b,l]of LINES){const o=seg(t,a,.6)*(1-seg(t,b-.45,.45));l.forEach((s,i)=>{const q=seg(t,a+.35*i,.6)*(1-seg(t,b-.45,.45));let z=i?112:88;c.font=`800 ${z}px Baloo`;while(c.measureText(s).width>900){z-=2;c.font=`800 ${z}px Baloo`}txt(s,W/2,650+i*140+(1-q)*26,`800 ${z}px Baloo`,i?'#ffd75e':'#fff',Math.min(o,q)||0)})}
  garland(card?10:26,card?1:seg(t,END-.2,1),t);
  const e=t-END;if(card||e>0){const drop=card?1:cl(e/1.3),bo=card?1:1-Math.pow(1-drop,3),r=card?205:225,by=card?300:440,yy=lerp(-r-60,by,bo),ang=card?-.03:Math.sin(e*2.1)*.075*Math.exp(-e*.16);bauble(W/2,yy,r,ang,logo,t);
    const a1=card?1:seg(e,1.3,.6),y1=card?632:822;const pop=card?1:1+.18*Math.pow(1-cl((e-1.3)/.6),2);c.save();c.translate(W/2,y1);c.scale(pop,pop);txt('Merry Christmas',0,0,`700 ${card?142:148}px MoC`,'#fff',a1,{st:'#c4131f',w:22,b:30});c.restore();
    const a2=card?1:seg(e,2.3,.6);if(card){txt('आपको और आपके परिवार को',W/2,738,'700 52px Baloo','#fff',1);txt('Christmas की हार्दिक शुभकामनाएँ',W/2,806,'800 62px Baloo','#ffd75e',1)}
    else{txt('आपको और आपके परिवार को',W/2,944,'700 60px Baloo','#fff',a2);txt('हार्दिक शुभकामनाएँ!',W/2,1032,'800 88px Baloo','#ffd75e',a2);}
    const a3=card?1:seg(e,3.5,.6),y3=card?H-34:1118;c.save();c.globalAlpha=a3;c.font=`800 ${card?42:46}px Baloo`;const s='CockroachBiceps परिवार की तरफ़ से',m=c.measureText(s).width;c.fillStyle='#b5121f';c.beginPath();c.roundRect(W/2-m/2-34,y3-(card?50:54),m+68,card?70:76,38);c.fill();c.fillStyle='#fff';c.textAlign='center';c.fillText(s,W/2,y3);c.restore()}
  snow(t+7,H,true);
  if(!card){const k=Math.max(1-seg(t,0,.8),seg(t,36.4,.6));if(k>0){c.fillStyle=`rgba(5,12,32,${k})`;c.fillRect(0,0,W,H)}}
}
