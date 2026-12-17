{
const $=s=>document.querySelector(s),$$=s=>[...document.querySelectorAll(s)];

// menú móvil
const menu=$('#menu'),nav=$('nav');
menu?.addEventListener('click',()=>{const o=nav.classList.toggle('open');menu.setAttribute('aria-expanded',o)});

// galería: filtros
const btns=$$('.filters button'),items=$$('.gal button');
btns.forEach(b=>b.addEventListener('click',()=>{
  btns.forEach(x=>x.setAttribute('aria-pressed',x===b));
  const c=b.dataset.c;items.forEach(i=>i.hidden=c!=='all'&&i.dataset.c!==c);
}));

// galería: visor
const lb=$('#lb');
if(lb){
  let cur=0;
  const vis=()=>items.filter(i=>!i.hidden);
  const show=i=>{const v=vis();cur=(i+v.length)%v.length;const it=v[cur];$('#lbi').src=it.querySelector('img').src;$('#lbi').alt=it.querySelector('img').alt;$('#lbc').textContent=it.querySelector('span').textContent};
  items.forEach(it=>it.addEventListener('click',()=>{show(vis().indexOf(it));lb.classList.add('open');$('#lbx').focus()}));
  const close=()=>lb.classList.remove('open');
  $('#lbx').addEventListener('click',close);
  $('#lbp').addEventListener('click',()=>show(cur-1));
  $('#lbn').addEventListener('click',()=>show(cur+1));
  lb.addEventListener('click',e=>{if(e.target===lb)close()});
  addEventListener('keydown',e=>{if(!lb.classList.contains('open'))return;if(e.key==='Escape')close();if(e.key==='ArrowLeft')show(cur-1);if(e.key==='ArrowRight')show(cur+1)});
}

// formulario de contacto: abre el correo con el mensaje listo
const f=$('#cf');
f?.addEventListener('submit',e=>{
  e.preventDefault();
  const d=new FormData(f);
  const body=`Nombre: ${d.get('nombre')}\nTeléfono: ${d.get('telefono')}\nCorreo: ${d.get('correo')}\nServicio: ${d.get('servicio')}\n\n${d.get('mensaje')}`;
  location.href=`mailto:ventasbillytec@hotmail.com?subject=${encodeURIComponent('Cotización: '+d.get('servicio'))}&body=${encodeURIComponent(body)}`;
  $('#fmsg').textContent='Se abrió su aplicación de correo con el mensaje listo. Si no se abrió, escríbanos a ventasbillytec@hotmail.com o llámenos al 3146-1119.';
});
}
