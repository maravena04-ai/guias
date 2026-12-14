(function(){
const D=window.EJ,L="ABCD",root=document.getElementById("ej");
function mezcla(a){a=a.slice();for(let i=a.length-1;i>0;i--){const j=Math.floor(Math.random()*(i+1));[a[i],a[j]]=[a[j],a[i]]}return a}
let orden,n,res,sel,listo;
function inicio(){orden=mezcla(D.preguntas.map((p,i)=>({p,i,ops:mezcla(p.o.map((o,k)=>({t:o[0],f:o[1],k})))})));n=0;res=[];pinta()}
function pinta(){
  if(n>=orden.length)return final();
  const q=orden[n];sel=null;listo=false;
  root.innerHTML='<div class="barra"><i style="width:'+(n/orden.length*100)+'%"></i></div><div class="meta"><span>Pregunta '+(n+1)+' de '+orden.length+'</span><span>Correctas: '+res.filter(Boolean).length+'</span></div><div class="tarj"><div class="enun">'+q.p.e+'</div>'+q.ops.map((o,j)=>'<button class="op" data-j="'+j+'"><b>'+L[j]+'</b><span>'+o.t+'</span></button>').join("")+'<div id="ret"></div><div class="acc"><button class="btn" id="go" disabled>Comprobar</button></div></div>';
  root.querySelectorAll(".op").forEach(b=>b.onclick=()=>{if(listo)return;sel=+b.dataset.j;root.querySelectorAll(".op").forEach(x=>x.classList.toggle("sel",x===b));document.getElementById("go").disabled=false});
  document.getElementById("go").onclick=()=>listo?(n++,pinta()):comprueba();
}
function comprueba(){
  const q=orden[n],o=q.ops[sel],bien=o.k===0;listo=true;res.push(bien);
  root.querySelectorAll(".op").forEach((b,j)=>{b.disabled=true;if(q.ops[j].k===0)b.classList.add("ok");else if(j===sel)b.classList.add("mal")});
  const c=q.ops.findIndex(x=>x.k===0);
  document.getElementById("ret").innerHTML=bien?'<div class="ret ok"><b>¡Correcto!</b> '+q.p.x+'</div>':'<div class="ret mal"><b>No es correcta.</b> '+o.f+'<br><b>La respuesta es '+L[c]+'.</b> '+q.p.x+'</div>';
  const g=document.getElementById("go");g.textContent=n+1<orden.length?"Siguiente →":"Ver resultado";
}
function final(){
  const ok=res.filter(Boolean).length,mal=orden.filter((q,i)=>!res[i]);
  if(ok>=Math.ceil(orden.length*.6))try{const k="mpm_paes_avance2",a=JSON.parse(localStorage.getItem(k)||"{}");a[D.indice]=Object.assign({},a[D.indice],{e:true});localStorage.setItem(k,JSON.stringify(a))}catch(e){}
  root.innerHTML='<div class="tarj res"><h2>'+ok+' / '+orden.length+'</h2><p>'+(ok>=17?"¡Excelente dominio de la clase!":ok>=12?"Buen trabajo. Repasa las preguntas que fallaste.":"Te conviene repasar la presentación y la guía antes de intentarlo de nuevo.")+'</p>'+(mal.length?'<p><b>Para repasar:</b></p><ul class="lista">'+mal.map(q=>'<li>'+q.p.e+'<br><span style="color:var(--ok)">'+q.ops.find(x=>x.k===0).t+'</span> · '+q.p.x+'</li>').join("")+'</ul>':'')+'<div class="acc"><button class="btn" id="otra">Intentar de nuevo</button></div></div>';
  document.getElementById("otra").onclick=inicio;
}
inicio();
})();
