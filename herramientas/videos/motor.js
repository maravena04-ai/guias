// Motor de animación de la Unidad 0 · Pitágoras modernizado (canvas 1920×1080)
const c=document.getElementById('c'),g=c.getContext('2d'),W=1920,H=1080;
const PAPER='#F7F4EC',INK='#1B2340',MUT='#6B7390',OR='#E8541F',BL='#1E62DC',GR='#0A8461',PU='#7C3AED',YE='#FFE38A',RE='#CF2338',NAVY='#22305C';
const cl=x=>Math.max(0,Math.min(1,x)),io=x=>x<.5?4*x*x*x:1-Math.pow(-2*x+2,3)/2,out=x=>1-Math.pow(1-x,3),bk=x=>x<=0?0:x>=1?1:1+2.4*Math.pow(x-1,3)+1.4*Math.pow(x-1,2);
const P=(t,a,d=.5,e=out)=>e(cl((t-a)/d)),L=(a,b,p)=>a+(b-a)*p;
const F=(s,w=700)=>`${w} ${s}px Inter, "DejaVu Sans", sans-serif`;
const BX=1290; // centro de la pizarra
function T(s,x,y,z,col=INK,o={}){const a=o.a??1;if(a<=0)return;g.save();g.globalAlpha*=a;g.translate(x,y);const k=o.k??1;g.scale(k,k);g.font=F(z,o.w||700);g.fillStyle=col;g.textAlign=o.al||'center';g.textBaseline='middle';g.fillText(s,0,0);g.restore()}
function TW(s,z,w=700){g.font=F(z,w);return g.measureText(s).width}
function RR(x,y,w,h,r,col,o={}){g.save();g.globalAlpha*=o.a??1;g.beginPath();g.roundRect(x,y,w,h,r);if(col){g.fillStyle=col;g.fill()}if(o.st){g.lineWidth=o.lw||4;g.strokeStyle=o.st;g.stroke()}g.restore()}
function CI(x,y,r,col,o={}){g.save();g.globalAlpha*=o.a??1;g.beginPath();g.arc(x,y,Math.max(0,r),0,7);if(col){g.fillStyle=col;g.fill()}if(o.st){g.lineWidth=o.lw||4;g.strokeStyle=o.st;g.stroke()}g.restore()}
function LN(x1,y1,x2,y2,col,lw=4,o={}){g.save();g.globalAlpha*=o.a??1;g.strokeStyle=col;g.lineWidth=lw;g.lineCap='round';if(o.dash)g.setLineDash(o.dash);g.beginPath();g.moveTo(x1,y1);g.lineTo(x2,y2);g.stroke();g.restore()}
// fondo con cuadrícula suave
let DECO=null;function bg(){g.fillStyle=PAPER;g.fillRect(0,0,W,H);if(DECO){g.save();g.globalAlpha=.10;g.fillStyle=DECO;g.beginPath();g.arc(1780,120,260,0,7);g.fill();g.beginPath();g.arc(760,1040,200,0,7);g.fill();g.globalAlpha=.06;g.beginPath();g.arc(1500,980,140,0,7);g.fill();g.restore()}g.strokeStyle='rgba(27,35,64,.045)';g.lineWidth=2;for(let x=0;x<W;x+=60){g.beginPath();g.moveTo(x,0);g.lineTo(x,H);g.stroke()}for(let y=0;y<H;y+=60){g.beginPath();g.moveTo(0,y);g.lineTo(W,y);g.stroke()}}
// etiqueta de sección arriba de la pizarra
function CHIP(s,col,t){const p=P(t,0,.5);if(p<=0)return;const w=TW(s,34)+70;RR(BX-w/2,58-(1-p)*20,w,64,32,col,{a:p});T(s,BX,90-(1-p)*20,34,'#fff',{a:p})}
// texto con partes resaltadas: «*palabra*» en color
function RICH(s,x,y,z,col=INK,hi=OR,o={}){const parts=s.split('*');g.font=F(z,o.w||600);let tot=0;parts.forEach((p,i)=>{g.font=F(z,i%2?800:(o.w||600));tot+=g.measureText(p).width});let cx=x-(o.al==='left'?0:tot/2);parts.forEach((p,i)=>{g.font=F(z,i%2?800:(o.w||600));g.save();g.globalAlpha*=o.a??1;g.fillStyle=i%2?hi:col;g.textAlign='left';g.textBaseline='middle';g.fillText(p,cx,y);g.restore();cx+=g.measureText(p).width})}
// ---------- Pitágoras ----------
function PITA(t,st){const talk=st.talk,pt=st.point||0,cx=330,cy=1010,s=1;const bob=Math.sin(t*2.1)*5;g.save();g.translate(cx,cy+bob*.3);g.scale(.8,.8);
 // sombra
 g.fillStyle='rgba(0,0,0,.08)';g.beginPath();g.ellipse(0,8,150,22,0,0,7);g.fill();
 // piernas
 RR(-62,-260,52,250,22,'#2D3A66');RR(10,-260,52,250,22,'#2D3A66');
 // zapatillas
 RR(-86,-28,88,40,18,'#fff',{st:'#C9CEDC',lw:3});RR(-86,-2,88,14,7,OR);RR(4,-28,88,40,18,'#fff',{st:'#C9CEDC',lw:3});RR(4,-2,88,14,7,OR);
 g.translate(0,bob);
 // brazo izquierdo (al costado)
 g.save();g.translate(-112,-500);g.rotate(.18+Math.sin(t*2.1)*.03);RR(-30,0,60,230,30,NAVY);CI(0,238,30,'#F2C29B');g.restore();
 // cuerpo: polerón
 g.beginPath();g.moveTo(-130,-250);g.lineTo(-120,-505);g.quadraticCurveTo(0,-560,120,-505);g.lineTo(130,-250);g.quadraticCurveTo(0,-228,-130,-250);g.fillStyle=NAVY;g.fill();
 RR(-125,-280,250,36,14,'#1A2549');// pretina
 RR(-92,-405,184,80,22,'#1A2549');// bolsillo canguro
 T('a²+b²=c²',0,-365,32,'#fff',{w:800});
 LN(-30,-515,-36,-455,'#E9ECF5',5);LN(30,-515,36,-455,'#E9ECF5',5);CI(-36,-452,7,'#E9ECF5');CI(36,-452,7,'#E9ECF5');
 // reloj inteligente en la mano que apunta
 // brazo derecho (apunta a la pizarra)
 const ang=L(-.15,-1.75,io(pt))+Math.sin(t*2.6)*.04*(1-pt);g.save();g.translate(112,-500);g.rotate(ang);RR(-30,0,60,230,30,NAVY);RR(-26,196,52,22,8,'#111');RR(-18,200,36,14,4,'#3BD6A6');CI(0,240,30,'#F2C29B');if(pt>.5){g.save();g.translate(0,262);RR(-9,-6,18,46,9,'#F2C29B');g.restore()}g.restore();
 // capucha detrás del cuello
 g.beginPath();g.ellipse(0,-540,120,46,0,0,7);g.fillStyle='#1A2549';g.fill();
 // cuello y cabeza
 RR(-34,-600,68,70,20,'#E8B48C');
 const hx=0,hy=-700;
 // pelo blanco rizado
 [[-95,-40,52],[-70,-95,50],[-20,-120,52],[40,-112,52],[88,-70,50],[100,-15,44],[-104,15,42]].forEach(([a,b,r])=>CI(hx+a,hy+b,r,'#F4F4F7',{st:'#DADDE7',lw:3}));
 g.beginPath();g.ellipse(hx,hy,92,112,0,0,7);g.fillStyle='#F2C29B';g.fill();
 // orejas
 CI(hx-92,hy+6,20,'#E8B48C');CI(hx+92,hy+6,20,'#E8B48C');
 // corona de laurel
 for(let i=-4;i<=4;i++){if(!i)continue;const a=-Math.PI/2+i*.28;g.save();g.translate(hx+Math.cos(a)*96,hy-14+Math.sin(a)*100);g.rotate(a+Math.PI/2+(i<0?-.6:.6));g.beginPath();g.ellipse(0,0,10,22,0,0,7);g.fillStyle=i%2?'#3E9B5A':'#2E7D47';g.fill();g.restore()}
 // barba
 [[-78,40,44],[-50,82,48],[0,100,54],[50,82,48],[78,40,44],[-30,118,40],[30,118,40],[0,140,38]].forEach(([a,b,r])=>CI(hx+a,hy+b,r,'#F4F4F7',{st:'#DADDE7',lw:3}));
 // cejas
 const ce=talk?Math.sin(t*5)*3:0;RR(hx-62,hy-40-ce,46,13,7,'#E3E5EC');RR(hx+16,hy-40-ce,46,13,7,'#E3E5EC');
 // ojos (parpadeo)
 const bl=(t%3.7)<.12?.12:1;g.fillStyle=INK;g.beginPath();g.ellipse(hx-38,hy-8,9,12*bl,0,0,7);g.fill();g.beginPath();g.ellipse(hx+38,hy-8,9,12*bl,0,0,7);g.fill();
 // lentes redondos
 CI(hx-38,hy-6,30,null,{st:INK,lw:5});CI(hx+38,hy-6,30,null,{st:INK,lw:5});LN(hx-8,hy-8,hx+8,hy-8,INK,5);
 // nariz
 g.beginPath();g.ellipse(hx,hy+22,13,16,0,0,7);g.fillStyle='#E7A983';g.fill();
 // bigote y boca
 const mo=talk?Math.abs(Math.sin(t*13))*16+3:3;g.beginPath();g.ellipse(hx,hy+62,22,mo,0,0,7);g.fillStyle='#7A2E2E';g.fill();
 g.beginPath();g.ellipse(hx-28,hy+46,36,15,-.15,0,7);g.ellipse(hx+28,hy+46,36,15,.15,0,7);g.fillStyle='#FFFFFF';g.fill();
 g.restore()}
// ---------- globo de diálogo ----------
function BUBBLE(t,says){let cur=null,ci=-1;says.forEach((s,i)=>{if(t>=s[0]){cur=s;ci=i}});if(!cur)return false;const el=t-cur[0],txt=cur[1],n=Math.floor(el*VEL),shown=txt.slice(0,n);const talk=n<txt.length;
 const x=36,y=36,w=650,pad=28,z=32;g.font=F(z,600);const words=txt.split(' ');const lines=[];let ln='';words.forEach(wd=>{const tst=ln?ln+' '+wd:wd;if(g.measureText(tst.replace(/\*/g,'')).width>w-2*pad){lines.push(ln);ln=wd}else ln=tst});lines.push(ln);
 const h=pad*2+lines.length*44,p=P(t,cur[0],.25,bk),a=ci===0?P(t,cur[0],.25):1;g.save();g.globalAlpha*=a;g.translate(x+w/2,y+h);g.scale(.9+.1*p,.9+.1*p);g.translate(-(x+w/2),-(y+h));
 RR(x,y,w,h,30,'#fff',{st:INK,lw:4});g.beginPath();g.moveTo(x+250,y+h-2);g.lineTo(x+300,y+h+52);g.lineTo(x+330,y+h-2);g.fillStyle='#fff';g.fill();g.strokeStyle=INK;g.lineWidth=4;g.beginPath();g.moveTo(x+250,y+h);g.lineTo(x+300,y+h+52);g.lineTo(x+330,y+h);g.stroke();
 let left=n;lines.forEach((l,i)=>{const vis=l.replace(/\*/g,'').length,take=Math.max(0,Math.min(vis,left));left-=vis+1;if(take<=0)return;let k=0,out2='';for(const ch of l){if(ch==='*'){out2+=ch;continue}if(k>=take)break;out2+=ch;k++}if((out2.match(/\*/g)||[]).length%2)out2+='*';RICH(out2,x+pad,y+pad+22+i*44,z,INK,OR,{al:'left'})});
 g.restore();return talk}
// ---------- piezas de pizarra ----------
function NL(y,a,b,t,t0,x0=780,x1=1800){const p=P(t,t0,.7,io);const X=v=>L(x0,x1,(v-a)/(b-a));if(p<=0)return X;LN(x0-30,y,L(x0-30,x1+30,p),y,INK,5);for(let v=a;v<=b;v++){const q=P(t,t0+.25+(v-a)*.04,.3);if(q<=0)continue;LN(X(v),y-16,X(v),y+16,INK,4,{a:q});T(String(v),X(v),y+48,32,INK,{a:q,w:600})}return X}
function HOP(X,y,a,b,t,t0,col,lab,h=90,d=.8){const p=P(t,t0,d,io);if(p<=0)return;const xa=X(a),xb=X(b);g.save();g.strokeStyle=col;g.lineWidth=7;g.lineCap='round';g.beginPath();for(let i=0;i<=40*p;i++){const u=i/40,xx=L(xa,xb,u),yy=y-Math.sin(u*Math.PI)*h;i?g.lineTo(xx,yy):g.moveTo(xx,yy)}g.stroke();g.restore();if(p>=1){const ang=Math.atan2(0,xb-xa);g.save();g.translate(xb,y-4);g.rotate(xb>xa?.5:Math.PI-.5);g.fillStyle=col;g.beginPath();g.moveTo(0,0);g.lineTo(-22,-12);g.lineTo(-22,12);g.fill();g.restore()}if(lab)T(lab,(xa+xb)/2,y-h-34,38,col,{a:P(t,t0+d*.5,.3),w:800})}
function MARK(X,y,v,col,t,t0,r=26){const p=bk(P(t,t0,.4,x=>x));if(p<=0)return;CI(X(v),y,r*p,col);T(String(v),X(v),y,28*p,'#fff',{w:800})}
// ecuación grande que aparece
function EQ(s,x,y,z,t,t0,col=INK,hi=OR){const p=P(t,t0,.5);if(p<=0)return;RICH(s,x,y+(1-p)*24,z,col,hi,{a:p,w:700})}
// tarjeta con fondo
function CARD(x,y,w,h,t,t0,col='#fff',st=null){const p=P(t,t0,.45);if(p<=0)return 0;RR(x,y+(1-p)*30,w,h,26,col,{a:p,st:st||'rgba(27,35,64,.12)',lw:3});return p}
// cierre: recuadro de resumen
function RESUMEN(t,tit,rows,col){bg();RR(700,150,1180,840,34,'#fff',{st:col,lw:6,a:P(t,0,.4)});RR(700,150,1180,96,34,col,{a:P(t,0,.4)});RR(700,210,1180,36,0,col,{a:P(t,0,.4)});T(tit,1290,198,42,'#fff',{a:P(t,.2,.4)});
 rows.forEach((r,i)=>{const a=P(t,.8+i*1.1,.5);RICH(r,750,310+i*(620/Math.max(rows.length,1))+(1-a)*20,i===rows.length-1&&r.startsWith('★')?36:36,INK,col,{al:'left',a})})}
// ---------- escenas ----------
const VEL=26;const S=[];function add(d,says,draw,sfx=[],point=0,deco=null){const last=says.length?says[says.length-1]:null;const auto=last?last[0]+last[1].replace(/\*/g,'').length/VEL+3.2:6;S.push({d:Math.max(d||0,auto),says,draw,sfx,point,deco})}
// diálogos espaciados según lo que se demora en leer
function seq(t0,arr){let t=t0;return arr.map(s=>{const r=[t,s];t+=s.replace(/\*/g,'').length/VEL+3.0;return r})}
// confeti
function CONFETTI(t,t0,cx=1290,cy=500){const e=t-t0;if(e<0||e>2.6)return;const cols=[OR,BL,GR,PU,'#F5B700',RE];for(let i=0;i<70;i++){const a=(i*137.5)%360*Math.PI/180,v=380+(i*53)%420,x=cx+Math.cos(a)*v*e,y=cy+Math.sin(a)*v*e*.7+520*e*e;g.save();g.globalAlpha=Math.max(0,1-e/2.6);g.translate(x,y);g.rotate(e*6+i);g.fillStyle=cols[i%6];g.fillRect(-9,-5,18,10);g.restore()}}
const FD=.35;
window.chk=()=>{g.font=F(32,600);const out=[];S.forEach((s,i)=>s.says.forEach(([t,x])=>{const ws=x.replace(/\*/g,'').split(' ');let n=1,ln='';ws.forEach(w=>{const tt=ln?ln+' '+w:w;if(g.measureText(tt).width>594){n++;ln=w}else ln=tt});if(n>4)out.push(i+':'+n+':'+x.slice(0,40))}));return out.join('\n')+' | dur '+S.reduce((a,s)=>a+s.d,0).toFixed(1)};
window.info=()=>S.map(s=>({d:s.d,sfx:s.sfx}));
window.draw=(i,t)=>{const s=S[i];g.setTransform(1,0,0,1,0,0);g.globalAlpha=1;DECO=s.deco;bg();s.draw(t);const talk=BUBBLE(t,s.says);const pt=typeof s.point==='function'?s.point(t):s.point;let jp=0;s.sfx.forEach(([tk,k])=>{if((k==='ok'||k==='fin')&&t>tk&&t<tk+.5)jp=Math.sin(Math.PI*(t-tk)/.5)*34});g.save();g.translate(0,-jp);PITA(t+i*7.3,{talk,point:pt});g.restore();
 const fin=cl((t-(s.d-FD))/FD),ini=1-cl(t/FD);const e=Math.max(fin,i===0?0:ini);if(e>0){g.globalAlpha=e;g.fillStyle=PAPER;g.fillRect(0,0,W,H);g.globalAlpha=1}};
window.shot=(i,t)=>{draw(i,t);return c.toDataURL('image/jpeg',.9).slice(23)};
// portada común
function PORTADA(num,tit,sub,col){add(7,[[1.2,`¡Hola! Soy *Pitágoras*, versión 2027. Hoy: ${tit.toLowerCase()}.`],[4.6,'Matemática con calma, paso a paso. ¿Vamos?']],t=>{const p=P(t,.1,.7,bk);RR(760,250,1060,520,40,col,{a:P(t,0,.4)});g.save();g.globalAlpha=P(t,.1,.4);T('PAES M1 · UNIDAD 0',1290,330,34,'rgba(255,255,255,.85)',{w:800});T('Clase '+num,1290,420,64,'#fff',{k:.6+.4*p,w:800});g.restore();
 const z=tit.length>30?58:68;T(tit,1290,540,z,'#fff',{a:P(t,.6,.5),w:800});T(sub,1290,640,34,'rgba(255,255,255,.9)',{a:P(t,1,.5),w:500})},[[.3,'pop'],[1.2,'wh']],t=>P(t,3.5,.8))}

function TABLA(t,cols,rows,x,y,cw,rh,t0,col){const a=P(t,t0,.4);if(a<=0)return;const w=cols.length*cw;RR(x,y,w,rh,14,col,{a});cols.forEach((c,j)=>T(c,x+cw*j+cw/2,y+rh/2,34,'#fff',{a,w:800}));
 rows.forEach((r,i)=>{const b=P(t,r.t,.4);if(b<=0)return;const yy=y+rh*(i+1);RR(x,yy+6,w,rh-8,14,r.ok?'#E6F4EE':'#fff',{a:b,st:r.ok?GR:'rgba(27,35,64,.12)',lw:r.ok?4:2});r.v.forEach((v,j)=>T(String(v),x+cw*j+cw/2,yy+rh/2+2,36,j===r.v.length-1?(r.ok?GR:OR):INK,{a:b,w:j===r.v.length-1?800:600}));if(r.note)T(r.note,x+w+24,yy+rh/2,30,r.ok?GR:MUT,{a:b,al:'left',w:700})})}
function COUNT(t,t0,x,y,n=5){const e=t-t0;if(e<0)return;const left=Math.max(0,n-e),fr=left/n;g.save();g.lineWidth=14;g.strokeStyle='rgba(124,58,237,.18)';g.beginPath();g.arc(x,y,70,0,7);g.stroke();g.strokeStyle=PU;g.lineCap='round';g.beginPath();g.arc(x,y,70,-Math.PI/2,-Math.PI/2+fr*Math.PI*2);g.stroke();g.restore();T(left>0?String(Math.ceil(left)):'¡Ya!',x,y,left>0?64:40,PU,{w:800})}
