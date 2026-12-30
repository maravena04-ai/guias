// Motor de animación de la Unidad 0 · Pitágoras modernizado (canvas 1920×1080)
const c=document.getElementById('c');let g=c.getContext('2d'),W=1920,H=1080;
const PAPER='#F7F4EC',INK='#1B2340',MUT='#6B7390',OR='#E8541F',BL='#1E62DC',GR='#0A8461',PU='#7C3AED',YE='#FFE38A',RE='#CF2338',NAVY='#22305C';
const cl=x=>Math.max(0,Math.min(1,x)),io=x=>x<.5?4*x*x*x:1-Math.pow(-2*x+2,3)/2,out=x=>1-Math.pow(1-x,3),bk=x=>x<=0?0:x>=1?1:1+2.4*Math.pow(x-1,3)+1.4*Math.pow(x-1,2);
const P=(t,a,d=.5,e=out)=>e(cl((t-a)/d)),L=(a,b,p)=>a+(b-a)*p;
const F=(s,w=700)=>`${w} ${s}px Inter, "DejaVu Sans", sans-serif`;
const BX=1290; // centro de la pizarra
let AUD=null,AOFF=0;function LOG(o){if(AUD&&!AOFF)AUD.push(o)}
function T(s,x,y,z,col=INK,o={}){const a=o.a??1;if(a<=0)return;const ea=g.globalAlpha*a;g.save();g.globalAlpha*=a;g.translate(x,y);const k=o.k??1;g.scale(k,k);g.font=F(z,o.w||700);g.fillStyle=col;g.textAlign=o.al||'center';g.textBaseline='middle';g.fillText(s,0,0);if(AUD&&!AOFF&&ea>.55&&String(s).trim()){const w=g.measureText(s).width*k,al=o.al||'center',x0=al==='left'?x:al==='right'?x-w:x-w/2;LOG({k:'t',s:String(s),x0,x1:x0+w,y0:y-z*k*.38,y1:y+z*k*.38})}g.restore()}
function TW(s,z,w=700){g.font=F(z,w);return g.measureText(s).width}
function RR(x,y,w,h,r,col,o={}){const ea=g.globalAlpha*(o.a??1);g.save();g.globalAlpha*=o.a??1;g.beginPath();g.roundRect(x,y,w,h,r);if(col){g.fillStyle=col;g.fill()}if(o.st){g.lineWidth=o.lw||4;g.strokeStyle=o.st;g.stroke()}g.restore();if(ea>.55&&!o.nolog)LOG({k:'r',x0:Math.min(x,x+w),x1:Math.max(x,x+w),y0:Math.min(y,y+h),y1:Math.max(y,y+h),fill:!!col,st:!!o.st})}
function CI(x,y,r,col,o={}){const ea=g.globalAlpha*(o.a??1);g.save();g.globalAlpha*=o.a??1;g.beginPath();g.arc(x,y,Math.max(0,r),0,7);if(col){g.fillStyle=col;g.fill()}if(o.st){g.lineWidth=o.lw||4;g.strokeStyle=o.st;g.stroke()}g.restore();if(ea>.55&&r>6)LOG({k:'c',cx:x,cy:y,r,x0:x-r,x1:x+r,y0:y-r,y1:y+r,fill:!!col,st:!!o.st})}
function LN(x1,y1,x2,y2,col,lw=4,o={}){const ea=g.globalAlpha*(o.a??1);g.save();g.globalAlpha*=o.a??1;g.strokeStyle=col;g.lineWidth=lw;g.lineCap='round';if(o.dash)g.setLineDash(o.dash);g.beginPath();g.moveTo(x1,y1);g.lineTo(x2,y2);g.stroke();g.restore();if(ea>.55)LOG({k:'l',ax:x1,ay:y1,bx:x2,by:y2,lw})}
// fondo con cuadrícula suave
const _bgc={};function BGC(){const k=DECO||'-';if(!_bgc[k]){const cv=document.createElement('canvas');cv.width=W;cv.height=H;const g0=g;g=cv.getContext('2d');bg();g=g0;_bgc[k]=cv}return _bgc[k]}
let DECO=null;function bg(){g.fillStyle=PAPER;g.fillRect(0,0,W,H);if(DECO){g.save();g.globalAlpha=.10;g.fillStyle=DECO;g.beginPath();g.arc(1780,120,260,0,7);g.fill();g.beginPath();g.arc(760,1040,200,0,7);g.fill();g.globalAlpha=.06;g.beginPath();g.arc(1500,980,140,0,7);g.fill();g.restore()}g.strokeStyle='rgba(27,35,64,.045)';g.lineWidth=2;for(let x=0;x<W;x+=60){g.beginPath();g.moveTo(x,0);g.lineTo(x,H);g.stroke()}for(let y=0;y<H;y+=60){g.beginPath();g.moveTo(0,y);g.lineTo(W,y);g.stroke()}}
// etiqueta de sección arriba de la pizarra
function CHIP(s,col,t){const p=P(t,0,.5);if(p<=0)return;const w=TW(s,34)+70;RR(BX-w/2,58-(1-p)*20,w,64,32,col,{a:p});T(s,BX,90-(1-p)*20,34,'#fff',{a:p})}
// texto con partes resaltadas: «*palabra*» en color
function RICH(s,x,y,z,col=INK,hi=OR,o={}){const parts=s.split('*');g.font=F(z,o.w||600);let tot=0;parts.forEach((p,i)=>{g.font=F(z,i%2?800:(o.w||600));tot+=g.measureText(p).width});let cx=x-(o.al==='left'?0:tot/2);const x0=cx,ea=g.globalAlpha*(o.a??1);parts.forEach((p,i)=>{g.font=F(z,i%2?800:(o.w||600));g.save();g.globalAlpha*=o.a??1;g.fillStyle=i%2?hi:col;g.textAlign='left';g.textBaseline='middle';g.fillText(p,cx,y);g.restore();cx+=g.measureText(p).width});if(ea>.55&&s.replace(/\*/g,'').trim())LOG({k:'t',s:s.replace(/\*/g,''),x0,x1:x0+tot,y0:y-z*.38,y1:y+z*.38})}
// ---------- Pitágoras (polerón turquesa, audífonos y escuadra) ----------
const OL='#1B2340',SK='#F5CBA0',TQ='#2EC4B0',TQD='#1E9A8B',NV='#232E5E',YL='#FBBF24',WH='#F6F6FA';
function PITA(t,st){AOFF++;const talk=st.talk,pt=st.point||0,bob=Math.sin(t*2.1)*4;
 g.save();g.fillStyle='rgba(0,0,0,.09)';g.beginPath();g.ellipse(320,1032,190,20,0,0,7);g.fill();
 RR(232,895,88,110,0,NV,{st:OL,lw:4});RR(340,895,88,110,0,NV,{st:OL,lw:4});
 [[212],[332]].forEach(([x])=>{RR(x,992,116,48,16,WH,{st:OL,lw:4});RR(x+2,1026,112,12,5,'#C9CEDC');LN(x+34,1008,x+72,1020,YL,7)});
 g.translate(0,bob);
 const arm=(sx,sy,hx,hy,th)=>{g.save();g.lineCap='round';g.strokeStyle=OL;g.lineWidth=74;g.beginPath();g.moveTo(sx,sy);g.lineTo(hx,hy);g.stroke();g.strokeStyle=TQ;g.lineWidth=66;g.stroke();g.restore();CI(hx,hy,33,SK,{st:OL,lw:4});if(th){g.save();g.translate(hx,hy);g.rotate(th);RR(26,-12,22,24,10,SK,{st:OL,lw:3});g.restore()}};
 arm(225,712,170,858,0);
 g.beginPath();g.moveTo(222,688);g.quadraticCurveTo(330,668,438,688);g.lineTo(456,915);g.lineTo(204,915);g.closePath();g.fillStyle=TQ;g.fill();g.lineWidth=4;g.strokeStyle=OL;g.stroke();
 RR(206,884,248,31,0,TQD,{st:OL,lw:4});RR(265,836,132,52,18,TQD);
 g.beginPath();g.moveTo(343,775);g.lineTo(343,828);g.lineTo(396,828);g.closePath();g.fillStyle=YL;g.fill();RR(345,814,11,11,1,null,{st:OL,lw:2.5});
 const ra=L(1.33,-.1,io(pt))+Math.sin(t*2.6)*.03*(1-pt),hx=435+Math.cos(ra)*158,hy=712+Math.sin(ra)*158;arm(435,712,hx,hy,pt>.5?ra:0);
 // cabeza
 [[203,470,46],[208,418,40],[457,418,40],[462,470,46]].forEach(([x,y,r])=>CI(x,y,r,WH,{st:OL,lw:4}));
 g.beginPath();g.ellipse(330,468,126,132,0,0,7);g.fillStyle=SK;g.fill();g.strokeStyle=OL;g.lineWidth=4;g.stroke();
 CI(330,338,26,WH,{st:OL,lw:4});[[282,378,28],[330,368,32],[378,378,28]].forEach(([x,y,r])=>CI(x,y,r,WH));
 g.save();g.strokeStyle=NV;g.lineWidth=17;g.lineCap='round';g.beginPath();g.arc(330,470,150,Math.PI+.18,-.18);g.stroke();g.restore();
 [[178,190],[432,440]].forEach(([x,xi])=>{RR(x,446,50,88,18,TQ,{st:OL,lw:4});RR(xi,460,30,60,10,YL)});
 RR(245,408,70,19,9,WH);RR(350,408,70,19,9,WH);
 const bl=(t%3.9)<.13;
 [[285,288],[380,383]].forEach(([x,px])=>{if(bl){LN(x-24,478,x+24,478,OL,5)}else{CI(x,478,27,'#fff',{st:OL,lw:3});CI(px,475,13,OL);CI(px+5,470,4,'#fff')}});
 CI(285,476,41,null,{st:'#2B3566',lw:6});CI(380,476,41,null,{st:'#2B3566',lw:6});LN(326,474,339,474,'#2B3566',6);
 // barba
 const B=[[218,560,50],[238,622,56],[282,684,60],[330,724,58],[378,684,60],[422,622,56],[442,560,50],[330,640,84],[300,590,60],[360,590,60]];
 g.save();g.fillStyle=OL;B.forEach(([x,y,r])=>{g.beginPath();g.arc(x,y,r+4,0,7);g.fill()});g.fillStyle='#F8F8FB';B.forEach(([x,y,r])=>{g.beginPath();g.arc(x,y,r,0,7);g.fill()});g.restore();
 g.save();g.fillStyle='#F4A7A0';g.beginPath();g.ellipse(246,537,22,13,0,0,7);g.ellipse(414,537,22,13,0,0,7);g.fill();g.restore();
 g.save();g.fillStyle='#E2A882';g.beginPath();g.ellipse(330,528,26,23,0,0,7);g.fill();g.restore();
 if(talk){const mo=Math.abs(Math.sin(t*13))*14+5;g.save();g.fillStyle='#5A1E2A';g.beginPath();g.ellipse(330,594,24,mo,0,0,7);g.fill();g.fillStyle='#E35D6A';g.beginPath();g.ellipse(330,594+mo*.45,14,mo*.4,0,0,7);g.fill();g.restore()}
 else{g.save();g.strokeStyle='#5A1E2A';g.lineWidth=6;g.lineCap='round';g.beginPath();g.arc(330,566,36,.28*Math.PI,.72*Math.PI);g.stroke();g.restore()}
 g.restore();AOFF--}
// ---------- globo de diálogo ----------
function BUBBLE(t,says){let cur=null,ci=-1;says.forEach((s,i)=>{if(t>=s[0]){cur=s;ci=i}});if(!cur)return false;AOFF++;const el=t-cur[0],txt=cur[1],n=Math.floor(el*VEL);const talk=n<txt.replace(/\*/g,'').length;
 const x=26,y=26,maxw=650,pad=24,z=30,lh=40;g.font=F(z,500);const words=txt.split(' ');const lines=[];let ln='';words.forEach(wd=>{const tst=ln?ln+' '+wd:wd;if(g.measureText(tst.replace(/\*/g,'')).width>maxw-2*pad){lines.push(ln);ln=wd}else ln=tst});lines.push(ln);
 let mw=0;lines.forEach(l=>{g.font=F(z,500);mw=Math.max(mw,g.measureText(l.replace(/\*/g,'')).width+40)});const w=Math.min(maxw,Math.max(300,mw+2*pad)),h=pad*2+lines.length*lh-8;
 const p=P(t,cur[0],.25,bk),a=ci===0?P(t,cur[0],.25):1;g.save();g.globalAlpha*=a;g.translate(x+180,y+h);g.scale(.92+.08*p,.92+.08*p);g.translate(-(x+180),-(y+h));
 RR(x,y,w,h,22,'#fff',{st:INK,lw:3.5});g.beginPath();g.moveTo(x+150,y+h-2);g.lineTo(x+180,y+h+40);g.lineTo(x+205,y+h-2);g.fillStyle='#fff';g.fill();g.strokeStyle=INK;g.lineWidth=3.5;g.beginPath();g.moveTo(x+150,y+h);g.lineTo(x+180,y+h+40);g.lineTo(x+205,y+h);g.stroke();
 let left=n;lines.forEach((l,i)=>{const vis=l.replace(/\*/g,'').length,take=Math.max(0,Math.min(vis,left));left-=vis+1;if(take<=0)return;let k=0,out2='';for(const ch of l){if(ch==='*'){out2+=ch;continue}if(k>=take)break;out2+=ch;k++}if((out2.match(/\*/g)||[]).length%2)out2+='*';RICH(out2,x+pad,y+pad+16+i*lh,z,INK,OR,{al:'left',w:500})});
 g.restore();BUBH=y+h+40;AOFF--;return talk}
let BUBH=0;
// ---------- piezas de pizarra ----------
function NL(y,a,b,t,t0,x0=780,x1=1800){const p=P(t,t0,.7,io);const X=v=>L(x0,x1,(v-a)/(b-a));if(p<=0)return X;LN(x0-30,y,L(x0-30,x1+30,p),y,INK,5);for(let v=a;v<=b;v++){const q=P(t,t0+.25+(v-a)*.04,.3);if(q<=0)continue;LN(X(v),y-16,X(v),y+16,INK,4,{a:q});T(String(v),X(v),y+48,32,INK,{a:q,w:600})}return X}
function HOP(X,y,a,b,t,t0,col,lab,h=90,d=.8){const p=P(t,t0,d,io);if(p<=0)return;const xa=X(a),xb=X(b);g.save();g.strokeStyle=col;g.lineWidth=7;g.lineCap='round';g.beginPath();let px=null,py=null;for(let i=0;i<=40*p;i++){const u=i/40,xx=L(xa,xb,u),yy=y-Math.sin(u*Math.PI)*h;i?g.lineTo(xx,yy):g.moveTo(xx,yy);if(i&&i%4==0&&p>.9){LOG({k:'l',ax:px,ay:py,bx:xx,by:yy,lw:7,hop:1})}if(i%4==0){px=xx;py=yy}}g.stroke();g.restore();if(p>=1){g.save();g.translate(xb,y-4);g.rotate(xb>xa?.5:Math.PI-.5);g.fillStyle=col;g.beginPath();g.moveTo(0,0);g.lineTo(-22,-12);g.lineTo(-22,12);g.fill();g.restore()}if(lab)T(lab,(xa+xb)/2,y-h-34,38,col,{a:P(t,t0+d*.5,.3),w:800})}
function MARK(X,y,v,col,t,t0,r=26){const p=bk(P(t,t0,.4,x=>x));if(p<=0)return;CI(X(v),y,r*p,col);T(String(v),X(v),y,28*p,'#fff',{w:800})}
// ecuación grande que aparece
function EQ(s,x,y,z,t,t0,col=INK,hi=OR){const p=P(t,t0,.5);if(p<=0)return;RICH(s,x,y+(1-p)*24,z,col,hi,{a:p,w:700})}
// tarjeta con fondo
function CARD(x,y,w,h,t,t0,col='#fff',st=null){const p=P(t,t0,.45);if(p<=0)return 0;RR(x,y+(1-p)*30,w,h,26,col,{a:p,st:st||'rgba(27,35,64,.12)',lw:3});return p}
// cierre: recuadro de resumen
function RESUMEN(t,tit,rows,col){RR(700,150,1180,840,34,'#fff',{st:col,lw:6,a:P(t,0,.4)});RR(700,150,1180,96,34,col,{a:P(t,0,.4)});RR(700,210,1180,36,0,col,{a:P(t,0,.4),nolog:1});T(tit,1290,198,42,'#fff',{a:P(t,.2,.4)});
 rows.forEach((r,i)=>{const a=P(t,.8+i*1.1,.5);RICH(r,750,310+i*(620/Math.max(rows.length,1))+(1-a)*20,i===rows.length-1&&r.startsWith('★')?36:36,INK,col,{al:'left',a})})}
// ---------- escenas ----------
const VEL=26;const S=[];function add(d,says,draw,sfx=[],point=0,deco=null){const last=says.length?says[says.length-1]:null;const auto=last?last[0]+last[1].replace(/\*/g,'').length/VEL+3.2:6;S.push({d:Math.max(d||0,auto),says,draw,sfx,point,deco})}
// diálogos espaciados según lo que se demora en leer
function seq(t0,arr){let t=t0;return arr.map(s=>{const r=[t,s];t+=s.replace(/\*/g,'').length/VEL+3.0;return r})}
// confeti
let CFQ=[];function CONFETTI(t,t0,cx=1290,cy=500){CFQ.push([t,t0,cx,cy])}
function _CONF(t,t0,cx,cy){const e=t-t0;if(e<0||e>2.6)return;const cols=[OR,BL,GR,PU,'#F5B700',RE];for(let i=0;i<70;i++){const a=(i*137.5)%360*Math.PI/180,v=380+(i*53)%420,x=cx+Math.cos(a)*v*e,y=cy+Math.sin(a)*v*e*.7+520*e*e;g.save();g.globalAlpha=Math.max(0,1-e/2.6);g.translate(x,y);g.rotate(e*6+i);g.fillStyle=cols[i%6];g.fillRect(-9,-5,18,10);g.restore()}}
const FD=.35;
window.chk=()=>{g.font=F(30,500);const out=[];S.forEach((s,i)=>s.says.forEach(([t,x])=>{const ws=x.replace(/\*/g,'').split(' ');let n=1,ln='';ws.forEach(w=>{const tt=ln?ln+' '+w:w;if(g.measureText(tt).width>602){n++;ln=w}else ln=tt});if(n>4)out.push(i+':'+n+':'+x.slice(0,40))}));return out.join('\n')+' | dur '+S.reduce((a,s)=>a+s.d,0).toFixed(1)};
window.info=()=>S.map(s=>({d:s.d,sfx:s.sfx}));
window.draw=(i,t)=>{const s=S[i];g.setTransform(1,0,0,1,0,0);g.globalAlpha=1;DECO=s.deco;BUBH=0;CFQ=[];g.clearRect(0,0,W,H);s.draw(t);g.globalCompositeOperation='destination-over';CFQ.forEach(q=>_CONF(...q));g.drawImage(BGC(),0,0);g.globalCompositeOperation='source-over';const talk=BUBBLE(t,s.says);const pt=typeof s.point==='function'?s.point(t):s.point;let jp=0;s.sfx.forEach(([tk,k])=>{if((k==='ok'||k==='fin')&&t>tk&&t<tk+.5)jp=Math.sin(Math.PI*(t-tk)/.5)*30});g.save();g.translate(0,-jp);PITA(t+i*7.3,{talk,point:pt});g.restore();
 const tot=S.reduce((a,x)=>a+x.d,0),done=S.slice(0,i).reduce((a,x)=>a+x.d,0)+t;g.fillStyle=OR;g.fillRect(0,1072,W*Math.min(1,done/tot),8);
 const fin=cl((t-(s.d-FD))/FD),ini=1-cl(t/FD);const e=Math.max(fin,i===0?0:ini);if(e>0){g.globalAlpha=e;g.fillStyle=PAPER;g.fillRect(0,0,W,H);g.globalAlpha=1}};
// ---------- auditoría: ninguna caja o línea tapa texto, ni texto sobre texto ----------
function _ix(a,b,m=0){return a.x0+m<b.x1&&b.x0+m<a.x1&&a.y0+m<b.y1&&b.y0+m<a.y1}
function _in(a,b,tol=3){if(b.k==='c'){return [[a.x0,a.y0],[a.x1,a.y0],[a.x0,a.y1],[a.x1,a.y1]].every(([x,y])=>Math.hypot(x-b.cx,y-b.cy)<=b.r+tol)}return a.x0>=b.x0-tol&&a.x1<=b.x1+tol&&a.y0>=b.y0-tol&&a.y1<=b.y1+tol}
function _segbox(l,b){const ex=l.lw/2;const B={x0:b.x0-ex,x1:b.x1+ex,y0:b.y0-ex,y1:b.y1+ex};for(let k=0;k<=24;k++){const u=k/24,x=l.ax+(l.bx-l.ax)*u,y=l.ay+(l.by-l.ay)*u;if(x>B.x0&&x<B.x1&&y>B.y0&&y<B.y1)return true}return false}
window.audit=(i,t)=>{AUD=[];draw(i,t);const A0=AUD;AUD=null;const out=[];const A=A0.filter((o,j)=>!(o.k==='t'&&A0.some((p,q)=>q>j&&p.k==='t'&&p.s===o.s&&Math.abs(p.x0-o.x0)<3&&Math.abs(p.y0-o.y0)<3)));const tx=A.map((o,j)=>[o,j]).filter(([o])=>o.k==='t');
 const sh=v=>({x0:v.x0+1,x1:v.x1-1,y0:v.y0+1,y1:v.y1-1});
 tx.forEach(([a,ia])=>{const A2=sh(a);
  if(a.x0<735||a.x1>1905||a.y0<0||a.y1>1068)out.push('fuera de la pizarra: «'+a.s+'»');
  if(BUBH&&a.x0<720&&a.y0<BUBH)out.push('choca con el globo: «'+a.s+'»');
  tx.forEach(([b,ib])=>{if(ib>ia&&_ix(A2,sh(b),2))out.push('texto sobre texto: «'+a.s+'» / «'+b.s+'»')});
  A.forEach((b,ib)=>{if(b.k==='t')return;if(b.k==='l'){if(_segbox(b,A2)&&!(ib<ia&&A.some((c,ic)=>ic>ib&&ic<ia&&c.fill&&(c.k==='r'||c.k==='c')&&_in(A2,c))))out.push('línea cruza «'+a.s+'»');return}
   if(!_ix(A2,b))return;const inside=_in(A2,b);
   if(ib>ia){if(b.fill)out.push('caja tapa «'+a.s+'»');else if(!inside)out.push('borde cruza «'+a.s+'»')}
   else if(!inside)out.push('texto se sale de su caja: «'+a.s+'»')})});
 return [...new Set(out)]};
window.auditAll=(dt=.5)=>{const R=[];S.forEach((s,i)=>{let prev=new Set();for(let t=FD+.05;t<s.d-FD;t+=dt){const cur=new Set(audit(i,t));cur.forEach(m=>{if(prev.has(m))R.push('escena '+i+' t='+t.toFixed(1)+': '+m)});prev=cur}});return [...new Map(R.map(r=>[r.replace(/ t=[\d.]+/,'')+'',r])).values()]};
window.shot=(i,t)=>{draw(i,t);return c.toDataURL('image/jpeg',.9).slice(23)};
// portada común
function PORTADA(num,tit,sub,col){add(7,[[1.2,`¡Hola! Soy *Pitágoras*, versión 2027. Hoy: ${tit.toLowerCase()}.`],[4.6,'Matemática con calma, paso a paso. ¿Vamos?']],t=>{const p=P(t,.1,.7,bk);RR(760,250,1060,520,40,col,{a:P(t,0,.4)});g.save();g.globalAlpha=P(t,.1,.4);T('PAES M1 · UNIDAD 0',1290,330,34,'rgba(255,255,255,.85)',{w:800});T('Clase '+num,1290,420,64,'#fff',{k:.6+.4*p,w:800});g.restore();
 const z=tit.length>30?58:68;T(tit,1290,540,z,'#fff',{a:P(t,.6,.5),w:800});T(sub,1290,640,34,'rgba(255,255,255,.9)',{a:P(t,1,.5),w:500})},[[.3,'pop'],[1.2,'wh']],t=>P(t,3.5,.8))}

function TABLA(t,cols,rows,x,y,cw,rh,t0,col){const a=P(t,t0,.4);if(a<=0)return;const w=cols.length*cw;RR(x,y,w,rh,14,col,{a});cols.forEach((c,j)=>T(c,x+cw*j+cw/2,y+rh/2,34,'#fff',{a,w:800}));
 rows.forEach((r,i)=>{const b=P(t,r.t,.4);if(b<=0)return;const yy=y+rh*(i+1);RR(x,yy+6,w,rh-8,14,r.ok?'#E6F4EE':'#fff',{a:b,st:r.ok?GR:'rgba(27,35,64,.12)',lw:r.ok?4:2});r.v.forEach((v,j)=>T(String(v),x+cw*j+cw/2,yy+rh/2+2,36,j===r.v.length-1?(r.ok?GR:OR):INK,{a:b,w:j===r.v.length-1?800:600}));if(r.note)T(r.note,x+w+24,yy+rh/2,30,r.ok?GR:MUT,{a:b,al:'left',w:700})})}
function COUNT(t,t0,x,y,n=5){const e=t-t0;if(e<0)return;const left=Math.max(0,n-e),fr=left/n;g.save();g.lineWidth=14;g.strokeStyle='rgba(124,58,237,.18)';g.beginPath();g.arc(x,y,70,0,7);g.stroke();g.strokeStyle=PU;g.lineCap='round';g.beginPath();g.arc(x,y,70,-Math.PI/2,-Math.PI/2+fr*Math.PI*2);g.stroke();g.restore();T(left>0?String(Math.ceil(left)):'¡Ya!',x,y,left>0?64:40,PU,{w:800})}
