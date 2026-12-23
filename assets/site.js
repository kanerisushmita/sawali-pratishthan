const burger=document.querySelector('.burger'),nav=document.querySelector('.nav');
burger.addEventListener('click',()=>{const o=nav.classList.toggle('open');burger.setAttribute('aria-expanded',o);burger.textContent=o?'Close':'Menu'});

document.querySelectorAll('.copy').forEach(b=>b.addEventListener('click',async()=>{
  try{await navigator.clipboard.writeText(b.dataset.v);b.textContent='Copied'}
  catch{const r=document.createRange();r.selectNodeContents(b.parentElement.querySelector('dd'));const s=getSelection();s.removeAllRanges();s.addRange(r);b.textContent='Selected'}
  setTimeout(()=>b.textContent='Copy',1800)}));

const dlg=document.querySelector('dialog');
if(dlg){
  const items=[...document.querySelectorAll('.gal img')],big=dlg.querySelector('img');let i=0;
  const show=n=>{i=(n+items.length)%items.length;big.src=items[i].src;big.alt=items[i].alt};
  items.forEach((im,n)=>im.parentElement.addEventListener('click',()=>{show(n);dlg.showModal()}));
  dlg.querySelector('[data-prev]').onclick=()=>show(i-1);
  dlg.querySelector('[data-next]').onclick=()=>show(i+1);
  dlg.querySelector('[data-close]').onclick=()=>dlg.close();
  dlg.addEventListener('click',e=>{if(e.target===dlg)dlg.close()});
  dlg.addEventListener('keydown',e=>{if(e.key==='ArrowLeft')show(i-1);if(e.key==='ArrowRight')show(i+1)});
}

// Gentle fade-in on scroll. Content stays visible without JavaScript, when printing, or when the visitor prefers reduced motion.
if('IntersectionObserver' in window&&!matchMedia('(prefers-reduced-motion: reduce)').matches){
  const io=new IntersectionObserver(es=>es.forEach(x=>{if(x.isIntersecting){x.target.classList.add('in');io.unobserve(x.target)}}),{rootMargin:'0px 0px -5% 0px'});
  document.querySelectorAll('main h2,main .split>*,main .progs>li,main .strip img,main .gal button').forEach(el=>{
    if(el.parentElement.closest('.fade')||el.getBoundingClientRect().top<innerHeight)return;
    el.classList.add('fade');io.observe(el)});
}
