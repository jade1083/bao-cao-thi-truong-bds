(function(){
  var b=document.body,nut=document.querySelectorAll('.chon button'),o=document.querySelectorAll('.o');
  function co(){o.forEach(function(x){if(x.clientWidth)x.style.setProperty('--ti',x.clientWidth/1920)})}
  function xem(k){b.classList.toggle('chu',k==='chu');nut.forEach(function(n){n.setAttribute('aria-pressed',String(n.dataset.x===k))});co()}
  nut.forEach(function(n){n.addEventListener('click',function(){xem(n.dataset.x)})});
  if(/[?&]in=1/.test(location.search)){var s=document.createElement('style');s.textContent='main{max-width:none!important;padding:0!important}.o{width:1920px;border:0!important;border-radius:0!important}';document.head.appendChild(s);xem('chieu')}
  else xem(innerWidth<760?'chu':'chieu');
  addEventListener('resize',co);
})();
