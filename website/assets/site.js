(function(){
  document.querySelectorAll('[data-copy]').forEach(function(b){b.addEventListener('click',function(){
    try{navigator.clipboard.writeText(b.getAttribute('data-copy'));b.textContent='Waa la koobiyeeyey ✓';}catch(e){}});});
  var f=document.querySelector('.filt');
  if(f){
    var list=document.getElementById('list');
    function apply(v){
      f.querySelectorAll('.chip').forEach(function(c){c.classList.toggle('on',c.getAttribute('data-f')===v);});
      list.querySelectorAll('.card').forEach(function(c){c.style.display=(!v||c.getAttribute('data-cat')===v)?'':'none';});
    }
    f.addEventListener('click',function(ev){var c=ev.target.closest('.chip');if(!c)return;var v=c.getAttribute('data-f');
      apply(v);try{history.replaceState(null,'',v?'?qayb='+v:location.pathname);}catch(e){}});
    var q=new URLSearchParams(location.search).get('qayb');if(q)apply(q);
  }
  var qi=document.getElementById('q');
  if(qi){
    var data=null,res=document.getElementById('res');
    var esc=function(s){return String(s||'').replace(/[&<>"]/g,function(c){return{'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c];});};
    var norm=function(s){return String(s||'').toLowerCase().normalize('NFKD').replace(/[\u0300-\u036f]/g,'');};
    function run(){
      if(!data)return;var t=norm(qi.value).split(/\s+/).filter(Boolean);
      if(!t.length){res.innerHTML='';return;}
      var hits=data.filter(function(a){var h=norm(a.t+' '+a.a+' '+a.c+' '+a.s);return t.every(function(w){return h.indexOf(w)>=0;});}).slice(0,60);
      res.innerHTML=hits.length?hits.map(function(a){return '<article class="card"><span class="cat">'+esc(a.c)+'</span><h3><a href="'+esc(a.p)+'">'+esc(a.t)+'</a></h3><p>'+esc(a.s)+'</p><div class="meta">'+esc(a.a)+' · Cadadka '+a.i+'aad</div></article>';}).join(''):'<p>Wax natiijo ah lama helin.</p>';
    }
    fetch('/search.json').then(function(r){return r.json();}).then(function(d){data=d;var q=new URLSearchParams(location.search).get('q');if(q){qi.value=q;}run();});
    qi.addEventListener('input',run);
  }
})();
