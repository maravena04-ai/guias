// Clase 0.4 · Primos y compuestos · versión 2
// ---- piezas propias ----
const esP=n=>{if(n<2)return false;for(let d=2;d*d<=n;d++)if(n%d==0)return false;return true};
const ndiv=n=>{let c=0;for(let d=1;d<=n;d++)if(n%d==0)c++;return c};
function PUNTOS(f,c,x,y,s,t,t0,col){for(let i=0;i<f;i++)for(let j=0;j<c;j++){const p=bk(P(t,t0+(i*c+j)*.03,.3,u=>u));if(p>0)CI(x+j*s,y+i*s,s*.36*p,col)}}
function CRIBA(t,t0,x0,y0){// tabla 1..50 y criba de Eratóstenes
 const tach=n=>{if(n===1)return t0+1.2;for(const [p,tt] of [[2,2.6],[3,5.2],[5,7.6],[7,9.6]])if(n!==p&&n%p===0)return t0+tt+(n/p)*.05;return 1e9};
 for(let n=1;n<=50;n++){const i=n-1,x=x0+(i%10)*100,y=y0+Math.floor(i/10)*100;const a=P(t,t0+i*.012,.3);if(a<=0)continue;const tc=tach(n),off=t>tc;const prim=esP(n)&&t>t0+11.5;
  RR(x,y,86,86,18,prim?'#FFE9DF':off?'#EEF0F4':'#fff',{a,st:prim?OR:'rgba(27,35,64,.15)',lw:prim?4:2});T(String(n),x+43,y+43,34,off?'#B5BACB':prim?OR:INK,{a,w:prim?800:600});
  if(off){const q=bk(P(t,tc,.3,u=>u));CI(x+76,y+10,13*q,'#9AA0B5');g.save();g.strokeStyle='#fff';g.lineWidth=3;g.lineCap='round';g.beginPath();g.moveTo(x+71,y+5);g.lineTo(x+81,y+15);g.moveTo(x+81,y+5);g.lineTo(x+71,y+15);g.globalAlpha*=q;g.stroke();g.restore()}}}
function NODO(s,x,y,t,t0,pr){const p=bk(P(t,t0,.4,u=>u));if(p<=0)return;CI(x,y,42*p,pr?OR:'#fff',{st:pr?OR:INK,lw:4});T(s,x,y,34*p,pr?'#fff':INK,{w:800})}
function RAMA(a,b,t,t0){const p=P(t,t0,.4);if(p<=0)return;g.save();g.strokeStyle=MUT;g.lineWidth=4;g.beginPath();g.moveTo(a[0],a[1]+42);g.lineTo(L(a[0],b[0],p),L(a[1]+42,b[1]-42,p));g.stroke();g.restore()}
function ARBOL(N,t,t0){N.forEach(([s,x,y,d,par])=>{if(par)RAMA(par,[x,y],t,t0+d)});N.forEach(([s,x,y,d])=>NODO(s,x,y,t,t0+d,esP(+s)))}

// ---- guion ----
PORTADA('0.4','Primos y compuestos','Los ladrillos de los números',PU);

// 1. Gancho: armar equipos
const Q1=seq(.6,['Para un torneo quieres armar *equipos iguales*. Con *12 jugadores* hay muchas opciones: 2 equipos de 6, 3 de 4, 4 de 3…','Pero con *13 jugadores*… ¡no hay cómo! Solo 1 equipo de 13, o 13 “equipos” de 1. El 13 es un número *primo*.','Un número es *primo* cuando tiene exactamente *dos divisores*: el 1 y él mismo.']);
add(0,Q1,t=>{CHIP('Equipos para el torneo',PU,t);T('12',830,230,56,BL,{a:P(t,Q1[0][0]+2,.4),w:800});
 PUNTOS(2,6,920,200,56,t,Q1[0][0]+2.4,BL);T('2 × 6',1280,230,30,BL,{a:P(t,Q1[0][0]+3,.4),w:800,al:'left'});PUNTOS(3,4,1440,172,56,t,Q1[0][0]+3.8,BL);T('3 × 4',1680,230,30,BL,{a:P(t,Q1[0][0]+4.4,.4),w:800,al:'left'});
 T('13',830,470,56,PU,{a:P(t,Q1[1][0]+.6,.4),w:800});PUNTOS(1,13,920,470,64,t,Q1[1][0]+1,PU);T('solo 1 × 13',1290,540,32,PU,{a:P(t,Q1[1][0]+4,.4),w:800});
 const q=P(t,Q1[2][0]+.6,.5);if(q>0){RR(820,640,940,150,28,'#F1EAFE',{a:q});RICH('*primo*:  exactamente 2 divisores',BX,695,44,INK,PU,{a:q});RICH('D(13) = { 1, 13 }',BX,750,34,MUT,PU,{a:q})}},
 [[Q1[0][0]+2.4,'wh'],[Q1[0][0]+3.8,'wh'],[Q1[1][0]+1,'wh'],[Q1[1][0]+4,'no'],[Q1[2][0]+.6,'pop']],t=>P(t,Q1[0][0]+2,.8),PU);

// 2. Primos, compuestos y el 1
const Q2=seq(.6,['Contemos los divisores de los números del 1 al 12. Los que tienen *2* son primos, en naranjo.','Los que tienen *más de 2* son *compuestos*, como 4, 6 u 8: se pueden armar en rectángulos de varias formas.','¿Y el *1*? Tiene un solo divisor: *no es primo ni compuesto*. Y el 2 es el *único primo par*.']);
add(0,Q2,t=>{CHIP('¿Cuántos divisores tiene?',PU,t);
 for(let n=1;n<=12;n++){const i=n-1,x=850+(i%6)*155,y=240+Math.floor(i/6)*210,a=P(t,Q2[0][0]+2+i*.25,.4);if(a<=0)continue;const k=ndiv(n),pr=k===2;
  const col=n===1?RE:pr?OR:BL;RR(x-62,y-70,124,150,24,n===1?'#FDE2E2':pr?'#FFE9DF':'#E7EFFD',{a,st:col,lw:3});T(String(n),x,y-22,48,col,{a,w:800});T(k+(k===1?' div.':' div.'),x,y+40,24,col,{a,w:700})}
 const q=P(t,Q2[1][0]+.8,.5);if(q>0){[['primo',OR,'#FFE9DF'],['compuesto',BL,'#E7EFFD'],['ninguno (el 1)',RE,'#FDE2E2']].forEach(([s,c,b],i)=>{const x=830+i*320;RR(x,700,290,70,20,b,{a:q});T(s,x+145,735,30,c,{a:q,w:800})})}
 const z=P(t,Q2[2][0]+4.6,.5);if(z>0){RR(900,820,780,90,24,'#FFF3C4',{a:z});RICH('El *2* es el único primo par',BX,865,38,INK,'#8A6A00',{a:z})}},
 [[Q2[0][0]+2,'t'],[Q2[0][0]+3,'t'],[Q2[0][0]+4,'t'],[Q2[1][0]+.8,'pop'],[Q2[2][0]+.6,'no'],[Q2[2][0]+4.6,'wh']],t=>P(t,Q2[0][0]+1,.8),PU);

// 3. Criba de Eratóstenes
const Q3=seq(.6,['Hace 2.200 años, mi colega *Eratóstenes* inventó una “criba” para encontrar primos. ¡Sigue funcionando!','Tachamos el 1. Después tachamos los múltiplos de 2 (sin el 2), luego los de 3, los de 5 y los de 7.','Los que *sobreviven* son los primos hasta 50: 2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43 y 47. ¡Son 15!']);
add(0,Q3,t=>{CHIP('Criba de Eratóstenes',PU,t);CRIBA(t,Q3[1][0]-1,810,170)},
 [[Q3[1][0]+.2,'no'],[Q3[1][0]+1.6,'wh'],[Q3[1][0]+4.2,'wh'],[Q3[1][0]+6.6,'wh'],[Q3[1][0]+8.6,'wh'],[Q3[2][0]+.8,'ok']],t=>P(t,Q3[0][0]+1,.8),PU);

// 4. ¿Es primo 91? Tres formas
const Q4=seq(.6,['¿*91* es primo? Parece que sí… Veamos *tres formas* de averiguarlo.','*Forma 1, criterios:* no es par, sus cifras suman 10 (no es múltiplo de 3) y no termina en 0 ni 5. Todavía no sabemos.','*Forma 2, probar con primos:* 91 ÷ 7 = *13* exacto. ¡91 es compuesto! Basta probar primos hasta la raíz: √91 ≈ 9,5.','*Forma 3, rectángulo:* 91 puntos se ordenan en 7 filas de 13. Si hay rectángulo, es compuesto: 91 = 7 · 13.']);
add(0,Q4,t=>{CHIP('¿91 es primo?',OR,t);
 if(CARD(790,170,480,330,t,Q4[1][0]+.4,'#FFF8EC')){T('Forma 1 · criterios',1030,215,28,OR,{w:800});[['÷ 2','no (impar)'],['÷ 3','no (9 + 1 = 10)'],['÷ 5','no']].forEach(([a,b],i)=>{const q=P(t,Q4[1][0]+1.4+i*1.2,.4);T(a,860,300+i*64,32,INK,{a:q,w:800,al:'left'});T(b,950,300+i*64,30,MUT,{a:q,w:600,al:'left'})});EQ('¿?',1030,470,32,t,Q4[1][0]+5,MUT)}
 if(CARD(1310,170,480,330,t,Q4[2][0]+.4,'#E6F4EE')){T('Forma 2 · probar primos',1550,215,28,GR,{w:800});EQ('√91 ≈ 9,5:  2, 3, 5, 7',1550,295,30,t,Q4[2][0]+5,MUT);EQ('91 ÷ 7 = *13*',1550,375,42,t,Q4[2][0]+2.2,INK,GR);EQ('→ *compuesto*',1550,450,36,t,Q4[2][0]+3.4,INK,GR)}
 const a=P(t,Q4[3][0]+.4,.4);if(a>0){T('Forma 3 · rectángulo',1290,555,28,PU,{a,w:800});PUNTOS(7,13,900,600,34,t,Q4[3][0]+.8,PU);T('7 × 13 = 91',1390,705,40,PU,{a:P(t,Q4[3][0]+4,.4),w:800,al:'left'})}},
 [[Q4[1][0]+1.4,'no'],[Q4[1][0]+2.6,'no'],[Q4[1][0]+3.8,'no'],[Q4[2][0]+2.2,'pop'],[Q4[2][0]+3.4,'ok'],[Q4[3][0]+.8,'wh']],t=>P(t,Q4[0][0]+1,.8),OR);

// 5. Descomponer 60: árbol y tabla
const Q5=seq(.6,['Todo número compuesto se puede escribir como *producto de primos*. Descompongamos *60* de dos formas.','*Forma 1, árbol:* 60 = 6 · 10, luego 6 = 2 · 3 y 10 = 2 · 5. Las hojas naranjas son primos.','*Forma 2, tabla:* dividimos por el primo más pequeño posible: 60 ÷ 2 = 30, 30 ÷ 2 = 15, 15 ÷ 3 = 5, 5 ÷ 5 = 1.','Las dos formas dan lo mismo: *60 = 2² · 3 · 5*. ¡Esta tabla la usaremos en la próxima clase para el mcm y el mcd!']);
add(0,Q5,t=>{CHIP('Descomponer 60',OR,t);
 if(t>Q5[1][0]){const t0=Q5[1][0]+.4;T('Forma 1 · árbol',1020,175,28,OR,{a:P(t,t0,.4),w:800});
  ARBOL([['60',1020,250,0,null],['6',900,380,1.2,[1020,250]],['10',1140,380,1.2,[1020,250]],['2',840,510,2.6,[900,380]],['3',960,510,2.6,[900,380]],['2',1080,510,3.6,[1140,380]],['5',1200,510,3.6,[1140,380]]],t,t0)}
 if(t>Q5[2][0]){const t0=Q5[2][0]+.4,a=P(t,t0,.4);T('Forma 2 · tabla',1560,175,28,OR,{a,w:800});LN(1560,220,1560,L(220,580,a),INK,4);
  [['60','2'],['30','2'],['15','3'],['5','5'],['1','']].forEach(([n,p],i)=>{const q=P(t,t0+.6+i*1.1,.4);T(n,1535,250+i*72,40,INK,{a:q,w:700,al:'right'});if(p)T(p,1590,250+i*72,40,OR,{a:q,w:800,al:'left'})})}
 const z=P(t,Q5[3][0]+.6,.5);if(z>0){RR(860,690,860,140,28,'#FFE9DF',{a:z});RICH('60 = *2² · 3 · 5*',BX,760,58,INK,OR,{a:z})}},
 [[Q5[1][0]+.4,'pop'],[Q5[1][0]+1.6,'pop'],[Q5[1][0]+3,'pop'],[Q5[1][0]+4,'pop'],[Q5[2][0]+1,'t'],[Q5[2][0]+2.1,'t'],[Q5[2][0]+3.2,'t'],[Q5[2][0]+4.3,'t'],[Q5[3][0]+.6,'ok']],t=>P(t,Q5[0][0]+1,.8),OR);

// 6. Teorema fundamental: otro árbol, mismo resultado
const Q6=seq(.6,['¿Y si empiezo distinto? Probemos 60 = 4 · 15. Luego 4 = 2 · 2 y 15 = 3 · 5.','¡Otra vez *2² · 3 · 5*! Esto es el *Teorema Fundamental de la Aritmética*: la descomposición en primos es *única*.','Por eso decimos que los primos son los *ladrillos* de los números: con ellos se construyen todos los demás.']);
add(0,Q6,t=>{CHIP('Teorema fundamental',PU,t);const t0=Q6[0][0]+1;
 ARBOL([['60',1020,230,0,null],['4',900,360,1.2,[1020,230]],['15',1140,360,1.2,[1020,230]],['2',840,490,2.4,[900,360]],['2',960,490,2.4,[900,360]],['3',1080,490,3.4,[1140,360]],['5',1200,490,3.4,[1140,360]]],t,t0);
 const a=P(t,Q6[1][0]+.6,.5);if(a>0){RR(1330,230,440,280,28,'#F1EAFE',{a});T('distinto camino,',1550,300,30,PU,{a,w:700});T('mismo resultado',1550,345,30,PU,{a,w:700});RICH('*2² · 3 · 5*',1550,430,48,INK,PU,{a})}
 [['12','2² · 3'],['45','3² · 5'],['84','2² · 3 · 7']].forEach(([n,f],i)=>{const q=P(t,Q6[2][0]+1+i*1.2,.4);if(q>0){RR(820+i*325,640,300,110,24,'#fff',{a:q,st:PU,lw:3});RICH(n+' = *'+f+'*',970+i*325,695,34,INK,PU,{a:q})}})},
 [[Q6[0][0]+1,'pop'],[Q6[0][0]+2.2,'pop'],[Q6[0][0]+3.4,'pop'],[Q6[1][0]+.6,'ok'],[Q6[2][0]+1,'t'],[Q6[2][0]+2.2,'t'],[Q6[2][0]+3.4,'t']],t=>P(t,Q6[0][0]+1,.8),PU);

// 7. Pausa y piensa
const Q7=seq(.6,['*Pausa y piensa:* ¿existe algún número primo par, además del 2? Tienes 5 segundos.','No. Todo par mayor que 2 es 2 · k: tiene al menos los divisores *1, 2 y él mismo*. Ya son tres: es compuesto.']);
add(0,Q7,t=>{CHIP('Pausa y piensa',PU,t);if(CARD(820,170,940,160,t,.6,'#F1EAFE'))RICH('¿Hay otro primo *par* además del 2?',BX,250,44,INK,PU);
 if(t<Q7[1][0]+.3)COUNT(t,Q7[0][0]+3.4,BX,500,5);
 const b=P(t,Q7[1][0]+.8,.5);if(b>0){RR(820,400,940,300,28,'#fff',{a:b,st:PU,lw:4});RICH('par > 2  =  2 · k',BX,470,44,INK,PU,{a:b});RICH('divisores: *1,  2,  él mismo*',BX,550,40,INK,PU,{a:P(t,Q7[1][0]+2,.5)});RICH('→ *compuesto*',BX,630,42,INK,PU,{a:P(t,Q7[1][0]+3.4,.5)})}},
 [[.6,'pop'],[Q7[1][0]+.8,'pop'],[Q7[1][0]+3.4,'ok']],t=>P(t,Q7[1][0],.8),PU);

// 8. Los primos protegen tus mensajes
const Q8=seq(.6,['Dato actual: tus *mensajes y compras por internet* se protegen con primos gigantes.','Multiplicar dos primos es fácil: 61 · 53 = 3.233. Pero si te doy *3.233* y te pido los dos primos, ¡es mucho más difícil!','Con primos de cientos de cifras, ni los computadores más rápidos logran deshacer la multiplicación. Eso mantiene seguras tus claves.']);
add(0,Q8,t=>{CHIP('Primos que protegen',GR,t);const a=P(t,Q8[0][0]+1.6,.4);if(a>0){RR(1180,170,220,330,36,INK,{a});RR(1196,206,188,250,14,'#E6F4EE',{a});RR(1228,318,124,96,12,GR,{a});g.save();g.globalAlpha*=a;g.strokeStyle=GR;g.lineWidth=12;g.beginPath();g.arc(1290,318,36,Math.PI,0);g.stroke();g.restore();CI(1290,360,10,'#fff',{a})}
 const b=P(t,Q8[1][0]+.6,.5);if(b>0){RR(800,560,450,140,26,'#E6F4EE',{a:b});T('fácil',1025,600,28,GR,{a:b,w:800});RICH('61 · 53 = *3.233*',1025,655,38,INK,GR,{a:b})}
 const c=P(t,Q8[1][0]+4,.5);if(c>0){RR(1330,560,450,140,26,'#FDE2E2',{a:c});T('difícil',1555,600,28,RE,{a:c,w:800});RICH('3.233 = *? · ?*',1555,655,38,INK,RE,{a:c})}
 EQ('primos gigantes  →  claves seguras',BX,800,40,t,Q8[2][0]+1,INK,GR)},
 [[Q8[0][0]+1.6,'pop'],[Q8[1][0]+.6,'ok'],[Q8[1][0]+4,'no'],[Q8[2][0]+1,'wh']],t=>P(t,Q8[0][0]+1,.8),GR);

// 9. Problema tipo PAES: divisores de 72
const Q9=seq(.6,['Pregunta tipo PAES: ¿cuántos *divisores* tiene *72*? Dos formas.','*Forma 1, parejas:* 1 · 72, 2 · 36, 3 · 24, 4 · 18, 6 · 12 y 8 · 9. Son 6 parejas: *12 divisores*.','*Forma 2, con primos:* 72 = 2³ · 3². Suma 1 a cada exponente y multiplica: (3 + 1)(2 + 1) = *12*. ¡Coinciden!']);
add(0,Q9,t=>{CHIP('Divisores de 72',BL,t);
 [['1 · 72'],['2 · 36'],['3 · 24'],['4 · 18'],['6 · 12'],['8 · 9']].forEach(([s],i)=>{const a=P(t,Q9[1][0]+1.2+i*.7,.4);if(a>0){const x=850+(i%3)*300,y=200+Math.floor(i/3)*100;RR(x-20,y-36,250,72,20,'#E7EFFD',{a});T(s,x+105,y,36,BL,{a,w:800})}});
 EQ('6 parejas  →  *12 divisores*',BX,430,42,t,Q9[1][0]+6,INK,BL);
 if(CARD(820,510,940,320,t,Q9[2][0]+.4,'#F1EAFE')){T('Forma 2 · con primos',BX,555,28,PU,{w:800});EQ('72 = 2³ · 3²',BX,630,44,t,Q9[2][0]+1.6);EQ('(3 + 1) · (2 + 1)',BX,705,40,t,Q9[2][0]+3.4);EQ('= *12* divisores ✓',BX,780,40,t,Q9[2][0]+5,INK,PU)}
 CONFETTI(t,Q9[2][0]+5,1290,600)},
 [[Q9[1][0]+1.2,'t'],[Q9[1][0]+1.9,'t'],[Q9[1][0]+2.6,'t'],[Q9[1][0]+3.3,'t'],[Q9[1][0]+4,'t'],[Q9[1][0]+4.7,'t'],[Q9[1][0]+6,'pop'],[Q9[2][0]+5,'ok']],t=>P(t,Q9[0][0]+1,.8),BL);

// 10. Cierre
const QC=seq(.6,['Cierre matemático. Un *primo* tiene exactamente dos divisores; un *compuesto*, más de dos; el 1 no es ninguno.','Para saber si n es primo, prueba los primos hasta √n. Y todo número mayor que 1 se escribe como producto de primos *de una sola forma*.','¡Los primos son los átomos de la matemática! Nos vemos en la clase 0.5: mcm y mcd.']);
add(0,QC,t=>{RESUMEN(t,'Cierre: primos y compuestos',['Primo:  exactamente *2 divisores*   (1 y él mismo)','Compuesto:  *más de 2* divisores;   el 1 no es ninguno','Hasta 50 hay *15 primos*;   el 2 es el único par','¿Es primo?  prueba primos  *p ≤ √n*','Todo n > 1:  producto de primos *único*','★ 60 = *2² · 3 · 5*     ·     72 tiene *12* divisores'],PU);CONFETTI(t,QC[2][0]+4.5,1290,450)},
 [[.8,'pop'],[1.9,'pop'],[3,'pop'],[4.1,'pop'],[5.2,'pop'],[6.3,'pop'],[QC[2][0]+4.5,'fin']],t=>P(t,.5,.8),PU);
