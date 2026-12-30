// Clase 0.1 · Antecesor, sucesor y consecutivos (incluye pares e impares consecutivos) · versión 2
// ---- piezas propias de esta clase ----
function HUD(t,t0,lvl,p){// pantalla de videojuego: nivel actual y barra de experiencia
 const a=P(t,t0,.5);if(a<=0)return;const x=830,y=190,w=920,h=400;
 RR(x,y+(1-a)*40,w,h,36,'#141A33',{a});RR(x+14,y+14+(1-a)*40,w-28,h-28,26,null,{a,st:'#3D4A86',lw:3});
 g.save();g.globalAlpha*=a;
 T('🎮  MI JUEGO FAVORITO',x+w/2,y+62,30,'#9FB0FF',{w:800});
 const cur=p<1?lvl:lvl+1,k=1+.25*Math.sin(Math.PI*cl((p-.75)*4));
 T('NIVEL',x+w/2,y+140,38,'#C9D2FF',{w:700});T(String(cur),x+w/2,y+222,110,'#fff',{w:800,k});
 RR(x+120,y+300,w-240,30,15,'#2A335E');RR(x+120,y+300,(w-240)*cl(p),30,15,'#3BD6A6');T('XP',x+90,y+315,24,'#9FB0FF',{w:800});
 g.restore()}
function ODO(t,t0,from,to,x,y,lab){// contador que gira como odómetro
 const a=P(t,t0,.4);if(a<=0)return;const s1=String(from).padStart(5,'0'),s2=String(to).padStart(5,'0'),p=P(t,t0+1.2,1,io);const bw=120,bh=160,x0=x-(5*bw+4*14)/2;
 RR(x0-40,y-120,5*bw+4*14+80,bh+170,30,'#fff',{a,st:'rgba(27,35,64,.15)',lw:3});T(lab,x,y-78,32,MUT,{a,w:700});
 for(let i=0;i<5;i++){const bx=x0+i*(bw+14);RR(bx,y-20,bw,bh,18,INK,{a});g.save();g.beginPath();g.rect(bx,y-20,bw,bh);g.clip();g.globalAlpha*=a;
  const ch=s1[i]!==s2[i],dy=ch?p*bh*(to>from?-1:1):0;T(s1[i],bx+bw/2,y-20+bh/2+dy,96,'#fff',{w:800});if(ch)T(s2[i],bx+bw/2,y-20+bh/2+dy+(to>from?bh:-bh),96,YE,{w:800});g.restore()}}
function SEAT(x,y,n,on,a,col){RR(x-46,y-64,92,70,18,on?col:'#D9DCE6',{a});RR(x-54,y+2,108,34,12,on?col:'#C4C8D6',{a});RR(x-50,y+36,12,30,4,'#9AA0B5',{a});RR(x+38,y+36,12,30,4,'#9AA0B5',{a});T(String(n),x,y-28,34,on?'#fff':INK,{a,w:800})}
function HOUSE(x,y,n,col,a,hl){if(a<=0)return;g.save();g.globalAlpha*=a;g.fillStyle=hl?col:'#fff';g.strokeStyle=col;g.lineWidth=4;g.beginPath();g.moveTo(x-60,y-60);g.lineTo(x,y-112);g.lineTo(x+60,y-60);g.closePath();g.fill();g.stroke();g.beginPath();g.rect(x-50,y-60,100,86);g.fill();g.stroke();RR(x-14,y-4,28,30,4,hl?'#fff':col,{a:.9});g.restore();T(String(n),x,y-34,34,hl?'#fff':col,{a,w:800})}
function TABLA(t,cols,rows,x,y,cw,rh,t0,col){const a=P(t,t0,.4);if(a<=0)return;const w=cols.length*cw;RR(x,y,w,rh,14,col,{a});cols.forEach((c,j)=>T(c,x+cw*j+cw/2,y+rh/2,34,'#fff',{a,w:800}));
 rows.forEach((r,i)=>{const b=P(t,r.t,.4);if(b<=0)return;const yy=y+rh*(i+1);RR(x,yy+6,w,rh-8,14,r.ok?'#E6F4EE':'#fff',{a:b,st:r.ok?GR:'rgba(27,35,64,.12)',lw:r.ok?4:2});r.v.forEach((v,j)=>T(String(v),x+cw*j+cw/2,yy+rh/2+2,36,j===r.v.length-1?(r.ok?GR:OR):INK,{a:b,w:j===r.v.length-1?800:600}));if(r.note)T(r.note,x+w+24,yy+rh/2,30,r.ok?GR:MUT,{a:b,al:'left',w:700})})}
function COUNT(t,t0,x,y,n=5){const e=t-t0;if(e<0)return;const left=Math.max(0,n-e),fr=left/n;g.save();g.lineWidth=14;g.strokeStyle='rgba(124,58,237,.18)';g.beginPath();g.arc(x,y,70,0,7);g.stroke();g.strokeStyle=PU;g.lineCap='round';g.beginPath();g.arc(x,y,70,-Math.PI/2,-Math.PI/2+fr*Math.PI*2);g.stroke();g.restore();T(left>0?String(Math.ceil(left)):'¡Ya!',x,y,left>0?64:40,PU,{w:800})}

// ---- guion ----
PORTADA('0.1','Antecesor, sucesor y consecutivos','Con pares e impares consecutivos',OR);

// 1. Gancho: el nivel del videojuego
const Q1=seq(.6,['Imagina que vas en el *nivel 14* de tu juego favorito. ¿Qué nivel jugaste justo antes?','El *13*. Ese es el *antecesor* de 14: el número que viene justo antes.','Y cuando la barra de experiencia se llena… ¡subes al *15*! Ese es el *sucesor*: el que viene justo después.']);
add(0,Q1,t=>{CHIP('¿En qué nivel vas?',PU,t);HUD(t,.8,14,P(t,Q1[2][0]+2.2,1.6,u=>u));
 const a=P(t,Q1[1][0]+.6,.5);if(a>0){RR(830,640,280,120,24,'#E7EFFD',{a});T('antecesor',970,675,30,BL,{a,w:700});T('13',970,722,48,BL,{a,w:800})}
 RR(1180,640,220,120,24,'#141A33',{a:P(t,1,.5)});T('ahora',1290,675,30,'#9FB0FF',{a:P(t,1,.5),w:700});T('14',1290,722,48,'#fff',{a:P(t,1,.5),w:800});
 const b=P(t,Q1[2][0]+4,.5);if(b>0){RR(1470,640,280,120,24,'#FDE7DD',{a:b});T('sucesor',1610,675,30,OR,{a:b,w:700});T('15',1610,722,48,OR,{a:b,w:800})}
 EQ('13   ←   *14*   →   15',BX,880,58,t,Q1[2][0]+5,INK,PU);CONFETTI(t,Q1[2][0]+3.8,1290,400)},[[1,'pop'],[Q1[1][0]+.6,'t'],[Q1[2][0]+3.8,'ok'],[Q1[2][0]+5,'wh']],t=>P(t,Q1[1][0],.8),PU);

// 2. Definiciones en la recta
const Q2=seq(.6,['Llevemos la idea a la *recta numérica*. Los naturales son 1, 2, 3, 4… y van ordenados de izquierda a derecha.','*Sucesor*: das un paso a la derecha, o sea, sumas 1. El sucesor de n es *n + 1*.','*Antecesor*: das un paso a la izquierda, o sea, restas 1. El antecesor de n es *n − 1*.','¡Ojo! El *1 no tiene antecesor* en los naturales: a su izquierda no hay ninguno.']);
add(0,Q2,t=>{CHIP('Sucesor y antecesor',OR,t);const X=NL(420,1,12,t,1);for(let v=1;v<=12;v++)MARK(X,420,v,INK,t,1.6+v*.12,22);
 HOP(X,420,7,8,t,Q2[1][0]+1,OR,'+1',80,.7);MARK(X,420,8,OR,t,Q2[1][0]+1.7,30);HOP(X,420,7,6,t,Q2[2][0]+1,BL,'−1',80,.7);MARK(X,420,6,BL,t,Q2[2][0]+1.7,30);MARK(X,420,7,PU,t,Q2[1][0]+.2,30);
 if(CARD(800,560,470,200,t,Q2[1][0]+2.4,'#FDE7DD')){T('sucesor de n',1035,615,36,OR,{w:700});T('n + 1',1035,695,64,OR,{w:800})}
 if(CARD(1310,560,470,200,t,Q2[2][0]+2.4,'#E7EFFD')){T('antecesor de n',1545,615,36,BL,{w:700});T('n − 1',1545,695,64,BL,{w:800})}
 const q=P(t,Q2[3][0]+.4,.5);if(q>0){RR(800,810,980,110,26,'#FDE2E2',{a:q});RICH('El *1* no tiene antecesor en ℕ   (si n > 1, existe n − 1)',BX,865,36,INK,RE,{a:q});const x1=X(1);CI(x1,420,40,null,{st:RE,lw:6,a:q})}},
 [[1,'wh'],[Q2[1][0]+1,'t'],[Q2[2][0]+1,'t'],[Q2[1][0]+2.4,'pop'],[Q2[2][0]+2.4,'pop'],[Q2[3][0]+.4,'no']],t=>P(t,Q2[1][0],.8),OR);

// 3. Tres formas de hallar el sucesor de 9.999
const Q3=seq(.6,['Tu video tiene *9.999* visualizaciones. ¿Cuál es el número que viene después? Veamos *tres formas*.','*Forma 1, la recta:* desde 9.999 das un paso a la derecha y llegas a 10.000.','*Forma 2, el contador:* como un odómetro, los 9 giran a 0 y la cifra de la izquierda sube. ¡10.000!','*Forma 3, la fórmula:* n + 1 = 9.999 + 1 = *10.000*. Las tres formas dan lo mismo.']);
add(0,Q3,t=>{CHIP('👁  9.999 visualizaciones',RE,t);
 const a=P(t,Q3[1][0]+.3,.5);if(a>0){const X=v=>L(860,1720,(v-9996)/5);LN(830,300,L(830,1750,a),300,INK,5);for(let v=9996;v<=10001;v++){LN(X(v),286,X(v),314,INK,4,{a});T(v.toLocaleString('es-CL'),X(v),350,26,INK,{a,w:600})}HOP(X,300,9999,10000,t,Q3[1][0]+1.4,OR,'+1',70,.7);T('Forma 1',780,250,28,OR,{a,al:'left',w:800})}
 if(t>Q3[2][0]){ODO(t,Q3[2][0]+.2,9999,10000,BX,560,'Forma 2 · contador');}
 const b=P(t,Q3[3][0]+.4,.5);if(b>0){RR(820,800,940,120,26,'#FDE7DD',{a:b});RICH('Forma 3:  n + 1 = 9.999 + 1 = *10.000*',BX,860,42,INK,OR,{a:b})}},
 [[Q3[1][0]+1.4,'t'],[Q3[2][0]+1.4,'wh'],[Q3[3][0]+.4,'ok']],t=>P(t,Q3[1][0],.8),RE);

// 4. Consecutivos: entradas para un concierto
const Q4=seq(.6,['Compraste *tres entradas* para un concierto con tus amigos y quedaron juntas: asientos 14, 15 y 16.','Son *números consecutivos*: van uno tras otro, sin saltarse ninguno. Entre uno y el siguiente la diferencia es *1*.','Si el primero es n, los otros son *n + 1* y *n + 2*. También sirve centrar en el del medio: *n − 1, n, n + 1*.']);
add(0,Q4,t=>{CHIP('🎤  Asientos para el concierto',GR,t);RR(830,165,920,56,28,'#1B2340',{a:P(t,.6,.5)});T('ESCENARIO',BX,193,28,'#fff',{a:P(t,.6,.5),w:800});
 for(let i=0;i<8;i++){const n=11+i,on=n>=14&&n<=16&&t>1.6;SEAT(880+i*117,400,n,on,P(t,.8+i*.08,.4),GR)}
 for(let k=0;k<2;k++)HOP(v=>880+(v-11)*117,320,14+k,15+k,t,Q4[1][0]+1+k*.6,GR,'',40,.5);
 const p=P(t,Q4[2][0]+.8,.5);if(p>0){['n','n + 1','n + 2'].forEach((s,i)=>{const x=1000+i*290;RR(x-125,560,250,96,24,'#E6F4EE',{a:p});T(s,x,608,46,GR,{a:p,w:800})})}
 const q=P(t,Q4[2][0]+4,.5);if(q>0){['n − 1','n','n + 1'].forEach((s,i)=>{const x=1000+i*290;RR(x-125,700,250,96,24,'#FFF3C4',{a:q});T(s,x,748,46,'#8A6A00',{a:q,w:800})});T('centrado en el del medio',BX,850,30,MUT,{a:q,w:600})}},
 [[1.6,'pop'],[Q4[1][0]+1,'t'],[Q4[1][0]+1.6,'t'],[Q4[2][0]+.8,'pop'],[Q4[2][0]+4,'pop']],t=>P(t,Q4[1][0],.8),GR);

// 5. Pares e impares consecutivos: la numeración de una calle
const Q5=seq(.6,['En muchas calles, un lado tiene los números *pares* y el otro los *impares*. Mira cómo saltan de 2 en 2.','*Pares consecutivos*: 2, 4, 6, 8… En general *2n* y *2n + 2*. La diferencia ahora es *2*.','*Impares consecutivos*: 1, 3, 5, 7… En general *2n + 1* y *2n + 3*. También saltan de 2 en 2.','Y en los consecutivos comunes, como 14, 15, 16, los pares y los impares se *alternan*: par, impar, par.']);
add(0,Q5,t=>{CHIP('🏠  Los números de una calle',BL,t);const a=P(t,.6,.5);RR(780,460,1020,90,0,'#BFC4D2',{a});for(let i=0;i<10;i++)RR(800+i*104,500,56,10,4,'#fff',{a});
 [2,4,6,8,10].forEach((n,i)=>HOUSE(880+i*200,420,n,BL,P(t,1.2+i*.15,.4),t>Q5[1][0]+1.2));
 [1,3,5,7,9].forEach((n,i)=>HOUSE(880+i*200,690,n,OR,P(t,2+i*.15,.4),t>Q5[2][0]+1.2));
 for(let k=0;k<4;k++){HOP(v=>880+(v/2-1)*200,250,2+2*k,4+2*k,t,Q5[1][0]+1.6+k*.3,BL,k?'':'+2',40,.4)}
 const b=P(t,Q5[1][0]+3,.5);if(b>0)RICH('pares:  *2n,  2n + 2*',1180,760+60,38,INK,BL,{a:b});
 const c=P(t,Q5[2][0]+3,.5);if(c>0)RICH('impares:  *2n + 1,  2n + 3*',1180,880,38,INK,OR,{a:c});
 const d=P(t,Q5[3][0]+1,.5);if(d>0){RR(1440,780,330,140,24,'#fff',{a:d,st:PU,lw:4});RICH('*14*  15  *16*',1605,830,40,OR,BL,{a:d});T('par · impar · par',1605,880,26,PU,{a:d,w:700})}},
 [[1.2,'pop'],[2,'pop'],[Q5[1][0]+1.6,'t'],[Q5[1][0]+2.2,'t'],[Q5[2][0]+3,'pop'],[Q5[3][0]+1,'wh']],t=>P(t,Q5[1][0],.8),BL);

// 6. Pausa y piensa
const Q6=seq(.6,['*Pausa y piensa:* ¿la suma de dos números consecutivos puede dar un número *par*? Tienes 5 segundos.','Probemos: 7 + 8 = 15, 20 + 21 = 41… ¡siempre impar! ¿Por qué?','Porque n + (n + 1) = *2n + 1*, y eso es un impar. Uno es par y el otro impar: *nunca* da par.']);
add(0,Q6,t=>{CHIP('Pausa y piensa',PU,t);if(CARD(800,170,980,170,t,.6,'#F1EAFE')){RICH('¿n + (n + 1) puede ser *par*?',BX,255,48,INK,PU)}
 if(t<Q6[1][0]+.5)COUNT(t,Q6[0][0]+4,BX,520,5);
 EQ('7 + 8 = *15*',BX-250,440,48,t,Q6[1][0]+.6);EQ('20 + 21 = *41*',BX+250,440,48,t,Q6[1][0]+1.6);
 const p=P(t,Q6[2][0]+.6,.5);if(p>0){RR(820,580,940,300,30,'#fff',{a:p,st:PU,lw:4});RICH('n + (n + 1)',BX,650,46,INK,PU,{a:p});RICH('= 2n + 1',BX,730,46,INK,PU,{a:P(t,Q6[2][0]+1.6,.5)});RICH('= *impar*  ✓',BX,810,46,INK,PU,{a:P(t,Q6[2][0]+2.6,.5)})}},
 [[.6,'pop'],[Q6[1][0]+.6,'t'],[Q6[1][0]+1.6,'t'],[Q6[2][0]+2.6,'ok']],t=>P(t,Q6[1][0],.8),PU);

// 7. Problema: tres consecutivos suman 48 · forma 1 con tabla
const Q7=seq(.6,['Problema: *tres números consecutivos* suman *48*. ¿Cuáles son? Lo resolveremos de *tres formas*.','*Forma 1, tabla de tanteo:* probamos un primer número y sumamos. Con 10, 11, 12 la suma es 33: muy poco.','Con 14, 15, 16 suma 45. Fíjate: cada vez que subes el primero en 1, la suma sube *3*. Falta 3…','…así que subimos uno más: *15 + 16 + 17 = 48*. ¡Lo encontramos!']);
add(0,Q7,t=>{CHIP('Problema · Forma 1: tabla',OR,t);EQ('n + (n + 1) + (n + 2) = *48*',BX,200,48,t,.8);
 TABLA(t,['n','n + 1','n + 2','suma'],[{v:[10,11,12,33],t:Q7[1][0]+2.2,note:'muy poco'},{v:[14,15,16,45],t:Q7[2][0]+.4,note:'falta 3'},{v:[15,16,17,48],t:Q7[3][0]+1,ok:1,note:'✓'}],860,300,190,110,Q7[1][0]+.6,OR);
 const q=P(t,Q7[2][0]+3.2,.5);if(q>0){RR(860,790,760,80,20,'#FFF3C4',{a:q});RICH('+1 al primero  ⇒  *+3* a la suma',1240,830,34,INK,'#8A6A00',{a:q})}
 CONFETTI(t,Q7[3][0]+1.2,1240,600)},
 [[.8,'pop'],[Q7[1][0]+2.2,'t'],[Q7[2][0]+.4,'t'],[Q7[2][0]+3.2,'wh'],[Q7[3][0]+1,'ok']],t=>P(t,Q7[1][0],.8),OR);

// 8. Formas 2 y 3: el del medio y la ecuación
const Q8=seq(.6,['*Forma 2, el del medio:* en tres consecutivos, el del medio es el *promedio*. Lo que le sobra a uno le falta al otro.','Entonces el del medio es 48 ÷ 3 = *16*, y los números son *15, 16 y 17*.','*Forma 3, ecuación:* n + (n + 1) + (n + 2) = 48. Juntamos: 3n + 3 = 48. Restamos 3: 3n = 45. Dividimos: *n = 15*.','Tres caminos, una sola respuesta: *15, 16 y 17*. Elige el que te acomode más.']);
add(0,Q8,t=>{CHIP('Formas 2 y 3',OR,t);
 if(CARD(790,170,470,700,t,.6,'#FFF8EC')){T('Forma 2 · el del medio',1025,215,30,OR,{w:800});const hs=[15,16,17],p=P(t,Q8[0][0]+4,1.2,io),HH=h=>140+(h-14)*90;hs.forEach((h,i)=>{const hh=L(HH(h),HH(16),p),x=890+i*135;RR(x-45,640-hh,90,hh,12,OR,{a:.85});T(String(h),x,610-hh+60,34,'#fff',{w:800})});const q=P(t,Q8[0][0]+5.2,.4);LN(840,640-HH(16),1210,640-HH(16),PU,4,{a:q,dash:[14,10]});T('todos quedan en 16',1025,670,26,PU,{a:q,w:800});
  EQ('48 ÷ 3 = *16*',1025,738,42,t,Q8[1][0]+.5);EQ('*15, 16, 17*',1025,812,40,t,Q8[1][0]+2.5)}
 if(CARD(1310,170,480,700,t,Q8[2][0],'#F1EAFE')){T('Forma 3 · ecuación',1550,215,30,PU,{w:800});[['n + (n+1) + (n+2) = 48',.8],['3n + 3 = 48',3.2],['3n = 45',5.4],['*n = 15*',7.4]].forEach(([s,d],i)=>EQ(s,1550,320+i*110,38,t,Q8[2][0]+d,INK,PU));EQ('→ *15, 16, 17*',1550,780,40,t,Q8[2][0]+8.6,INK,PU)}
 CONFETTI(t,Q8[3][0]+.8,1290,500)},
 [[Q8[0][0]+4,'wh'],[Q8[1][0]+.5,'t'],[Q8[2][0]+3.2,'t'],[Q8[2][0]+5.4,'t'],[Q8[2][0]+7.4,'pop'],[Q8[3][0]+.8,'ok']],t=>P(t,Q8[0][0],.8),OR);

// 9. Problema con pares consecutivos
const Q9=seq(.6,['Ahora con pares: dos casas *vecinas* del mismo lado de la calle suman *86*. ¿Qué números tienen?','Son *pares consecutivos*. *Forma 1:* la mitad es 86 ÷ 2 = 43, y los pares vecinos de 43 son *42 y 44*.','*Forma 2, ecuación:* 2n + (2n + 2) = 86. Entonces 4n + 2 = 86, 4n = 84 y *n = 21*. Los números: 42 y 44.','Comprobamos: 42 + 44 = *86* ✓. ¡Las dos formas coinciden!','¿Y dos *impares* consecutivos que sumen 86? 4n + 4 = 86 da n = 20,5, que no es natural: *no existen*.']);
add(0,Q9,t=>{CHIP('🏠  Casas vecinas que suman 86',BL,t);const a=P(t,.6,.5);RR(780,350,1020,50,0,'#BFC4D2',{a});const rv=t>Q9[1][0]+4;HOUSE(1150,330,rv?42:'?',BL,P(t,1,.4),rv);HOUSE(1430,330,rv?44:'?',BL,P(t,1.2,.4),rv);T('+',1290,290,48,BL,{a:P(t,1.4,.4),w:800});T('= 86',1290,200,40,INK,{a:P(t,1.6,.4),w:800});
 if(CARD(790,460,480,400,t,Q9[1][0]+.8,'#E7EFFD')){T('Forma 1 · la mitad',1030,505,30,BL,{w:800});EQ('86 ÷ 2 = 43',1030,600,40,t,Q9[1][0]+2);EQ('pares vecinos de 43',1030,690,30,t,Q9[1][0]+3,MUT);EQ('*42  y  44*',1030,780,44,t,Q9[1][0]+4,INK,BL)}
 if(CARD(1310,460,480,400,t,Q9[2][0]+.4,'#F1EAFE')){T('Forma 2 · ecuación',1550,505,30,PU,{w:800});[['2n + (2n + 2) = 86',1.2],['4n + 2 = 86',3.4],['4n = 84',4.8],['*n = 21*  →  42 y 44',6.4]].forEach(([s,d],i)=>EQ(s,1550,590+i*72,34,t,Q9[2][0]+d,INK,PU))}
 EQ('42 + 44 = *86*  ✓',BX,925,44,t,Q9[3][0]+.8,INK,GR);CONFETTI(t,Q9[3][0]+.8,1290,600);const z=P(t,Q9[4][0]+.6,.5);if(z>0){g.save();g.globalAlpha*=z;g.fillStyle='rgba(247,244,236,.94)';g.fillRect(780,440,1020,450);g.restore();RR(820,470,940,380,30,'#FFF3C4',{a:z,st:'#C9A400',lw:4});T('¿Y si fueran impares consecutivos?',BX,530,34,'#8A6A00',{a:z,w:800});EQ('(2n + 1) + (2n + 3) = 86',BX,620,40,t,Q9[4][0]+1.4);EQ('4n + 4 = 86   →   4n = 82',BX,700,40,t,Q9[4][0]+2.6);EQ('n = 20,5   →   *no es natural*',BX,790,40,t,Q9[4][0]+3.8,INK,RE)}},
 [[Q9[1][0]+2,'t'],[Q9[1][0]+4,'pop'],[Q9[2][0]+3.4,'t'],[Q9[2][0]+6.4,'pop'],[Q9[3][0]+.8,'ok'],[Q9[4][0]+.6,'wh'],[Q9[4][0]+3.8,'no']],t=>P(t,Q9[0][0]+1,.8),BL);

// 10. Cierre matemático
const QC=seq(.6,['Cierre matemático. Para todo número natural *n*:','Su *sucesor* es n + 1. Su *antecesor* es n − 1, siempre que n > 1: el 1 no tiene antecesor.','*Consecutivos*: n, n + 1, n + 2, con diferencia 1. *Pares consecutivos*: 2n y 2n + 2. *Impares*: 2n + 1 y 2n + 3, con diferencia 2.','Y para resolver: tabla, el del medio o ecuación. Como decía yo: *todo es número*. ¡Nos vemos en la clase 0.2!']);
add(0,QC,t=>{RESUMEN(t,'Cierre: antecesor, sucesor y consecutivos',['Sucesor de n:  *n + 1*      Antecesor:  *n − 1*  (n > 1)','Consecutivos:  *n,  n + 1,  n + 2*   (diferencia 1)','Pares consecutivos:  *2n,  2n + 2*   (diferencia 2)','Impares consecutivos:  *2n + 1,  2n + 3*','Dos consecutivos suman siempre *impar*:  2n + 1','★ Tres consecutivos que suman 48:  *15, 16, 17*'],OR);CONFETTI(t,QC[3][0]+5.5,1290,450)},
 [[.8,'pop'],[1.9,'pop'],[3,'pop'],[4.1,'pop'],[5.2,'pop'],[6.3,'pop'],[QC[3][0]+5.5,'fin']],t=>P(t,.5,.8),OR);
