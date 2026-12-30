// Clase 0.5 · mcm y mcd · versión 2 (con la tabla de divisiones)
// ---- piezas propias ----
function LINEA(y,paso,max,col,t,t0,lab,x0=910,x1=1800){const X=v=>L(x0,x1,v/max);const p=P(t,t0,.6,io);if(p<=0)return X;LN(x0,y,L(x0,x1,p),y,INK,4);T(lab,x0-24,y,30,col,{al:'right',w:800});for(let v=0;v<=max;v+=paso){const q=bk(P(t,t0+.4+v/paso*.18,.35,u=>u));if(q>0){CI(X(v),y,15*q,col);T(String(v),X(v),y+38,26,INK,{a:q,w:600})}}return X}
// tabla de divisiones sucesivas: filas [a,b,divisor]; marca en verde los que dividen a ambos
function TDIV(t,t0,x,y,filas,dt=1.1,rh=62){const cw=150,a0=P(t,t0,.4);if(a0<=0)return;
 T('a',x+cw*.5,y-40,26,MUT,{a:a0,w:700});T('b',x+cw*1.5,y-40,26,MUT,{a:a0,w:700});T('primo',x+cw*2.5,y-40,26,MUT,{a:a0,w:700});
 LN(x+cw*2,y-14,x+cw*2,y-14+L(0,filas.length*rh,a0),INK,4);
 filas.forEach(([u,v,d],i)=>{const q=P(t,t0+.4+i*dt,.4);if(q<=0)return;const yy=y+16+i*rh;T(String(u),x+cw*.5,yy,38,INK,{a:q,w:700});T(String(v),x+cw*1.5,yy,38,INK,{a:q,w:700});
  if(d){const ambos=u%d===0&&v%d===0;CI(x+cw*2.5,yy,24,ambos?GR:'#FFE9DF',{a:q,st:ambos?null:OR,lw:3});T(String(d),x+cw*2.5,yy,30,ambos?'#fff':OR,{a:q,w:800})}})}

// ---- guion ----
PORTADA('0.5','mcm y mcd','Mínimo común múltiplo y máximo común divisor',OR);

// 1. Gancho: dos micros
const Q1=seq(.6,['Dos micros salen *juntas* del terminal a las 8:00. Una pasa cada *6 minutos* y la otra cada *8*. ¿Cuándo vuelven a coincidir?','Marquemos sus pasadas: la primera en 6, 12, 18, 24… y la segunda en 8, 16, 24… ¡Coinciden a los *24 minutos*!','24 es el *menor múltiplo común* de 6 y 8: el *mcm*. Las micros vuelven a salir juntas a las *8:24*.']);
add(0,Q1,t=>{CHIP('Dos micros, un terminal',OR,t);const X=LINEA(260,6,48,OR,t,Q1[1][0]+.4,'cada 6');LINEA(470,8,48,BL,t,Q1[1][0]+2,'cada 8');
 const q=P(t,Q1[1][0]+5,.5);if(q>0){RR(X(24)-34,210,68,320,30,null,{st:GR,lw:5,a:q});RR(X(48)-34,210,68,320,30,null,{st:GR,lw:5,a:q*.5})}
 EQ('mcm(6, 8) = *24*   →   a las 8:24',BX,650,50,t,Q1[2][0]+1.4,INK,GR);CONFETTI(t,Q1[1][0]+5,1290,380)},
 [[Q1[1][0]+.4,'wh'],[Q1[1][0]+2,'wh'],[Q1[1][0]+5,'ok'],[Q1[2][0]+1.4,'pop']],t=>P(t,Q1[0][0]+2,.8),OR);

// 2. mcd: bolsitas iguales
const Q2=seq(.6,['Otra situación: tienes *12 chocolates* y *18 galletas* para armar *bolsitas iguales*, sin que sobre nada. ¿Cuántas bolsitas, como máximo?','El número de bolsitas debe dividir a 12 y a 18. Divisores de 12: 1, 2, 3, 4, 6, 12. Divisores de 18: 1, 2, 3, 6, 9, 18.','Los comunes son 1, 2, 3 y 6. El mayor es *6*: el *máximo común divisor*, *mcd(12, 18) = 6*. Cada bolsita lleva 2 chocolates y 3 galletas.']);
add(0,Q2,t=>{CHIP('Bolsitas para compartir',BL,t);
 for(let k=0;k<12;k++){const a=P(t,Q2[0][0]+2+k*.05,.3);if(a>0)RR(820+(k%6)*60,190+Math.floor(k/6)*50,48,36,8,'#8B5A2B',{a})}T('12 chocolates',1000,320,28,'#8B5A2B',{a:P(t,Q2[0][0]+2.6,.4),w:800});
 for(let k=0;k<18;k++){const a=P(t,Q2[0][0]+3+k*.05,.3);if(a>0)CI(1270+(k%9)*58,205+Math.floor(k/9)*52,22,'#E0B25C',{a})}T('18 galletas',1500,320,28,'#B07C1E',{a:P(t,Q2[0][0]+3.6,.4),w:800});
 EQ('D(12) = { *1*, *2*, *3*, 4, *6*, 12 }',BX,420,40,t,Q2[1][0]+3,INK,GR);EQ('D(18) = { *1*, *2*, *3*, *6*, 9, 18 }',BX,490,40,t,Q2[1][0]+5,INK,GR);
 const q=P(t,Q2[2][0]+2.4,.5);if(q>0){RR(860,570,860,120,26,'#E6F4EE',{a:q});RICH('mcd(12, 18) = *6* bolsitas',BX,630,46,INK,GR,{a:q})}
 EQ('cada una:  2 chocolates  +  3 galletas',BX,760,36,t,Q2[2][0]+6,MUT)},
 [[Q2[0][0]+2,'wh'],[Q2[0][0]+3,'wh'],[Q2[1][0]+3,'t'],[Q2[1][0]+5,'t'],[Q2[2][0]+2.4,'ok']],t=>P(t,Q2[0][0]+2,.8),BL);

// 3. Forma 2: con factores primos
const Q3=seq(.6,['Listar sirve con números chicos. *Forma 2: factores primos.* 12 = 2² · 3 y 18 = 2 · 3².','Para el *mcd*: toma solo los primos *comunes*, con el *menor* exponente: 2¹ · 3¹ = *6*.','Para el *mcm*: toma *todos* los primos, con el *mayor* exponente: 2² · 3² = *36*.']);
add(0,Q3,t=>{CHIP('Forma 2 · factores primos',PU,t);EQ('12 = 2² · 3',BX-250,230,52,t,Q3[0][0]+3);EQ('18 = 2 · 3²',BX+250,230,52,t,Q3[0][0]+4);
 if(CARD(820,340,940,190,t,Q3[1][0]+.4,'#E6F4EE')){RICH('mcd:  primos *comunes*,  *menor* exponente',BX,395,34,INK,GR);RICH('2¹ · 3¹ = *6*',BX,470,48,INK,GR)}
 if(CARD(820,580,940,190,t,Q3[2][0]+.4,'#FFE9DF')){RICH('mcm:  *todos* los primos,  *mayor* exponente',BX,635,34,INK,OR);RICH('2² · 3² = *36*',BX,710,48,INK,OR)}},
 [[Q3[0][0]+3,'t'],[Q3[0][0]+4,'t'],[Q3[1][0]+.4,'pop'],[Q3[2][0]+.4,'pop']],t=>P(t,Q3[0][0]+2,.8),PU);

// 4. Forma 3: LA TABLA (12 y 18)
const Q4=seq(.6,['*Forma 3: la tabla.* Escribimos 12 y 18 y los dividimos por primos, uno por fila, hasta que ambos lleguen a 1.','12 y 18 se dividen por 2: quedan 6 y 9. El 2 divide a *los dos*: lo marcamos en *verde*.','Seguimos: el 2 divide solo al 6 (queda 3). Luego el 3 divide a los dos (quedan 1 y 3). Al final, 3 divide al 3.','*mcm* = producto de *todos* los primos: 2 · 2 · 3 · 3 = *36*. *mcd* = producto de los *verdes*: 2 · 3 = *6*.']);
add(0,Q4,t=>{CHIP('Forma 3 · la tabla',GR,t);
 TDIV(t,Q4[0][0]+2,820,230,[[12,18,2],[6,9,2],[3,9,3],[1,3,3],[1,1,0]],1.3,66);
 const a=P(t,Q4[3][0]+.6,.5);if(a>0){RR(1340,220,440,230,26,'#FFE9DF',{a});T('mcm: todos',1560,270,30,OR,{a,w:800});RICH('2 · 2 · 3 · 3 = *36*',1560,345,38,INK,OR,{a});T('(se multiplican todos)',1560,405,24,MUT,{a,w:600})}
 const b=P(t,Q4[3][0]+4,.5);if(b>0){RR(1340,490,440,230,26,'#E6F4EE',{a:b});T('mcd: solo verdes',1560,540,30,GR,{a:b,w:800});RICH('2 · 3 = *6*',1560,615,38,INK,GR,{a:b});T('(dividen a ambos)',1560,675,24,MUT,{a:b,w:600})}},
 [[Q4[0][0]+2,'pop'],[Q4[1][0]+.4,'t'],[Q4[2][0]+.4,'t'],[Q4[2][0]+1.5,'t'],[Q4[2][0]+2.6,'t'],[Q4[3][0]+.6,'pop'],[Q4[3][0]+4,'ok']],t=>P(t,Q4[0][0]+1,.8),GR);

// 5. La tabla con 6 y 8 confirma las micros
const Q5=seq(.6,['Comprobemos las micros con la tabla: 6 y 8. El 2 divide a los dos (verde): quedan 3 y 4.','Luego 2 divide solo al 4, otra vez 2 al 2, y por último 3 al 3. Llegamos a 1 y 1.','*mcm* = 2 · 2 · 2 · 3 = *24* ✓, igual que con las micros. *mcd* = 2: solo un primo verde.']);
add(0,Q5,t=>{CHIP('La tabla con 6 y 8',OR,t);TDIV(t,Q5[0][0]+1.4,820,230,[[6,8,2],[3,4,2],[3,2,2],[3,1,3],[1,1,0]],1.2,66);
 const a=P(t,Q5[2][0]+.6,.5);if(a>0){RR(1340,250,440,150,26,'#FFE9DF',{a});RICH('mcm = 2 · 2 · 2 · 3 = *24*',1560,325,32,INK,OR,{a})}
 const b=P(t,Q5[2][0]+4.2,.5);if(b>0){RR(1340,450,440,150,26,'#E6F4EE',{a:b});RICH('mcd = *2*',1560,525,40,INK,GR,{a:b})}
 CONFETTI(t,Q5[2][0]+2,1560,320)},
 [[Q5[0][0]+1.4,'pop'],[Q5[1][0]+.6,'t'],[Q5[1][0]+1.8,'t'],[Q5[2][0]+.6,'pop'],[Q5[2][0]+2,'ok'],[Q5[2][0]+4.2,'pop']],t=>P(t,Q5[0][0]+1,.8),OR);

// 6. Una propiedad
const Q6=seq(.6,['Una propiedad hermosa para revisar tus cálculos: *mcm · mcd = a · b*.','Con 12 y 18: 36 · 6 = 216 y 12 · 18 = 216. Con 6 y 8: 24 · 2 = 48 y 6 · 8 = 48. ¡Siempre coincide!']);
add(0,Q6,t=>{CHIP('mcm · mcd = a · b',PU,t);EQ('mcm(a, b) · mcd(a, b)  =  *a · b*',BX,230,54,t,Q6[0][0]+1.4,INK,PU);
 [['12 y 18','36 · 6 = 216','12 · 18 = 216',Q6[1][0]+.8],['6 y 8','24 · 2 = 48','6 · 8 = 48',Q6[1][0]+4.4]].forEach(([n,a1,b1,t0],i)=>{const q=P(t,t0,.5);if(q<=0)return;const y=380+i*220;RR(820,y,940,180,26,'#F1EAFE',{a:q});T(n,BX,y+40,28,PU,{a:q,w:800});T(a1,BX-230,y+110,40,INK,{a:q,w:700});T('=',BX,y+110,44,GR,{a:q,w:800});T(b1,BX+230,y+110,40,INK,{a:q,w:700})})},
 [[Q6[0][0]+1.4,'pop'],[Q6[1][0]+.8,'ok'],[Q6[1][0]+4.4,'ok']],t=>P(t,Q6[0][0]+1,.8),PU);

// 7. ¿mcm o mcd?
const Q7=seq(.6,['¿Cómo saber cuál usar? Si la pregunta es *cuándo vuelven a coincidir* o juntar ciclos que se repiten: *mcm*.','Si la pregunta es *repartir* o *cortar* en partes iguales lo más grandes posible: *mcd*.','Y recuerda: el mcd es *menor o igual* que los números, y el mcm es *mayor o igual*.']);
add(0,Q7,t=>{CHIP('¿mcm o mcd?',OR,t);
 if(CARD(800,190,470,330,t,Q7[0][0]+1,'#FFE9DF')){T('mcm',1035,250,60,OR,{w:800});T('coincidir',1035,340,34,INK,{w:700});T('ciclos que se repiten',1035,395,26,MUT,{w:600});T('micros, alarmas, turnos',1035,440,26,MUT,{w:600})}
 if(CARD(1310,190,470,330,t,Q7[1][0]+.4,'#E7EFFD')){T('mcd',1545,250,60,BL,{w:800});T('repartir · cortar',1545,340,34,INK,{w:700});T('partes iguales',1545,395,26,MUT,{w:600});T('lo más grandes posible',1545,440,26,MUT,{w:600})}
 EQ('mcd(a, b)  ≤  a, b  ≤  mcm(a, b)',BX,660,52,t,Q7[2][0]+1.6,INK,OR)},
 [[Q7[0][0]+1,'pop'],[Q7[1][0]+.4,'pop'],[Q7[2][0]+1.6,'wh']],t=>P(t,Q7[0][0]+1,.8),OR);

// 8. Pausa y piensa: entrenamientos
const Q8=seq(.6,['*Pausa y piensa:* Ana entrena cada *4 días* y Benja cada *6*. Hoy entrenaron juntos. ¿En cuántos días vuelven a coincidir? ¿mcm o mcd? 5 segundos.','Es *coincidir*: mcm. Con la tabla: 4 y 6 entre 2 (verde) dan 2 y 3; luego 2 y después 3. mcm = 2 · 2 · 3 = *12 días*.']);
add(0,Q8,t=>{CHIP('Pausa y piensa',PU,t);if(CARD(820,170,940,150,t,.6,'#F1EAFE'))RICH('Ana: cada *4* días   ·   Benja: cada *6* días',BX,245,38,INK,PU);
 if(t<Q8[1][0]+.3)COUNT(t,Q8[0][0]+5.6,BX,520,5);
 if(t>Q8[1][0]){TDIV(t,Q8[1][0]+1.6,880,440,[[4,6,2],[2,3,2],[1,3,3],[1,1,0]],1,62);const q=P(t,Q8[1][0]+6,.5);if(q>0){RR(1380,450,380,170,26,'#FFE9DF',{a:q});T('mcm(4, 6)',1570,500,30,OR,{a:q,w:800});RICH('= *12* días',1570,565,42,INK,OR,{a:q})}}
 CONFETTI(t,Q8[1][0]+6,1570,520)},
 [[.6,'pop'],[Q8[1][0]+1.6,'pop'],[Q8[1][0]+6,'ok']],t=>P(t,Q8[1][0],.8),PU);

// 9. Problema tipo PAES: parcelas cuadradas
const Q9=seq(.6,['Pregunta tipo PAES: un terreno de *120 m × 84 m* se divide en parcelas *cuadradas* iguales, lo más grandes posible. ¿Cuánto mide el lado?','Es *cortar lo más grande posible*: mcd. *Con la tabla*, dividimos mientras el primo divida a *los dos*: 2, 2 y 3. Quedan 10 y 7, sin divisor común.','mcd = 2 · 2 · 3 = *12 m*. *Con primos:* 120 = 2³ · 3 · 5 y 84 = 2² · 3 · 7, comunes con menor exponente: 2² · 3 = 12. ¡Coinciden! Son 10 · 7 = 70 parcelas.']);
add(0,Q9,t=>{CHIP('Parcelas cuadradas',GR,t);
 const a=P(t,Q9[0][0]+2,.5);if(a>0){RR(820,180,400,280,10,'#DFF3E8',{a,st:GR,lw:4});T('120 m',1020,488,26,GR,{a,w:800});T('84 m',1236,320,26,GR,{a,w:800,al:'left'});
  const g2=P(t,Q9[2][0]+1,1);if(g2>0){for(let i=1;i<10;i++)LN(820+i*40,180,820+i*40,L(180,460,g2),GR,2);for(let j=1;j<7;j++)LN(820,180+j*40,L(820,1220,g2),180+j*40,GR,2)}}
 if(t>Q9[1][0])TDIV(t,Q9[1][0]+2.4,1320,230,[[120,84,2],[60,42,2],[30,21,3],[10,7,0]],1.2,62);
 const z=P(t,Q9[2][0]+.6,.5);if(z>0){RR(820,580,940,120,26,'#E6F4EE',{a:z});RICH('mcd(120, 84) = 2 · 2 · 3 = *12 m*',BX,640,40,INK,GR,{a:z})}
 EQ('primos:  2³ · 3 · 5   y   2² · 3 · 7   →   *2² · 3 = 12*',BX,760,32,t,Q9[2][0]+5,INK,PU);EQ('10 · 7 = *70* parcelas',BX,850,36,t,Q9[2][0]+6.5,INK,GR)},
 [[Q9[0][0]+2,'pop'],[Q9[1][0]+2.4,'pop'],[Q9[2][0]+.6,'ok'],[Q9[2][0]+1,'wh'],[Q9[2][0]+6.5,'pop']],t=>P(t,Q9[0][0]+1,.8),GR);

// 10. Cierre de la unidad
const QC=seq(.6,['Cierre matemático de la unidad 0. El *mcm* es el menor múltiplo común; el *mcd*, el mayor divisor común.','Se calculan con listas, con factores primos o con *la tabla*: el mcm multiplica todos los primos y el mcd solo los que dividen a ambos.','mcm para *coincidir*, mcd para *repartir*, y siempre mcm · mcd = a · b. ¡Terminaste la unidad 0! Ya estás listo para seguir con la PAES.']);
add(0,QC,t=>{RESUMEN(t,'Cierre: mcm y mcd',['mcm(a, b):  menor múltiplo común   →  *coincidir*','mcd(a, b):  mayor divisor común   →  *repartir*','Tabla:  mcm = *todos* los primos;   mcd = solo los *verdes*','Primos:  mcd comunes *menor* exp.;   mcm todos *mayor* exp.','Propiedad:  *mcm · mcd = a · b*','★ mcm(6, 8) = *24*   ·   mcd(12, 18) = *6*   ·   mcd(120, 84) = *12*'],OR);CONFETTI(t,QC[2][0]+6,1290,450)},
 [[.8,'pop'],[1.9,'pop'],[3,'pop'],[4.1,'pop'],[5.2,'pop'],[6.3,'pop'],[QC[2][0]+6,'fin']],t=>P(t,.5,.8),OR);
