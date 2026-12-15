// Motor común de las presentaciones PAES: navegación, recta numérica, pasos, tarjetas y preguntas.
// columna central: el contenido de cada diapositiva va en un contenedor de ancho máximo
document.querySelectorAll(".sl").forEach(s=>{if(s.querySelector(":scope>.in"))return;const d=document.createElement("div");d.className="in";while(s.firstChild)d.appendChild(s.firstChild);s.appendChild(d)});
// tarjetas que se voltean: texto largo en letra normal y marca ✗/✓ en color
document.querySelectorAll(".flip .r").forEach(r=>{if(r.textContent.trim().length>16)r.classList.add("lg");const t=r.firstChild;if(t&&t.nodeType===3){const m=t.data.match(/^\s*([✗✓])\s*/);if(m){t.data=t.data.slice(m[0].length);const sp=document.createElement("span");sp.className="mk "+(m[1]==="✗"?"x":"v");sp.textContent=m[1];r.insertBefore(sp,t)}}});
const $=id=>document.getElementById(id),S=[...document.querySelectorAll(".sl")];let k=0;
const fmt=n=>n<0?"−"+(-n):String(n);
const mil=n=>String(n).replace(/\B(?=(\d{3})+(?!\d))/g,".");
function ir(i){k=Math.max(0,Math.min(S.length-1,i));S.forEach((s,j)=>{s.classList.toggle("on",j===k);s.classList.toggle("prev",j<k)});
  $("pb").style.width=(100*(k+1)/S.length)+"%";$("pn").textContent=(k+1)+" / "+S.length}
$("ant").onclick=()=>ir(k-1);$("sig").onclick=()=>ir(k+1);
document.addEventListener("keydown",e=>{if(e.target.tagName==="INPUT")return;if(e.key==="ArrowRight"||e.key==="PageDown")ir(k+1);if(e.key==="ArrowLeft"||e.key==="PageUp")ir(k-1)});
let tx=null;document.addEventListener("touchstart",e=>{tx=e.touches[0].clientX},{passive:true});
document.addEventListener("touchend",e=>{if(tx===null)return;const d=e.changedTouches[0].clientX-tx;if(Math.abs(d)>70&&!e.target.closest(".recta,input,svg,.noswipe"))ir(k+(d<0?1:-1));tx=null});
document.querySelectorAll(".flip").forEach(b=>b.onclick=()=>b.classList.toggle("on"));
document.querySelectorAll(".rev").forEach(b=>b.onclick=()=>b.classList.add("on"));
document.querySelectorAll("[data-pasos]").forEach(b=>b.onclick=()=>{const p=[...b.closest(".sl").querySelectorAll(".paso:not(.on)")];if(p.length)p[0].classList.add("on");if(p.length<=1)b.hidden=true});
function aviso(el,ok,txt){el.className="msg "+(ok?"ok":"bad");el.innerHTML=txt}
document.querySelectorAll(".quiz").forEach(q=>q.onclick=e=>{const b=e.target.closest(".alt");if(!b)return;
  q.querySelectorAll(".alt").forEach(x=>x.classList.remove("ok","bad"));const m=q.querySelector(".msg");
  if(b.dataset.k==="1"){b.classList.add("ok");aviso(m,true,"¡Correcta! "+(q.dataset.exp||""))}else{b.classList.add("bad");aviso(m,false,q.dataset.pista||"No es esa. Vuelve a intentarlo.")}});
// preguntas sí/no o de dos opciones: <div class="sino" data-r="Par"><span class="q">…</span><button>Par</button><button>Impar</button><span class="por"></span></div>
document.querySelectorAll(".sino").forEach(f=>f.onclick=e=>{const b=e.target.closest("button");if(!b||f.dataset.done)return;
  f.querySelectorAll("button").forEach(x=>x.className="");const ok=b.textContent===f.dataset.r;b.className=ok?"ok":"bad";
  const p=f.querySelector(".por");if(ok){f.dataset.done=1;if(p&&f.dataset.por)p.innerHTML=f.dataset.por}else if(p)p.textContent="Revisa e intenta otra vez."});
// recta numérica
const pos=(n,a,b)=>(100*(n-a)/(b-a))+"%";
function recta(el,a,b,cb,paso){paso=paso||1;let h='<div class="eje"></div>';for(let n=a;n<=b;n+=paso){h+='<div class="tick" style="left:'+pos(n,a,b)+'"></div><div class="lab" style="left:'+pos(n,a,b)+'">'+fmt(n)+'</div>'+(cb?'<button class="hit" aria-label="'+fmt(n)+'" data-n="'+n+'" style="left:'+pos(n,a,b)+'"></button>':"")}
  el.innerHTML='<div style="position:absolute;inset:0 14px">'+h+'</div>';if(cb)el.classList.add("int");const w=el.firstChild;if(cb)w.onclick=e=>{const t=e.target.closest(".hit");if(t)cb(+t.dataset.n,w)};return w}
function marca(w,n,a,b,cls,col){let p=w.querySelector("."+cls);if(!p){p=document.createElement("div");p.className="pin "+cls;w.appendChild(p)}p.style.left=pos(n,a,b);if(col){p.style.background=col;p.style.borderColor=col}return p}
// deslizador alineado con una recta [a,b]: el centro del tirador cae sobre cada marca (tirador de 28 px, recta con margen de 14 px)
function alinea(inp,a,b){const ra=+inp.min,rb=+inp.max,L="(100% - 28px) * "+((ra-a)/(b-a)),R="(100% - 28px) * "+((b-rb)/(b-a));
  inp.style.marginLeft="calc("+L+")";inp.style.marginRight="calc("+R+")";inp.style.width="calc(100% - "+L+" - "+R+")"}
function colorLab(w,n,col){[...w.querySelectorAll(".lab")].forEach(l=>{if(l.textContent===fmt(n))l.style.color=col})}
// aritmética
const divisores=n=>{const d=[];for(let i=1;i<=n;i++)if(n%i===0)d.push(i);return d};
const factores=n=>{const f=[];let m=n;for(let p=2;p*p<=m;p++)while(m%p===0){f.push(p);m/=p}if(m>1)f.push(m);return f};
const esPrimo=n=>n>1&&factores(n).length===1;
const potencias=f=>{const c={};f.forEach(p=>c[p]=(c[p]||0)+1);return Object.keys(c).map(Number).sort((a,b)=>a-b).map(p=>c[p]>1?p+"<sup>"+c[p]+"</sup>":String(p)).join(" · ")};
const mcd=(a,b)=>b?mcd(b,a%b):a,mcm=(a,b)=>a/mcd(a,b)*b;
ir(0);
