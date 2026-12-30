// Clase 0.2 · Pares e impares · versión 2
// ---- piezas propias ----
function PAREJAS(n,x,y,t,t0,col,r=22,sp=60){// puntos de a dos; si sobra uno, queda rojo
 for(let i=0;i<n;i++){const cx=x+Math.floor(i/2)*sp,cy=y+(i%2)*sp,p=bk(P(t,t0+i*.06,.3,u=>u));if(p>0)CI(cx,cy,r*p,(n%2&&i===n-1)?RE:col)}
 const q=P(t,t0+n*.06+.3,.4);for(let j=0;j<Math.floor(n/2);j++)RR(x+j*sp-r-8,y-r-8,2*r+16,sp+2*r+16,r+8,null,{st:col,lw:3,a:q})}
function BRICK(x,y,n,col,a,lab){// bloque tipo Lego con n botones
 if(a<=0)return;const w=n*56;RR(x,y,w,64,10,col,{a});for(let i=0;i<n;i++)RR(x+10+i*56,y-14,36,18,6,col,{a});RR(x,y+46,w,18,8,'rgba(0,0,0,.15)',{a});if(lab)T(lab,x+w/2,y+30,28,'#fff',{a,w:800})}
function GRID(t,t0,x,y,s,N){// tabla de multiplicar coloreada por paridad
 for(let i=0;i<=N;i++)for(let j=0;j<=N;j++){const a=P(t,t0+(i+j)*.05,.3);if(a<=0)continue;const xx=x+j*s,yy=y+i*s;
  if(!i&&!j)continue;if(!i||!j){T(String(i||j),xx+s/2,yy+s/2,30,MUT,{a,w:800});continue}const v=i*j,imp=v%2;RR(xx+3,yy+3,s-6,s-6,10,imp?OR:'#DCE6FB',{a});T(String(v),xx+s/2,yy+s/2,28,imp?'#fff':BL,{a,w:700})}}
function BALL(x,y,r,a){CI(x,y,r,'#fff',{a,st:INK,lw:3});g.save();g.globalAlpha*=a;g.fillStyle=INK;g.beginPath();for(let k=0;k<5;k++){const an=-Math.PI/2+k*2*Math.PI/5,xx=x+Math.cos(an)*r*.35,yy=y+Math.sin(an)*r*.35;k?g.lineTo(xx,yy):g.moveTo(xx,yy)}g.fill();g.restore()}

// ---- guion ----
PORTADA('0.2','Pares e impares','La paridad de los números naturales',BL);

// 1. Gancho: ¡en parejas!
const Q1=seq(.6,['Llega el profe y dice: *“trabajen en parejas”*. Si el curso tiene 30 estudiantes, ¿sobra alguien?','Con 30 se forman 15 parejas exactas: *no sobra nadie*. Por eso 30 es *par*.','Pero si hoy vinieron 31… ¡uno queda solo! 31 es *impar*. Par: se reparte en parejas sin que sobre nada.']);
add(0,Q1,t=>{CHIP('¡Trabajen en parejas!',BL,t);T('30',840,330,64,BL,{a:P(t,Q1[0][0]+3,.4),w:800});PAREJAS(30,930,300,t,Q1[0][0]+3.2,BL,18,56);
 T('31',840,610,64,RE,{a:P(t,Q1[2][0]+.6,.4),w:800});PAREJAS(31,930,580,t,Q1[2][0]+.8,RE,18,56);
 const a=P(t,Q1[1][0]+2.4,.5);if(a>0){RR(1500,410,260,60,30,'#E7EFFD',{a});T('15 parejas',1630,440,28,BL,{a,w:800})}
 const b=P(t,Q1[2][0]+3.4,.5);if(b>0){RR(1500,690,260,60,30,'#FDE2E2',{a:b});T('sobra 1',1630,720,28,RE,{a:b,w:800})}
 EQ('par: *se reparte en parejas*     impar: *sobra 1*',BX,880,40,t,Q1[2][0]+5,INK,BL)},
 [[Q1[0][0]+3.2,'wh'],[Q1[1][0]+2.4,'ok'],[Q1[2][0]+.8,'wh'],[Q1[2][0]+3.4,'no'],[Q1[2][0]+5,'pop']],t=>P(t,Q1[0][0]+2,.8),BL);

// 2. Tres formas de saber si un número es par
const Q2=seq(.6,['Este año das la PAES de *Admisión 2027*. ¿2027 es par o impar? Veamos *tres formas* de saberlo.','*Forma 1, la última cifra:* un número es par si termina en 0, 2, 4, 6 u 8. 2027 termina en 7: *impar*.','*Forma 2, dividir por 2:* 2027 ÷ 2 = 1013 y sobra *1*. Si el resto es 0 es par; si es 1, impar.','*Forma 3, la recta:* pares e impares se *alternan*: par, impar, par… 2026 es par, así que 2027 es impar.']);
add(0,Q2,t=>{CHIP('¿2027 es par?',PU,t);EQ('2 0 2 *7*',BX,215,84,t,.8,INK,OR);
 if(CARD(790,320,320,420,t,Q2[1][0]+.4,'#FFF8EC')){T('Forma 1',950,360,30,OR,{w:800});T('última cifra',950,400,26,MUT,{w:600});['0 2 4 6 8','→ par','1 3 5 7 9','→ impar'].forEach((s,i)=>T(s,950,470+i*55,i%2?30:34,i<2?BL:OR,{w:800}));const q=P(t,Q2[1][0]+3,.4);if(q>0)RR(830,560,240,60,20,null,{st:OR,lw:4,a:q})}
 if(CARD(1130,320,320,420,t,Q2[2][0]+.4,'#F1EAFE')){T('Forma 2',1290,360,30,PU,{w:800});T('dividir por 2',1290,400,26,MUT,{w:600});EQ('2027 ÷ 2',1290,480,38,t,Q2[2][0]+1.2);EQ('= 1013',1290,540,38,t,Q2[2][0]+2);EQ('resto *1*',1290,610,40,t,Q2[2][0]+3,INK,PU);EQ('→ impar',1290,680,32,t,Q2[2][0]+4,PU)}
 if(CARD(1470,320,320,420,t,Q2[3][0]+.4,'#E6F4EE')){T('Forma 3',1630,360,30,GR,{w:800});T('se alternan',1630,400,26,MUT,{w:600});[2024,2025,2026,2027].forEach((v,i)=>{const a=P(t,Q2[3][0]+1+i*.5,.4);RR(1530,440+i*70,200,56,16,v%2?OR:BL,{a});T(v+(v%2?'  impar':'  par'),1630,468+i*70,26,'#fff',{a,w:800})})}
 EQ('Las tres formas coinciden:  2027 es *impar*',BX,820,42,t,Q2[3][0]+4.4,INK,OR)},
 [[.8,'pop'],[Q2[1][0]+.4,'pop'],[Q2[1][0]+3,'t'],[Q2[2][0]+3,'t'],[Q2[3][0]+1,'t'],[Q2[3][0]+2.5,'t'],[Q2[3][0]+4.4,'ok']],t=>P(t,Q2[1][0],.8),PU);

// 3. Con letras: 2k y 2k + 1
const Q3=seq(.6,['En matemática lo escribimos con letras. Un número *par* es el doble de algún número: *2k*.','Un número *impar* es un par más uno: *2k + 1*. Mira la tabla: cada impar es su par vecino más 1.','Dato curioso: ¿el *0* es par? ¡Sí! 0 = 2 · 0, y entre dos parejas no sobra nadie.']);
add(0,Q3,t=>{CHIP('Con lenguaje algebraico',BL,t);
 if(CARD(800,170,460,170,t,Q3[0][0]+2,'#E7EFFD')){T('par',1030,215,34,BL,{w:700});T('2k',1030,285,72,BL,{w:800})}
 if(CARD(1320,170,460,170,t,Q3[1][0]+.6,'#FDE7EA')){T('impar',1550,215,34,RE,{w:700});T('2k + 1',1550,285,72,RE,{w:800})}
 TABLA(t,['k','2k (par)','2k + 1 (impar)'],[{v:[3,6,7],t:Q3[1][0]+2},{v:[7,14,15],t:Q3[1][0]+2.6},{v:[50,100,101],t:Q3[1][0]+3.2}],860,380,290,80,Q3[1][0]+1.6,PU);
 const q=P(t,Q3[2][0]+.6,.5);if(q>0){RR(860,740,870,120,26,'#FFF3C4',{a:q,st:'#C9A400',lw:3});RICH('¿Y el 0?   *0 = 2 · 0*   →   es par',BX,800,42,INK,'#8A6A00',{a:q})}},
 [[Q3[0][0]+2,'pop'],[Q3[1][0]+.6,'pop'],[Q3[1][0]+2,'t'],[Q3[1][0]+2.6,'t'],[Q3[1][0]+3.2,'t'],[Q3[2][0]+.6,'wh']],t=>P(t,Q3[0][0]+1.5,.8),BL);

// 4. La suma, con bloques
const Q4=seq(.6,['Ahora sumemos, pensando en *bloques de dos* como los Lego. Un par está hecho solo de bloques de dos.','Un impar tiene bloques de dos y *un botón suelto*. Si sumas dos impares, los dos sueltos se juntan… ¡y forman otro bloque! *Impar + impar = par*.','En cambio par + impar deja un botón suelto: *impar*. Y par + par, obviamente, es *par*.','Con letras: (2a + 1) + (2b + 1) = 2a + 2b + 2 = *2(a + b + 1)*: el doble de algo. ¡Par para siempre!']);
add(0,Q4,t=>{CHIP('Paridad de la suma',GR,t);
 const a1=P(t,Q4[0][0]+1.6,.4);BRICK(820,230,2,BL,a1);BRICK(950,230,2,BL,a1);T('4  (par)',1180,262,34,BL,{a:a1,al:'left',w:800});
 const a2=P(t,Q4[1][0]+.6,.4),sh=P(t,Q4[1][0]+4,1,io);BRICK(820,380,2,OR,a2);T('+',1080,412,44,INK,{a:a2,w:800});BRICK(1120,380,2,OR,a2);
 if(sh<1){BRICK(L(950,1390,sh),L(380,300,Math.sin(Math.PI*sh)),1,RE,a2);BRICK(L(1250,1446,sh),L(380,300,Math.sin(Math.PI*sh)),1,RE,a2)}else BRICK(1390,380,2,GR,1);
 T('3 + 3',1080,330,30,MUT,{a:a2*(1-sh),w:700});T('= 6  (par)',1530,412,34,GR,{a:P(t,Q4[1][0]+5,.4),al:'left',w:800});
 TABLA(t,['','resultado','ejemplo'],[{v:['par + par','par','4 + 6 = 10'],t:Q4[2][0]+2.2},{v:['impar + impar','par','3 + 5 = 8'],t:Q4[2][0]+2.8},{v:['par + impar','impar','4 + 3 = 7'],t:Q4[2][0]+1}],820,520,320,62,Q4[2][0]+.6,GR);
 EQ('(2a + 1) + (2b + 1) = *2(a + b + 1)*',BX,920,44,t,Q4[3][0]+1,INK,GR)},
 [[Q4[0][0]+1.6,'pop'],[Q4[1][0]+.6,'pop'],[Q4[1][0]+4,'wh'],[Q4[1][0]+5,'ok'],[Q4[2][0]+1,'t'],[Q4[2][0]+2.2,'t'],[Q4[2][0]+2.8,'t'],[Q4[3][0]+1,'pop']],t=>P(t,Q4[0][0]+1,.8),GR);

// 5. El producto, con la tabla de multiplicar
const Q5=seq(.6,['¿Y al *multiplicar*? Pintemos la tabla de multiplicar: en *naranjo* los resultados impares y en celeste los pares.','¡Mira el patrón! Los naranjos solo aparecen donde *fila y columna son impares*. Basta un factor par para que el producto sea par.','Con letras: (2a + 1)(2b + 1) = 4ab + 2a + 2b + 1 = *2(2ab + a + b) + 1*: impar. Y 2a · m = *2(am)*: par.']);
add(0,Q5,t=>{CHIP('Paridad del producto',OR,t);GRID(t,Q5[0][0]+2.4,800,150,82,6);
 const a=P(t,Q5[1][0]+1.6,.5);if(a>0){RR(1400,200,380,250,26,'#fff',{a,st:OR,lw:4});T('impar · impar',1590,260,32,OR,{a,w:800});T('= impar',1590,310,34,OR,{a,w:800});T('si hay un par',1590,370,28,BL,{a,w:700});T('= par',1590,410,34,BL,{a,w:800})}
 const b=P(t,Q5[2][0]+.8,.5);if(b>0){RR(1400,500,380,330,26,'#FFF8EC',{a:b});['(2a+1)(2b+1)','= 4ab + 2a + 2b + 1','= 2(2ab+a+b) + 1','→ impar'].forEach((s,i)=>T(s,1590,560+i*72,i==3?32:28,i==3?OR:INK,{a:P(t,Q5[2][0]+1+i*1.2,.4),w:700}))}},
 [[Q5[0][0]+2.4,'wh'],[Q5[1][0]+1.6,'pop'],[Q5[2][0]+.8,'pop'],[Q5[2][0]+4.6,'ok']],t=>P(t,Q5[0][0]+1.5,.8),OR);

// 6. Pausa y piensa: el empate
const Q6=seq(.6,['*Pausa y piensa:* en una final que terminó *empatada*, se marcaron 7 goles en total. ¿Es posible? Tienes 5 segundos.','En un empate ambos equipos hacen los *mismos* goles: n y n. El total es n + n = *2n*, siempre *par*.','Como 7 es impar, *es imposible*. ¡La paridad lo responde sin probar ningún marcador!']);
add(0,Q6,t=>{CHIP('Pausa y piensa',PU,t);const a=P(t,.6,.5);RR(820,170,960,240,30,'#0A7A4E',{a});LN(BX,180,BX,400,'rgba(255,255,255,.6)',4,{a});CI(BX,290,60,null,{st:'rgba(255,255,255,.6)',lw:4,a});BALL(BX,290,26,a);
 T('?',1000,290,96,'#fff',{a,w:800});T('?',1580,290,96,'#fff',{a,w:800});T('total: 7 goles · empate',BX,450,34,INK,{a,w:800});
 if(t<Q6[1][0]+.3)COUNT(t,Q6[0][0]+4.6,BX,600,5);
 const b=P(t,Q6[1][0]+1,.5);if(b>0){RR(820,520,960,180,26,'#F1EAFE',{a:b});RICH('n + n = *2n*   →   siempre par',BX,610,48,INK,PU,{a:b})}
 const c=P(t,Q6[2][0]+.6,.5);if(c>0){RR(820,740,960,110,26,'#FDE2E2',{a:c});RICH('7 es impar   →   *imposible*',BX,795,44,INK,RE,{a:c})}},
 [[.6,'pop'],[Q6[1][0]+1,'pop'],[Q6[2][0]+.6,'no']],t=>P(t,Q6[1][0],.8),PU);

// 7. Desafío 1: tres impares que sumen 30
const Q7=seq(.6,['Desafío tipo PAES: ¿se pueden elegir *tres números impares* que sumen *30*? Resolvámoslo de *tres formas*.','*Forma 1, probar:* 1 + 3 + 5 = 9, 7 + 9 + 11 = 27, 9 + 9 + 13 = 31… siempre sale impar. Sospechamos que no.','*Forma 2, reglas:* impar + impar = par, y par + impar = *impar*. Tres impares suman impar.','*Forma 3, álgebra:* (2a+1) + (2b+1) + (2c+1) = *2(a+b+c+1) + 1*: impar. 30 es par, así que *no se puede*.']);
add(0,Q7,t=>{CHIP('Desafío · tres impares = 30',RE,t);
 TABLA(t,['impares','suma'],[{v:['1 + 3 + 5','9'],t:Q7[1][0]+1.2},{v:['7 + 9 + 11','27'],t:Q7[1][0]+2.2},{v:['9 + 9 + 13','31'],t:Q7[1][0]+3.2}],800,170,240,70,Q7[1][0]+.6,OR);
 if(CARD(1340,170,440,290,t,Q7[2][0]+.4,'#E6F4EE')){T('Forma 2 · reglas',1560,215,28,GR,{w:800});EQ('(impar + impar) + impar',1560,290,30,t,Q7[2][0]+1.2);EQ('= par + impar',1560,350,32,t,Q7[2][0]+2.2);EQ('= *impar*',1560,410,36,t,Q7[2][0]+3.2,INK,GR)}
 if(CARD(800,500,980,230,t,Q7[3][0]+.4,'#F1EAFE')){T('Forma 3 · álgebra',BX,545,28,PU,{w:800});EQ('(2a + 1) + (2b + 1) + (2c + 1)',BX,610,38,t,Q7[3][0]+1.4);EQ('= *2(a + b + c + 1) + 1*   → impar',BX,680,38,t,Q7[3][0]+3,INK,PU)}
 const z=P(t,Q7[3][0]+5,.5);if(z>0){RR(900,780,780,100,26,'#FDE2E2',{a:z});RICH('30 es par   →   *no existen*',BX,830,42,INK,RE,{a:z})}},
 [[Q7[1][0]+1.2,'t'],[Q7[1][0]+2.2,'t'],[Q7[1][0]+3.2,'t'],[Q7[2][0]+3.2,'pop'],[Q7[3][0]+3,'pop'],[Q7[3][0]+5,'no']],t=>P(t,Q7[0][0]+1,.8),RE);

// 8. Desafío 2: si n es impar, ¿qué es 3n + 5?
const Q8=seq(.6,['Otro desafío: si *n es impar*, ¿3n + 5 es par o impar? Otra vez, *tres formas*.','*Forma 1, ejemplos:* n = 1 da 8, n = 3 da 14, n = 7 da 26. Todos pares… pero los ejemplos no demuestran.','*Forma 2, reglas:* 3n es impar · impar = impar. Luego impar + 5 es impar + impar = *par*.','*Forma 3, álgebra:* con n = 2k + 1, 3(2k + 1) + 5 = 6k + 8 = *2(3k + 4)*. ¡Siempre par, demostrado!']);
add(0,Q8,t=>{CHIP('Desafío · n impar, ¿3n + 5?',BL,t);
 TABLA(t,['n','3n + 5'],[{v:[1,8],t:Q8[1][0]+1.2},{v:[3,14],t:Q8[1][0]+2},{v:[7,26],t:Q8[1][0]+2.8}],800,170,170,70,Q8[1][0]+.6,BL);
 const w=P(t,Q8[1][0]+4.6,.4);if(w>0){RR(800,470,340,70,20,'#FFF3C4',{a:w});T('¿siempre?',970,505,30,'#8A6A00',{a:w,w:800})}
 if(CARD(1200,170,580,330,t,Q8[2][0]+.4,'#E6F4EE')){T('Forma 2 · reglas',1490,215,28,GR,{w:800});EQ('3 · n  = impar · impar = *impar*',1490,300,32,t,Q8[2][0]+1.2,INK,GR);EQ('impar + 5 = impar + impar',1490,370,32,t,Q8[2][0]+2.6);EQ('= *par*',1490,440,38,t,Q8[2][0]+3.6,INK,GR)}
 if(CARD(800,580,980,280,t,Q8[3][0]+.4,'#F1EAFE')){T('Forma 3 · álgebra   (n = 2k + 1)',BX,625,28,PU,{w:800});EQ('3(2k + 1) + 5 = 6k + 3 + 5',BX,700,38,t,Q8[3][0]+1.4);EQ('= 6k + 8 = *2(3k + 4)*   → par ✓',BX,780,38,t,Q8[3][0]+3,INK,PU)}
 CONFETTI(t,Q8[3][0]+4,1290,500)},
 [[Q8[1][0]+1.2,'t'],[Q8[1][0]+2,'t'],[Q8[1][0]+2.8,'t'],[Q8[1][0]+4.6,'wh'],[Q8[2][0]+3.6,'pop'],[Q8[3][0]+3,'pop'],[Q8[3][0]+4,'ok']],t=>P(t,Q8[0][0]+1,.8),BL);

// 9. Cierre matemático
const QC=seq(.6,['Cierre matemático. Todo número natural es *par* o *impar*, nunca las dos cosas.','Par: *2k*, termina en 0, 2, 4, 6 u 8. Impar: *2k + 1*, termina en 1, 3, 5, 7 o 9. Y el 0 también es par.','Suma: igual paridad da *par*; distinta da *impar*. Producto: es impar *solo* si ambos factores son impares.','Los ejemplos ayudan a sospechar; el álgebra *demuestra*. ¡Nos vemos en la clase 0.3: múltiplos y divisores!']);
add(0,QC,t=>{RESUMEN(t,'Cierre: pares e impares',['Par:  *n = 2k*     (termina en 0, 2, 4, 6, 8)','Impar:  *n = 2k + 1*     (termina en 1, 3, 5, 7, 9)','Cómo saberlo:  última cifra,  resto al dividir por 2,  alternancia','Suma:  igual paridad → *par*;   distinta → *impar*','Producto:  impar *solo si* impar · impar','★ Ejemplos sugieren;  el álgebra *demuestra*'],BL);CONFETTI(t,QC[3][0]+5.5,1290,450)},
 [[.8,'pop'],[1.9,'pop'],[3,'pop'],[4.1,'pop'],[5.2,'pop'],[6.3,'pop'],[QC[3][0]+5.5,'fin']],t=>P(t,.5,.8),BL);
