// Clase 0.3 · Múltiplos y divisores · versión 2
// ---- piezas propias ----
function PACK(x,y,a,col){// pack de 6 latas (vista desde arriba)
 if(a<=0)return;RR(x,y,150,104,16,'#fff',{a,st:col,lw:4});for(let i=0;i<2;i++)for(let j=0;j<3;j++){CI(x+28+j*47,y+28+i*48,19,col,{a});CI(x+28+j*47,y+28+i*48,8,'rgba(255,255,255,.7)',{a})}}
function FOTOS(f,c,x,y,s,t,t0,col){for(let i=0;i<f;i++)for(let j=0;j<c;j++){const p=P(t,t0+(i*c+j)*.04,.25);if(p>0){RR(x+j*s,y+i*s,s-6,s-6,8,col,{a:p});CI(x+j*s+(s-6)*.35,y+i*s+(s-6)*.35,(s-6)*.12,'rgba(255,255,255,.75)',{a:p})}}}
function ARCO(x1,x2,y,h,col,a){if(a<=0)return;g.save();g.globalAlpha*=a;g.strokeStyle=col;g.lineWidth=4;g.beginPath();g.moveTo(x1,y);g.quadraticCurveTo((x1+x2)/2,y+h,x2,y);g.stroke();g.restore()}

// ---- guion ----
PORTADA('0.3','Múltiplos y divisores','Divisibilidad en los números naturales',GR);

// 1. Gancho: packs de latas
const Q1=seq(.6,['Las bebidas vienen en *packs de 6*. Si compras packs completos, ¿cuántas latas puedes tener?','Con 1 pack, 6; con 2, 12; con 3, 18; con 4, 24… Esos son los *múltiplos de 6*: 6 · 1, 6 · 2, 6 · 3…','¿Podrías tener *20 latas* exactas? No: 20 no está en la lista. 20 *no es múltiplo* de 6.']);
add(0,Q1,t=>{CHIP('Packs de 6 latas',GR,t);for(let k=0;k<4;k++){const a=P(t,Q1[0][0]+3+k*.5,.4);PACK(820+k*240,200,a,GR);T('6 · '+(k+1)+' = '+6*(k+1),895+k*240,350,32,GR,{a:P(t,Q1[1][0]+.8+k*.7,.4),w:800})}
 EQ('M(6) = { 6, 12, 18, 24, 30, … }',BX,500,52,t,Q1[1][0]+4,INK,GR);
 const q=P(t,Q1[2][0]+.6,.5);if(q>0){RR(860,640,860,140,26,'#FDE2E2',{a:q});RICH('¿20 latas?   20 *no* es múltiplo de 6',BX,710,42,INK,RE,{a:q})}},
 [[Q1[0][0]+3,'pop'],[Q1[0][0]+3.5,'pop'],[Q1[0][0]+4,'pop'],[Q1[0][0]+4.5,'pop'],[Q1[1][0]+4,'wh'],[Q1[2][0]+.6,'no']],t=>P(t,Q1[0][0]+2,.8),GR);

// 2. Múltiplos: definición y tres formas de verificar
const Q2=seq(.6,['Los *múltiplos* de un número a se obtienen multiplicándolo por 1, 2, 3…: *a · k*. Son *infinitos*: nunca se acaban.','¿84 es múltiplo de 6? *Forma 1:* divide. 84 ÷ 6 = 14 y no sobra nada: *resto 0*.','*Forma 2:* busca el factor. 6 · 14 = 84, así que 84 está en la tabla del 6.','*Forma 3, criterios:* un múltiplo de 6 es par y múltiplo de 3. 84 es par y 8 + 4 = 12 es múltiplo de 3. ¡Sí!']);
add(0,Q2,t=>{CHIP('¿84 es múltiplo de 6?',GR,t);EQ('múltiplos de a:  *a · k*   (k = 1, 2, 3, …)',BX,200,42,t,Q2[0][0]+2,INK,GR);
 if(CARD(790,300,320,400,t,Q2[1][0]+.4,'#E6F4EE')){T('Forma 1',950,345,30,GR,{w:800});T('dividir',950,385,26,MUT,{w:600});EQ('84 ÷ 6',950,470,40,t,Q2[1][0]+1.2);EQ('= 14',950,540,40,t,Q2[1][0]+2.2);EQ('resto *0*  ✓',950,620,38,t,Q2[1][0]+3.2,INK,GR)}
 if(CARD(1130,300,320,400,t,Q2[2][0]+.4,'#E7EFFD')){T('Forma 2',1290,345,30,BL,{w:800});T('buscar el factor',1290,385,26,MUT,{w:600});EQ('6 · 14',1290,470,40,t,Q2[2][0]+1.2);EQ('= 84',1290,540,40,t,Q2[2][0]+2.2);EQ('está en la *tabla*',1290,620,30,t,Q2[2][0]+3,INK,BL)}
 if(CARD(1470,300,320,400,t,Q2[3][0]+.4,'#FFF8EC')){T('Forma 3',1630,345,30,OR,{w:800});T('criterios',1630,385,26,MUT,{w:600});EQ('84 es par',1630,460,32,t,Q2[3][0]+1.4);EQ('8 + 4 = 12',1630,530,32,t,Q2[3][0]+2.6);EQ('múltiplo de 3',1630,590,30,t,Q2[3][0]+3.2,MUT);EQ('→ *sí*',1630,650,34,t,Q2[3][0]+4.2,INK,OR)}
 EQ('84 = 6 · 14   →   84 es *múltiplo* de 6',BX,800,44,t,Q2[3][0]+5.4,INK,GR)},
 [[Q2[0][0]+2,'pop'],[Q2[1][0]+3.2,'ok'],[Q2[2][0]+2.2,'t'],[Q2[3][0]+4.2,'ok'],[Q2[3][0]+5.4,'pop']],t=>P(t,Q2[1][0],.8),GR);

// 3. Divisores: fotos en una grilla
const Q3=seq(.6,['Ahora al revés. Tienes *12 fotos* y quieres armar una grilla con filas iguales, sin huecos. ¿De qué formas se puede?','1 fila de 12, 2 filas de 6 o 3 filas de 4 (como la grilla de Instagram, de 3 columnas). También 4 × 3, 6 × 2 y 12 × 1.','Los números que aparecen son los *divisores* de 12: lo dividen *exacto*. D(12) = { 1, 2, 3, 4, 6, 12 }. Son *finitos*.']);
add(0,Q3,t=>{CHIP('12 fotos en una grilla',PU,t);
 FOTOS(1,12,800,190,64,t,Q3[1][0]+.4,'#A98BF0');T('1 × 12',1590,190+29,30,PU,{a:P(t,Q3[1][0]+.8,.4),w:800,al:'left'});
 FOTOS(2,6,800,300,64,t,Q3[1][0]+2,'#8B65EA');T('2 × 6',1210,390,30,PU,{a:P(t,Q3[1][0]+2.4,.4),w:800,al:'left'});
 FOTOS(3,4,1400,300,64,t,Q3[1][0]+3.6,'#6D3FE0');T('3 × 4',1680,390,30,PU,{a:P(t,Q3[1][0]+4,.4),w:800,al:'left'});
 EQ('también  4 × 3,   6 × 2,   12 × 1',BX,560,36,t,Q3[1][0]+6,MUT);
 EQ('D(12) = { *1, 2, 3, 4, 6, 12* }',BX,690,54,t,Q3[2][0]+3,INK,PU);EQ('6 divisores  →  *finitos*',BX,800,38,t,Q3[2][0]+5,INK,PU)},
 [[Q3[1][0]+.4,'wh'],[Q3[1][0]+2,'wh'],[Q3[1][0]+3.6,'wh'],[Q3[2][0]+3,'ok']],t=>P(t,Q3[1][0],.8),PU);

// 4. Cómo hallar todos los divisores de 36
const Q4=seq(.6,['¿Cómo encontrar *todos* los divisores de 36 sin que se escape ninguno? *Forma 1: en parejas.*','Probamos 1 · 36, 2 · 18, 3 · 12, 4 · 9 y 6 · 6. El 5 no sirve: 36 ÷ 5 no es exacto. Cuando las parejas se juntan, *paramos*.','*Forma 2: la tabla de divisiones.* Dividimos 36 por 1, 2, 3, 4, 5, 6 y anotamos solo las exactas.','Resultado: D(36) = { 1, 2, 3, 4, 6, 9, 12, 18, 36 }: *9 divisores*. ¡Las dos formas coinciden!']);
add(0,Q4,t=>{CHIP('Todos los divisores de 36',OR,t);
 const L9=[1,2,3,4,6,9,12,18,36],xs=L9.map((v,i)=>860+i*110),y0=300;
 L9.forEach((v,i)=>{const a=P(t,Q4[1][0]+.6+(i<5?i:8-i)*.7,.4);if(a>0){CI(xs[i],y0,40,i===4?OR:'#FDE7DD',{a});T(String(v),xs[i],y0,32,i===4?'#fff':OR,{a,w:800})}});
 for(let k=0;k<4;k++)ARCO(xs[k],xs[8-k],y0+46,70+k*0,OR,P(t,Q4[1][0]+1+k*.7,.4));
 T('6 · 6: se juntan',xs[4],y0-70,28,OR,{a:P(t,Q4[1][0]+4,.4),w:800});
 TABLA(t,['36 ÷','resultado','¿exacta?'],[[1,'36','sí'],[2,'18','sí'],[3,'12','sí'],[4,'9','sí'],[5,'7,2','no'],[6,'6','sí']].map((r,i)=>({v:r,t:Q4[2][0]+1+i*.6,ok:r[2]==='sí'})),900,460,240,58,Q4[2][0]+.6,OR);
 EQ('D(36) = { 1, 2, 3, 4, 6, 9, 12, 18, 36 }',BX,930,40,t,Q4[3][0]+.6,INK,OR)},
 [[Q4[1][0]+.6,'t'],[Q4[1][0]+1.3,'t'],[Q4[1][0]+2,'t'],[Q4[1][0]+2.7,'t'],[Q4[1][0]+3.4,'pop'],[Q4[2][0]+1,'t'],[Q4[2][0]+3.4,'no'],[Q4[3][0]+.6,'ok']],t=>P(t,Q4[0][0]+1,.8),OR);

// 5. La relación: dos caras de lo mismo
const Q5=seq(.6,['Múltiplo y divisor son *dos caras de lo mismo*. Como 12 = 3 · 4:','*3 divide a 12* (se escribe 3 | 12) y, al mismo tiempo, *12 es múltiplo de 3*.','En general: a divide a b si existe un natural k tal que *b = a · k*. Ojo: el 1 divide a todos, y todo número se divide a sí mismo.']);
add(0,Q5,t=>{CHIP('La relación',PU,t);EQ('12 = 3 · 4',BX,240,80,t,Q5[0][0]+1);
 const a=P(t,Q5[1][0]+.6,.5);if(a>0){RR(800,360,470,120,28,'#E6F4EE',{a});T('3 | 12',1035,400,40,GR,{a,w:800});T('“3 divide a 12”',1035,448,26,GR,{a,w:600})}
 const b=P(t,Q5[1][0]+3,.5);if(b>0){RR(1310,360,470,120,28,'#F1EAFE',{a:b});T('12 ∈ M(3)',1545,400,40,PU,{a:b,w:800});T('“12 es múltiplo de 3”',1545,448,26,PU,{a:b,w:600})}
 EQ('a | b   ⇔   *b = a · k*',BX,620,62,t,Q5[2][0]+1.4,INK,PU);
 const c=P(t,Q5[2][0]+4.4,.5);if(c>0){RR(860,730,860,110,24,'#FFF3C4',{a:c});RICH('1 | n   y   n | n   para todo n',BX,785,40,INK,'#8A6A00',{a:c})}},
 [[Q5[0][0]+1,'pop'],[Q5[1][0]+.6,'pop'],[Q5[1][0]+3,'pop'],[Q5[2][0]+1.4,'wh'],[Q5[2][0]+4.4,'pop']],t=>P(t,Q5[0][0]+.8,.8),PU);

// 6. Criterios de divisibilidad
const Q6=seq(.6,['Para no dividir cada vez, usamos *criterios*. Probémoslos con *2.340*.','Por *2*: termina en cifra par. Por *5*: termina en 0 o 5. Por *10*: termina en 0. 2.340 cumple los tres.','Por *3*: la suma de sus cifras es múltiplo de 3. Por *9*: la suma es múltiplo de 9. 2 + 3 + 4 + 0 = 9: cumple ambos.','Por *4*: sus dos últimas cifras forman un múltiplo de 4 (40 sí). Por *6*: es divisible por 2 y por 3. ¡2.340 pasa todos!']);
add(0,Q6,t=>{CHIP('Criterios con 2.340',OR,t);
 const R=[['÷ 2','termina en cifra par','0 ✓',Q6[1][0]+1],['÷ 5','termina en 0 o 5','0 ✓',Q6[1][0]+2.6],['÷ 10','termina en 0','0 ✓',Q6[1][0]+4],['÷ 3','suma de cifras múltiplo de 3','9 ✓',Q6[2][0]+1.6],['÷ 9','suma de cifras múltiplo de 9','9 ✓',Q6[2][0]+3.6],['÷ 4','dos últimas cifras múltiplo de 4','40 ✓',Q6[3][0]+1.6],['÷ 6','divisible por 2 y por 3','✓',Q6[3][0]+4]];
 R.forEach((r,i)=>{const a=P(t,r[3],.5);if(a<=0)return;const y=180+i*104;RR(790,y,1000,84,22,'#fff',{a,st:'rgba(27,35,64,.12)',lw:3});RR(806,y+12,120,60,16,OR,{a});T(r[0],866,y+42,32,'#fff',{a,w:800});T(r[1],950,y+42,32,INK,{a,al:'left',w:600});T(r[2],1764,y+42,32,GR,{a,al:'right',w:800})})},
 [[Q6[1][0]+1,'t'],[Q6[1][0]+2.6,'t'],[Q6[1][0]+4,'t'],[Q6[2][0]+1.6,'t'],[Q6[2][0]+3.6,'t'],[Q6[3][0]+1.6,'t'],[Q6[3][0]+4,'ok']],t=>P(t,Q6[0][0]+1,.8),OR);

// 7. Pausa y piensa
const Q7=seq(.6,['*Pausa y piensa:* ¿111 es múltiplo de 3? Parece raro… Tienes 5 segundos.','Usa el criterio: 1 + 1 + 1 = *3*, que es múltiplo de 3. ¡Entonces sí!','Comprobamos: 111 = 3 · *37*. El criterio te ahorró la división.']);
add(0,Q7,t=>{CHIP('Pausa y piensa',PU,t);if(CARD(820,170,940,170,t,.6,'#F1EAFE'))RICH('¿111 es múltiplo de *3*?',BX,255,52,INK,PU);
 if(t<Q7[1][0]+.3)COUNT(t,Q7[0][0]+3.6,BX,520,5);
 EQ('1 + 1 + 1 = *3*   →   sí',BX,470,50,t,Q7[1][0]+.8,INK,PU);EQ('111 = 3 · *37*  ✓',BX,640,56,t,Q7[2][0]+.8,INK,GR);CONFETTI(t,Q7[2][0]+.8,1290,600)},
 [[.6,'pop'],[Q7[1][0]+.8,'pop'],[Q7[2][0]+.8,'ok']],t=>P(t,Q7[1][0],.8),PU);

// 8. Problema: repartir 24 completos
const Q8=seq(.6,['Problema: para el cumpleaños hay *24 completos* y se quieren servir en platos con la *misma cantidad*, sin que sobre. ¿De cuántas formas?','*Forma 1, parejas de factores:* 1 · 24, 2 · 12, 3 · 8 y 4 · 6. Cada pareja da dos formas: platos y completos por plato.','*Forma 2, tabla:* platos y completos por plato. Las opciones son los divisores de 24: 1, 2, 3, 4, 6, 8, 12 y 24.','Respuesta: *8 formas*. Por ejemplo, 6 platos de 4 completos, o 4 platos de 6.']);
add(0,Q8,t=>{CHIP('24 completos en platos',RE,t);
 [['1 · 24',0],['2 · 12',1],['3 · 8',2],['4 · 6',3]].forEach(([s,i])=>{const a=P(t,Q8[1][0]+1.4+i*.8,.4);if(a>0){RR(800+i*250,180,220,80,22,'#FDE2E2',{a});T(s,910+i*250,220,38,RE,{a,w:800})}});
 TABLA(t,['1','2','3','4','6','8','12','24'],[{v:[24,12,8,6,4,3,2,1],t:Q8[2][0]+1.4}],930,330,106,74,Q8[2][0]+.6,RE);T('platos',910,367,28,RE,{a:P(t,Q8[2][0]+.6,.4),al:'right',w:800});T('c/u',910,443,28,MUT,{a:P(t,Q8[2][0]+1.4,.4),al:'right',w:800});
 const q=P(t,Q8[3][0]+.6,.5);if(q>0){RR(860,560,860,130,26,'#FFF3C4',{a:q});RICH('*8 formas*  =  cantidad de divisores de 24',BX,625,40,INK,'#8A6A00',{a:q})}
 EQ('6 platos × 4 completos  =  24  ✓',BX,780,40,t,Q8[3][0]+3,INK,GR);CONFETTI(t,Q8[3][0]+3,1290,560)},
 [[Q8[1][0]+1.4,'t'],[Q8[1][0]+2.2,'t'],[Q8[1][0]+3,'t'],[Q8[1][0]+3.8,'t'],[Q8[2][0]+1.4,'wh'],[Q8[3][0]+.6,'pop'],[Q8[3][0]+3,'ok']],t=>P(t,Q8[0][0]+1,.8),RE);

// 9. Problema tipo PAES: múltiplos de 7 hasta 100
const Q9=seq(.6,['Pregunta tipo PAES: ¿cuántos *múltiplos de 7* hay entre 1 y 100?','*Forma 1, listar:* 7, 14, 21, 28… hasta 98. Contamos y son 14. Funciona, pero es lento.','*Forma 2, dividir:* 100 ÷ 7 = 14 y sobran 2. El cociente *14* dice cuántos múltiplos caben.','*Forma 3, desigualdad:* 7k ≤ 100, entonces k ≤ 14,2… El mayor k natural es *14*. ¡Hay 14 múltiplos de 7!']);
add(0,Q9,t=>{CHIP('Múltiplos de 7 hasta 100',BL,t);
 for(let k=1;k<=14;k++){const a=P(t,Q9[1][0]+.8+k*.18,.3);if(a<=0)continue;const x=830+((k-1)%7)*140,y=200+Math.floor((k-1)/7)*80;RR(x-55,y-30,110,60,18,'#E7EFFD',{a});T(String(7*k),x,y,30,BL,{a,w:800})}
 if(CARD(790,380,480,300,t,Q9[2][0]+.4,'#E6F4EE')){T('Forma 2 · dividir',1030,425,28,GR,{w:800});EQ('100 ÷ 7 = 14',1030,505,40,t,Q9[2][0]+1.2);EQ('resto 2',1030,570,32,t,Q9[2][0]+2.2,MUT);EQ('→ *14* múltiplos',1030,635,34,t,Q9[2][0]+3.4,INK,GR)}
 if(CARD(1310,380,480,300,t,Q9[3][0]+.4,'#F1EAFE')){T('Forma 3 · desigualdad',1550,425,28,PU,{w:800});EQ('7k ≤ 100',1550,505,40,t,Q9[3][0]+1.2);EQ('k ≤ 14,2…',1550,570,36,t,Q9[3][0]+2.4);EQ('→ k máx = *14*',1550,635,34,t,Q9[3][0]+3.6,INK,PU)}
 EQ('Hay *14* múltiplos de 7 entre 1 y 100',BX,780,44,t,Q9[3][0]+5,INK,BL);CONFETTI(t,Q9[3][0]+5,1290,600)},
 [[Q9[1][0]+1,'t'],[Q9[1][0]+2,'t'],[Q9[1][0]+3.4,'t'],[Q9[2][0]+3.4,'pop'],[Q9[3][0]+3.6,'pop'],[Q9[3][0]+5,'ok']],t=>P(t,Q9[0][0]+1,.8),BL);

// 10. Cierre
const QC=seq(.6,['Cierre matemático. Los *múltiplos* de a son a · k: infinitos. Los *divisores* de n lo dividen exacto: finitos.','Están unidos: a | b ⇔ b = a · k. El 1 divide a todos y cada número se divide a sí mismo.','Para hallar divisores, usa *parejas* o la *tabla*; para revisar, los *criterios*. ¡Nos vemos en la clase 0.4: primos y compuestos!']);
add(0,QC,t=>{RESUMEN(t,'Cierre: múltiplos y divisores',['Múltiplos de a:  *a · k*   (infinitos)','Divisores de n:  lo dividen *exacto*   (finitos)','a | b   ⇔   *b = a · k*;     1 | n   y   n | n','Hallar divisores:  *parejas*  o  *tabla*  (36 tiene 9)','Criterios:  *2, 3, 4, 5, 6, 9, 10*','★ Múltiplos de 7 hasta 100:  100 ÷ 7  →  *14*'],GR);CONFETTI(t,QC[2][0]+6,1290,450)},
 [[.8,'pop'],[1.9,'pop'],[3,'pop'],[4.1,'pop'],[5.2,'pop'],[6.3,'pop'],[QC[2][0]+6,'fin']],t=>P(t,.5,.8),GR);
