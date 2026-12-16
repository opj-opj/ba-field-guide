(function(){
  'use strict';
  function $(id){return document.getElementById(id)}
  function all(sel,root){return [].slice.call((root||document).querySelectorAll(sel))}
  var app=$('app'), views=all('.view'), navLinks=all('.nav-i'), crumb=$('crumb');
  var side=$('side'), scrim=$('scrim'), menuBtn=$('menu-btn'), sideClose=$('side-close');
  var input=$('q'), results=$('results');
  var reduce=window.matchMedia&&window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  var store={get:function(k){try{return window.localStorage.getItem(k)}catch(_){return null}},set:function(k,v){try{window.localStorage.setItem(k,v)}catch(_){}}};
  var PK={};try{PK=JSON.parse(($('pickup-data')||{}).textContent||'{}')||{}}catch(_){}
  function norm(s){return (s||'').toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g,'').replace(/[\u2019']/g,"'")}
  function escapeHtml(s){return s.replace(/[&<>"]/g,function(c){return {'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]})}

  /* ---------- search index: every answer, plus the guided fixes ---------- */
  /* searchable text only: leave out related links, message chrome, buttons and footers */
  function bodyText(el){var c=el.cloneNode(true);all('.rel,.a-foot,.msg-h,.msg-f,.fx-btns,.pager,.fx-done',c).forEach(function(x){x.parentNode.removeChild(x)});return c.textContent||''}
  var INDEX=all('details.q').map(function(q){
    var v=q.closest('.view'), t=q.querySelector('.qt').textContent, num=q.querySelector('.qn').textContent;
    var ld=q.querySelector('.a .lead');return {lead:ld?ld.textContent.trim():'',href:'#'+q.id,title:t,num:num,sec:v.getAttribute('data-name'),cls:(v.className.match(/\bk(\d|ink)\b/)||[''])[0],icon:'',nt:norm(t+' '+(q.getAttribute('data-kw')||'')),nb:norm(q.querySelector('summary').textContent+' '+bodyText(q.querySelector('.a')))};
  });
  all('.view[id^="fix-"]').forEach(function(v){
    var t=v.querySelector('h1').textContent;
    INDEX.push({href:'#'+v.id,title:t,num:'Fix',sec:'Step-by-step fix',cls:(v.className.match(/\bk\d\b/)||[''])[0],icon:'',nt:norm(t+' fix troubleshoot'),nb:norm(bodyText(v))});
  });
  var uv=$('urgent');
  if(uv)INDEX.push({href:'#urgent',title:'Mission help and change requests',num:'Help',sec:'At your mission, running late, or packs won\u2019t scan',cls:'kurg',icon:'',nt:norm('urgent mission help change request change my mission late running late miss cancel move'),nb:norm(bodyText(uv))});
  var TOP=all('#top-questions .more-link, #top-questions .tq-t').length?all('#home .topq h2, #home .tq-t').map(function(el,k){
    var link=(el.closest('.tq').querySelector('.more-link')||{}).getAttribute('href');
    return {href:link,title:el.textContent,num:String(k+1),sec:'Asked most',cls:'k4',icon:'',nt:'',nb:''};
  }):[];
  (function(){var k=-1;TOP.forEach(function(d,i){if(d.title==='When will I get paid?')k=i});if(k>0){TOP.unshift(TOP.splice(k,1)[0])}TOP.forEach(function(d,i){d.num=String(i+1)})})();

  /* ---------- views and routing ---------- */
  var current=null;
  function viewFor(el){return el.classList.contains('view')?el:el.closest('.view')}
  function setView(v){
    views.forEach(function(x){x.hidden=x!==v});
    current=v.id;
    navLinks.forEach(function(a){
      var dv=a.getAttribute('data-view');
      var on=(dv===v.id)||(v.id==='home'&&dv==='home');
      if(on)a.setAttribute('aria-current','page');else a.removeAttribute('aria-current');
    });
    crumb.textContent=v.getAttribute('data-name')||'Home';
    var st=document.querySelector('.line-map [aria-current="page"]'),nv=document.querySelector('.side .nav');
    if(st&&nv&&getComputedStyle(side).visibility!=='hidden'&&!side.classList.contains('open')){var r=st.getBoundingClientRect(),rn=nv.getBoundingClientRect();if(r.top<rn.top+8||r.bottom>rn.bottom-40)nv.scrollTop+=r.top-rn.top-rn.height/2+r.height/2}
    all('.tb[data-tab]').forEach(function(t){if(t.getAttribute('data-tab')===v.id)t.setAttribute('aria-current','page');else t.removeAttribute('aria-current')});
  }
  function topOffset(){var t=document.querySelector('.topbar');return t?t.getBoundingClientRect().bottom:0}
  function scrollToEl(el){
    requestAnimationFrame(function(){
      var y=el.getBoundingClientRect().top+window.pageYOffset-topOffset()-14;
      window.scrollTo({top:Math.max(0,y),behavior:reduce?'auto':'smooth'});
    });
  }
  var firstVisit=!store.get('opz-welcomed');
  /* the training gate and its quiz were removed (OPJ 20 Nov); these keep routing as it was */
  var gate=null,gsAt='intro';
  function trained(){return {off:true}}
  function gateOk(){return true}
  function showGate(){}
  function hideGate(){}
  function route(){
    var id=decodeURIComponent(location.hash.slice(1))||(firstVisit&&$('welcome')?'welcome':'home');
    if(id==='read-first')id='top-questions';
    if(id==='your-week')id='week';
    var tlm=/^team-leaders\/([a-z]+)$/.exec(id);
    if(tlm){store.set('opz-city',tlm[1]);id='team-leaders';try{history.replaceState(null,'','#team-leaders')}catch(_){}if(typeof CITIES!=='undefined'&&CITIES.length)applyCity(tlm[1])}
    /* #city/<city>: open that city's pickup page and save it as their city. An unknown city just opens #city */
    var cym=/^city\/([a-z]+)$/.exec(id);
    if(cym){if(['copenhagen','aarhus','odense','aalborg'].indexOf(cym[1])>-1){store.set('opz-city',cym[1]);if(typeof CITIES!=='undefined'&&CITIES.length)applyCity(cym[1])}id='city';try{history.replaceState(null,'','#city')}catch(_){}}
    var oq=/^q(\d+)-(\d+)$/.exec(id);
    if(oq&&PK.old&&PK.old[oq[1]-1]){id=PK.old[oq[1]-1]+'-'+oq[2];try{history.replaceState(null,'','#'+id)}catch(_){}}
    if(PK.alias&&PK.alias[id]&&!$(id)){id=PK.alias[id];try{history.replaceState(null,'','#'+id)}catch(_){}}
    if(id==='train'&&!gate)id='home';
    if(id==='train'){showGate(trained()?'pass':(gsAt==='pass'?'intro':gsAt));return}
    var el=$(id);
    if(!el||!viewFor(el)){el=$('home');id='home'}
    var v=viewFor(el);
    if(!trained()&&!gateOk(v.id)){showGate(gsAt==='pass'?'intro':gsAt);return}
    hideGate();
    if(id==='welcome'){firstVisit=false;store.set('opz-welcomed','1')}
    if(current!==v.id||v.hidden)setView(v);
    closeDrawer();closeResults();
    /* Asked most is a section of Home: light up its own box, not Home's */
    navLinks.forEach(function(a){var dv=a.getAttribute('data-view');if(dv==='home-top'||dv==='home'){var on=(dv==='home-top')===(id==='top-questions')&&v.id==='home';if(on)a.setAttribute('aria-current','page');else a.removeAttribute('aria-current')}});
    if(el===v){top0();if(v.querySelector('.fixer'))resetFixer(v.querySelector('.fixer'));return}
    if(el.tagName==='DETAILS'){el.open=true;el.classList.remove('flash');void el.offsetWidth;el.classList.add('flash')}
    scrollToEl(el);
  }
  function top0(){try{window.scrollTo({top:0,left:0,behavior:'instant'})}catch(_){window.scrollTo(0,0)}}
  /* the browser jumps to #view on load (after this script runs); a whole view always opens at the top */
  window.addEventListener('load',function(){var h=decodeURIComponent(location.hash.slice(1));var el=h&&$(h);if(!h||(el&&el.classList.contains('view')))top0()});
  window.addEventListener('hashchange',route);
  document.addEventListener('click',function(e){
    var a=e.target.closest&&e.target.closest('a[href^="#"]');
    if(!a)return;
    var h=a.getAttribute('href');
    if(h==='#main')return;
    if(h===location.hash){e.preventDefault();route()}
  });
  route();

  /* ---------- drawer (phones) ---------- */
  function openDrawer(){side.classList.add('open');scrim.hidden=false;menuBtn.setAttribute('aria-expanded','true');document.documentElement.style.overflow='hidden';var nv=side.querySelector('.nav');if(nv)nv.scrollTop=0;var f=side.querySelector('.nav-i:not(.sr-home)')||side.querySelector('.nav-i');if(f)try{f.focus({preventScroll:true})}catch(_){f.focus()}}
  function closeDrawer(){if(!side.classList.contains('open'))return;side.classList.remove('open');scrim.hidden=true;menuBtn.setAttribute('aria-expanded','false');document.documentElement.style.overflow=''}
  menuBtn.addEventListener('click',openDrawer);
  sideClose.addEventListener('click',function(){closeDrawer();menuBtn.focus()});
  scrim.addEventListener('click',closeDrawer);

  /* ---------- instant search ---------- */
  function hl(text,words){
    var out=escapeHtml(text);
    words.forEach(function(w){
      if(w.length<2)return;
      var re=new RegExp('('+w.replace(/[.*+?^${}()|[\]\\]/g,'\\$&')+')','ig');
      out=out.replace(re,'<mark>$1</mark>');
    });
    return out;
  }
  function itemHtml(d,words,k,idp){
    return '<a class="res '+d.cls+'" role="option" id="'+(idp||'res-')+k+'" href="'+d.href+'" aria-selected="false">'+
      '<span class="res-n">'+escapeHtml(d.num)+'</span>'+
      '<span class="res-b"><span class="res-t">'+hl(d.title,words)+'</span>'+(d.lead?'<span class="res-a">'+escapeHtml(d.lead.length>112?d.lead.slice(0,110)+'\u2026':d.lead)+'</span>':'')+'<span class="res-s">'+escapeHtml(d.sec)+'</span></span></a>';
  }
  /* no dead ends (15 Dec): the closest answers always show, then the right person for the topic, with the question already in the message */
  function chanFor(raw){var q=canon(raw);
    if(/\b(pay|paid|payment\w*|payday|invoice\w*|bonus\w*|money|salary|bank|tax\w*|skat|su|refer\w*|manual)\b/.test(q))return 'app';
    if(/\b(pickup\w*|quiet|empty|noone|nobody|weather|rain\w*|spot)\b/.test(q))return 'group';
    return 'tl'}
  var CHAN={group:['your city\u2019s group chat','Copy and open the group chat'],tl:['your team leader','Copy and message my team leader'],app:['the Oppizi app chat','Copy for the Oppizi app chat']};
  function askHtml(raw){
    var ch=chanFor(raw),m='Hi! Quick question: '+raw;
    return '<div class="nf"><p class="nf-k">Still need a person?</p><p class="nf-t">This one goes to <b>'+CHAN[ch][0]+'</b>'+(ch==='tl'?'. If they can\u2019t help, the Oppizi app chat':'')+'. Your question is already in the message:</p><p class="nf-m">'+escapeHtml(m)+'</p>'
      +'<div class="nf-b"><button type="button" class="btn btn-primary btn-sm" data-nf-ask="'+ch+'"><span>'+CHAN[ch][1]+'</span></button><a class="btn btn-sm btn-ghost" href="#who-to-message">Who to message</a><a class="btn btn-sm btn-ghost" href="#index">A to Z index</a></div></div>';
  }
  function sendAsk(ch,m){
    if(ch==='group'){openGroup(m);return}
    copyText(m);var T=tlsOf(currentCity()).filter(function(t){return t.tel});
    if(ch==='tl'&&T.length){window.open(waLink(T[0].tel,m),'_blank','noopener');return}
    toast(ch==='tl'?'Message copied. Send it to your team leader. Pick your city to see their number.':'Message copied. Open the Oppizi app, go to the chat, paste it in and send.')}
  /* ---------- search (22 Oct): BAs type whole questions, misspell, and use their own words ("salary", "rain", "jacket").
     Both the question and every answer go through the same steps: one spelling for "pick up", "check in" and friends,
     filler words out, simple word endings off. Then a word can match exactly, by its start, by a known synonym or with one typo.
     Title words count most, then the answer's own search words, then the answer text. Rare words count for more. ---------- */
  var STOPW={};('a an the and or to of in on at for is it its i im ive id my me mine you your youre we us our do does did doing can could be been being are was were will would should shall have has had am if so as by with this that these those there their they them he him his she her hers what how when where why which who whom any some just only also than then too very about into from up out please hi hello hey thanks thank exactly get got gets getting one ok okay supposed suppose need want wanted know tell would like guys question questions anyone someone something thing things really still yet pls plz put work use'.split(' ')).forEach(function(w){STOPW[w]=1});
  var SYN=[['pay','paid','payment','payout','salary','wage','money','earn','earning','payday','paycheck','transfer'],
    ['rain','weather','wind','snow','storm','cold','wet','umbrella','raining'],['jacket','uniform','vest','clothe','clothing','hoodie','coat'],
    ['sick','unwell','ill','illness','fever'],['quit','leaving','leave','resign','stop'],['toilet','break','bathroom','loo','pause','rest','wc'],
    ['empty','nobody','noone','quiet','dead','people'],['cancel','move','change','reschedule','resched','swap'],['refer','referral','invite','friend'],
    ['late','delay','delayed'],['address','unit','storage','map','direction'],['qr','scan','code'],['login','password','log','signin'],
    ['bank','iban','revolut','lunar','account'],['book','booking','reserve'],['flyer','leaflet'],['help','urgent','emergency','problem'],
    ['tax','skat'],['police','security','guard'],['lost','lose','missing'],['shift','mission']];
  function canon(x){return norm(x).replace(/[‘’'`]/g,'').replace(/\bpick[\s-]*ups?\b/g,'pickup').replace(/\bcheck[\s-]*ins?\b/g,'checkin').replace(/\bcheck[\s-]*outs?\b/g,'checkout')
    .replace(/\bsign[\s-]*ups?\b/g,'signup').replace(/\blog[\s-]*in\b/g,'login').replace(/\bsign[\s-]*in\b/g,'signin').replace(/\bfirst[\s-]*time\b/g,'firsttime').replace(/\bno[\s-]*one\b/g,'noone').replace(/\bgroup[\s-]*chat\b/g,'groupchat').replace(/\bwont\b/g,'not').replace(/\b(doesnt|dont|didnt|cant|cannot|isnt|arent)\b/g,function(w){return w==='cant'||w==='cannot'?'cant':'not'})}
  function stem(w){if(w.length>5&&/ing$/.test(w))return w.slice(0,-3);if(w.length>4&&/ies$/.test(w))return w.slice(0,-3)+'y';if(w.length>4&&/(ed|es)$/.test(w)&&!/ss$/.test(w))return w.slice(0,-2);if(w.length>3&&/s$/.test(w)&&!/ss$/.test(w))return w.slice(0,-1);return w}
  function toks(x){return canon(x).split(/[^a-z0-9æøå]+/).filter(Boolean).map(stem)}
  function lev1(a,b){if(Math.abs(a.length-b.length)>1)return false;var i=0,j=0,e=0;while(i<a.length&&j<b.length){if(a[i]===b[j]){i++;j++;continue}if(++e>1)return false;if(a.length>b.length)i++;else if(b.length>a.length)j++;else{i++;j++}}return e+(a.length-i)+(b.length-j)<=1}
  var SYNI={};SYN.forEach(function(g){var gs=g.map(stem);gs.forEach(function(w){SYNI[w]=(SYNI[w]||[]).concat(gs.filter(function(x){return x!==w}))})});
  function wordHit(q,list){var best=0;for(var i=0;i<list.length;i++){var w=list[i];if(w===q)return 1;if(q.length>=3&&w.indexOf(q)===0&&best<.85)best=.85;else if(w.length>=4&&q.indexOf(w)===0&&best<.75)best=.75;else if(q.length>=5&&w.length>=4&&best<.6&&lev1(q,w))best=.6}return best}
  if($('who-to-message'))INDEX.push({boost:2,href:'#who-to-message',title:'Who to message',num:'Help',sec:'Group chat, then your team leader, then the app chat',cls:'kink',icon:'',nt:norm('who to message for what contact which chat app chat group chat team leader ask send post comms where to message'),nb:norm(bodyText($('who-to-message')))});
  if($('mission-card'))INDEX.push({boost:2,href:'#mission-card',title:'Your mission card',num:'Card',sec:'Everything for a mission on one screen',cls:'kink',icon:'',nt:norm('mission card cheat sheet summary screenshot before mission what to say check in check out quiet spot manual'),nb:''});
  if($('city'))INDEX.push({boost:2,href:'#city',title:'My city: pickup times and address',num:'City',sec:'Your city\u2019s pickups, address and team leader',cls:'kink',icon:'',nt:norm('my city pickup times schedule address storage unit team leader group chat'),nb:''});
  var EXTRAKW={'#fix-scan':'qr code scan not work broken','#fix-checkin':'cant checkin not work broken','#fix-login':'login password cant log in','#urgent':'urgent late running late cant checkin now emergency'};
  INDEX.forEach(function(d){var nt=d.nt||'',nT=norm(d.title);d.tT=toks(d.title);d.tK=toks((nt.indexOf(nT)===0?nt.slice(nT.length):nt)+' '+(EXTRAKW[d.href]||''));d.tB=toks(d.nb||'');d.tS=toks(d.sec||'');d.cT=canon(d.title);d.nC=d.tT.filter(function(w){return !STOPW[w]}).length||1});
  /* what the question is asking (4 Nov): whole-question patterns from the build, each pointing at one answer */
  var INTENTS=[];try{INTENTS=JSON.parse(($('intent-data')||{}).textContent||'[]').map(function(x){return {re:new RegExp(x[0]),href:x[1],w:x[2],not:x[3]?new RegExp(x[3]):null}})}catch(_){}
  function intentsFor(raw){var cq=' '+canon(raw).replace(/[^a-z0-9æøå ]+/g,' ').replace(/\s+/g,' ').trim()+' ',b={};INTENTS.forEach(function(it){if(it.re.test(cq)&&!(it.not&&it.not.test(cq)))b[it.href]=Math.max(b[it.href]||0,it.w)});return b}
  function search(raw){
    var boost=intentsFor(raw);
    var q=toks(raw).filter(function(w){return !STOPW[w]&&(w.length>1||/\d/.test(w))});
    if(!q.length)q=toks(raw);if(!q.length&&!Object.keys(boost).length)return {hits:[],words:[]};
    var alts=q.map(function(w){return [[w,1]].concat((SYNI[w]||[]).map(function(x){return [x,.8]}))});
    function tokScore(d,al){var best=0;al.forEach(function(p){var w=p[0],f=p[1],t=wordHit(w,d.tT),k=wordHit(w,d.tK),b=wordHit(w,d.tB),sc=f*Math.max(5*t,3*k,1*b)+f*(.5*wordHit(w,d.tS));if(sc>best)best=sc});return best}
    var N=INDEX.length,idf=alts.map(function(al){var df=0;INDEX.forEach(function(d){if(tokScore(d,al)>0)df++});return Math.log((N+1)/(df+1))+.3});
    var need=q.length<=2?q.length:Math.ceil(q.length*.5),phrase=raw.trim().split(/\s+/).length>1?canon(raw).replace(/[^a-z0-9æøå ]+/g,' ').replace(/\s+/g,' ').trim():'';
    function run(need){return INDEX.map(function(d){
      var m=0,sc=0,bo=boost[d.href]||0;alts.forEach(function(al,i){var x=tokScore(d,al);if(x>0){m++;sc+=x*idf[i]}});
      if(m<need&&!bo)return null;
      sc+=bo*3;
      if(q.length){sc+=3*(m/q.length);if(m===q.length)sc+=3}
      if(phrase&&d.cT.indexOf(phrase)>-1)sc+=6;
      sc+=1.5*Math.min(1,(q.length||1)/d.nC)+(d.boost&&q.length<=3?d.boost:0);
      return {d:d,s:sc};
    }).filter(Boolean).sort(function(a,b){return b.s-a.s}).slice(0,9)}
    var hits=run(need),loose=false;if(!hits.length&&q.length>1){hits=run(1).slice(0,3);loose=hits.length>0}
    return {hits:hits,words:q,loose:loose};
  }
  /* one search controller per box (28 Oct): the top bar, and the big box on Home. Each shows its results right under itself */
  function makeSearch(input,results,box,idp,place){
    var sel=-1,items=[],lastQ='';
    function render(){
      var raw=input.value.trim(), words=norm(raw).split(/\s+/).filter(Boolean), html='';lastQ=raw;
      if(!words.length){
        html='<p class="res-h">Top questions</p>'+TOP.map(function(d,k){return itemHtml(d,[],k,idp)}).join('');
      }else{
        var R=search(raw),hits=R.hits;words=R.words;
        html=hits.length?(R.loose?'<p class="res-h">No exact match. Closest answers</p>':'<p class="res-h">'+hits.length+(hits.length===9?'+':'')+' answers</p>')+hits.map(function(h,k){return itemHtml(h.d,words,k,idp)}).join('')+(R.loose?askHtml(raw):'')
          :'<p class="res-h">No exact match. Start with these</p>'+TOP.slice(0,3).map(function(d,k){return itemHtml(d,[],k,idp)}).join('')+askHtml(raw);
        if(hits.length&&!R.loose)html+='<p class="res-more"><span>Not what you need?</span><button type="button" class="nf-link" data-nf-ask="'+chanFor(raw)+'">Ask '+CHAN[chanFor(raw)][0]+'</button></p>';
      }
      results.innerHTML=html;if(place)place();results.hidden=false;input.setAttribute('aria-expanded','true');
      items=all('.res',results);sel=-1;
    }
    function close(){results.hidden=true;input.setAttribute('aria-expanded','false');input.removeAttribute('aria-activedescendant');sel=-1}
    function mark(k){items.forEach(function(x,i){x.setAttribute('aria-selected',i===k?'true':'false')});if(items[k]){items[k].scrollIntoView({block:'nearest'});input.setAttribute('aria-activedescendant',items[k].id)}}
    function go(h){close();input.value='';input.blur();if(h===location.hash)route();else location.hash=h}
    input.addEventListener('input',render);
    input.addEventListener('focus',render);
    input.addEventListener('keydown',function(e){
      if(e.key==='ArrowDown'){e.preventDefault();if(results.hidden)render();sel=Math.min(items.length-1,sel+1);mark(sel)}
      else if(e.key==='ArrowUp'){e.preventDefault();sel=Math.max(0,sel-1);mark(sel)}
      else if(e.key==='Enter'){var t=items[sel>-1?sel:0];if(t){e.preventDefault();go(t.getAttribute('href'))}}
      else if(e.key==='Escape'){if(input.value){input.value='';render()}else{close();input.blur()}}
    });
    results.addEventListener('click',function(e){
      var a=e.target.closest('.res');if(a){e.preventDefault();go(a.getAttribute('href'));return}
      var k=e.target.closest('[data-nf-ask]');if(k){e.preventDefault();var q=lastQ;close();input.blur();sendAsk(k.getAttribute('data-nf-ask')||'app','Hi! Quick question: '+q);return}
      var w=e.target.closest('a[href^="#"]');if(w){close();input.value='';input.blur()}
    });
    document.addEventListener('mousedown',function(e){if(!results.hidden&&!box.contains(e.target)&&!results.contains(e.target))close()});
    window.addEventListener('hashchange',function(){if(!results.hidden)close()});
    return {render:render,close:close,input:input,results:results};
  }
  var S1=makeSearch(input,results,$('searchbox'),'res-');
  function renderResults(){if(S1)S1.render()}
  function closeResults(){if(S1)S1.close();if(S2)S2.close()}
  /* Home: the big box. Its results sit straight under it, on top of the page (the hero clips anything inside it) */
  var bigIn=$('q-big'),bigRes=$('results-big'),S2=null;
  if(bigIn&&bigRes){
    document.body.appendChild(bigRes);
    var bigField=bigIn.closest('.search-big');
    var placeBig=function(){var r=bigField.getBoundingClientRect(),w=Math.min(Math.max(r.width,320),window.innerWidth-16);
      bigRes.style.top=(r.bottom+window.scrollY+8)+'px';bigRes.style.left=Math.max(8,Math.min(r.left,window.innerWidth-8-w))+window.scrollX+'px';bigRes.style.width=w+'px'};
    S2=makeSearch(bigIn,bigRes,$('searchbox-big'),'resb-',placeBig);
    window.addEventListener('resize',function(){if(!bigRes.hidden)placeBig()});
    /* on a phone, lift the box to the top so the keyboard doesn't cover the answers */
    bigIn.addEventListener('focus',function(){if(window.innerWidth<1024){var top=bigField.getBoundingClientRect().top+window.scrollY-(document.querySelector('.topbar')||{offsetHeight:60}).offsetHeight-12;
      if(Math.abs(window.scrollY-top)>8){window.scrollTo(0,top);placeBig()}}});
    if(window.innerWidth<440)bigIn.placeholder='Search, e.g. \u201cpickup\u201d';
  }
  function homeShowing(){var h=$('home');return h&&!h.hidden&&bigIn}
  document.addEventListener('keydown',function(e){
    var typing=/INPUT|TEXTAREA|SELECT/.test((document.activeElement||{}).tagName||'');
    if((e.key==='/'&&!typing)||((e.metaKey||e.ctrlKey)&&e.key.toLowerCase()==='k')){e.preventDefault();closeDrawer();var t=homeShowing()&&window.scrollY<400?bigIn:input;t.focus();t.select()}
    if(e.key==='Escape')closeDrawer();
  });
  all('[data-focus-search]').forEach(function(b){b.addEventListener('click',function(){window.scrollTo(0,0);input.focus()})});

  /* ---------- triage tabs ---------- */
  var tabs=all('[role="tab"]');
  function selectTab(t){
    var k=tabs.indexOf(t);
    tabs.forEach(function(x,i){var on=x===t;x.setAttribute('aria-selected',on?'true':'false');x.tabIndex=on?0:-1;x.classList.toggle('passed',i<k);$(x.getAttribute('aria-controls')).hidden=!on});
    var r=t.closest('.route');if(r)r.style.setProperty('--k',k);
  }
  tabs.forEach(function(t,i){
    t.addEventListener('click',function(){selectTab(t)});
    t.addEventListener('keydown',function(e){var d=e.key==='ArrowRight'?1:e.key==='ArrowLeft'?-1:0;if(d){e.preventDefault();var n=tabs[(i+d+tabs.length)%tabs.length];selectTab(n);n.focus()}});
  });
  if(tabs.length)selectTab(tabs.filter(function(t){return t.getAttribute('aria-selected')==='true'})[0]||tabs[0]);

  /* ---------- answers stay open (19 Nov): each topic reads like a page ---------- */
  all('details.q').forEach(function(d){d.open=true;d.addEventListener('toggle',function(){if(!d.open)d.open=true})});

  /* ---------- expand all ---------- */
  all('.expand-all').forEach(function(b){
    b.addEventListener('click',function(){
      var qs=all('details.q',viewFor(b)), open=!qs.every(function(q){return q.open});
      qs.forEach(function(q){q.open=open});
      b.querySelector('span').textContent=open?'Collapse all':'Expand all';
    });
  });

  /* ---------- guided fixes ---------- */
  function showStep(fx,k){
    var steps=all('.fx-step',fx);
    steps.forEach(function(s,i){s.hidden=i!==k});
    fx.querySelector('.fx-done').hidden=true;
    all('.fx-dot',fx).forEach(function(d,i){d.classList.toggle('on',i<=k)});
    fx.setAttribute('data-k',k);
  }
  function resetFixer(fx){showStep(fx,0)}
  all('.fixer').forEach(function(fx){
    fx.addEventListener('click',function(e){
      var b=e.target.closest('[data-fix]');if(!b)return;
      var k=+fx.getAttribute('data-k')||0, act=b.getAttribute('data-fix');
      if(act==='next'){showStep(fx,k+1)}
      else if(act==='prev'){showStep(fx,Math.max(0,k-1))}
      else if(act==='restart'){showStep(fx,0)}
      else if(act==='done'){all('.fx-step',fx).forEach(function(s){s.hidden=true});all('.fx-dot',fx).forEach(function(d){d.classList.add('on')});fx.querySelector('.fx-done').hidden=false}
      scrollToEl(fx);
    });
    resetFixer(fx);
  });

  /* ---------- copy helpers ---------- */
  function copy(text,btn,doneLabel){
    var label=btn.querySelector('span'), old=label?label.textContent:'';
    function ok(){btn.classList.add('done');if(label)label.textContent=doneLabel;btn.setAttribute('title',doneLabel);setTimeout(function(){btn.classList.remove('done');if(label)label.textContent=old},2200)}
    function fallback(){var ta=document.createElement('textarea');ta.value=text;ta.setAttribute('readonly','');ta.style.position='fixed';ta.style.opacity='0';document.body.appendChild(ta);ta.select();try{document.execCommand('copy');ok()}catch(_){if(label)label.textContent=text}document.body.removeChild(ta)}
    if(navigator.clipboard&&navigator.clipboard.writeText){navigator.clipboard.writeText(text).then(ok,fallback)}else fallback();
  }
  var shareBase=(app.getAttribute('data-share')||'').trim();
  all('.copy-link').forEach(function(b){
    b.addEventListener('click',function(e){
      e.preventDefault();e.stopPropagation();
      var base=shareBase||location.href.split('#')[0];
      copy(base+'#'+b.getAttribute('data-id'),b,'Link copied');
    });
  });
  /* an answer as plain text: question, lead, steps and lists, then the link. Leaves out pictures, ready-to-send messages and related links */
  function answerText(d){
    var out=[d.querySelector('.qt').textContent.trim(),''],base=shareBase||location.href.split('#')[0],tidy=function(x){return (x||'').replace(/\s+/g,' ').trim()},txt=function(e){return e.innerText||e.textContent};
    Array.prototype.forEach.call(d.querySelector('.a').children,function(el){
      if(el.matches('.rel,.a-foot,details,figure,.notif-fig,.fig,.paycalc,.pk,.pk2,.pk3,.pk4,.pd2,.tv-tl,.mchk,[data-payday],script'))return;
      if(el.tagName==='OL')Array.prototype.forEach.call(el.children,function(li,k){out.push((k+1)+'. '+tidy(txt(li)))});
      else if(el.tagName==='UL')Array.prototype.forEach.call(el.children,function(li){out.push('- '+tidy(txt(li)))});
      else if(el.classList.contains('lh')){out.push('');out.push(tidy(el.textContent).toUpperCase())}
      else{var t=tidy(txt(el));if(t)out.push(t)}
    });
    out.push('');out.push('Full answer: '+base+'#'+d.id);
    return out.join('\n').replace(/\n{3,}/g,'\n\n');
  }
  /* pay day calculator (4 Nov): a plain calculator. Pick the mission day on a month calendar (only real dates exist on it),
     read the pay day. Rule (OPJ 28 Oct): a Mon to Sun week is paid on the second Friday after it ends; the invoice shows the Wednesday before */
  (function(){
    var pk=document.querySelector('[data-payday]'); if(!pk)return;
    var DN=['Sunday','Monday','Tuesday','Wednesday','Thursday','Friday','Saturday'],MN=['January','February','March','April','May','June','July','August','September','October','November','December'];
    function mk(y,m,d){return new Date(y,m,d,12)}
    function parse(v){var p=(v||'').split('-');return p.length===3&&+p[0]>1900?mk(+p[0],+p[1]-1,+p[2]):null}
    function iso(d){return d.getFullYear()+'-'+('0'+(d.getMonth()+1)).slice(-2)+'-'+('0'+d.getDate()).slice(-2)}
    function add(d,n){return mk(d.getFullYear(),d.getMonth(),d.getDate()+n)}
    function gap(a,b){return Math.round((b-a)/864e5)}
    function today(){var n=new Date();return mk(n.getFullYear(),n.getMonth(),n.getDate())}
    function monday(d){return add(d,-((d.getDay()+6)%7))}
    function sh(d){return DN[d.getDay()].slice(0,3)+' '+d.getDate()+' '+MN[d.getMonth()].slice(0,3)}
    function lg(d){return DN[d.getDay()]+' '+d.getDate()+' '+MN[d.getMonth()]}
    function rel(n){return n===0?'Today':n===1?'Tomorrow':n>1?'In '+n+' days':n===-1?'Yesterday':(-n)+' days ago'}
    var q=function(x){return pk.querySelector(x)},grid=q('[data-pk-g]'),out=q('[data-pk-res]'),sel=today(),vy=sel.getFullYear(),vm=sel.getMonth();
    function result(){
      var t=today(),s=monday(sel),e=add(s,6),inv=add(e,10),pay=add(e,12),n=gap(t,pay),ni=gap(t,inv);
      out.innerHTML='<p class="pk4-for">Your mission on <b>'+lg(sel)+'</b> '+(n<0?'was':'is')+' paid on</p>'
        +'<p class="pk4-big">'+lg(pay)+'</p><p class="pk4-pill'+(n<0?' done':'')+'">'+rel(n)+'</p>'
        +'<dl class="pk4-dl"><div><dt>Your mission week</dt><dd>'+sh(s)+' to '+sh(e)+'</dd></div>'
        +'<div><dt>Invoice in the app</dt><dd>'+sh(inv)+(ni<0?'':', '+rel(ni).toLowerCase())+'</dd></div>'
        +'<div><dt>Money sent to your bank</dt><dd>'+sh(pay)+'</dd></div></dl>';
    }
    function month(focus){
      var first=mk(vy,vm,1),lead=(first.getDay()+6)%7,days=new Date(vy,vm+1,0).getDate(),t=iso(today()),si=iso(sel),h='';
      for(var k=0;k<lead;k++)h+='<span class="pk4-x" aria-hidden="true"></span>';
      for(var dd=1;dd<=days;dd++){var x=mk(vy,vm,dd),xi=iso(x),on=xi===si;
        h+='<button type="button" role="gridcell" class="pk4-d'+(on?' is-sel':'')+(xi===t?' is-today':'')+'" data-d="'+xi+'" tabindex="'+(on||(!sel||sel.getMonth()!==vm)&&dd===1?0:-1)+'" aria-pressed="'+on+'" aria-label="'+lg(x)+' '+vy+(xi===t?', today':'')+'">'+dd+'</button>'}
      grid.innerHTML=h;
      q('[data-pk-m]').textContent=MN[vm]+' '+vy;
      Array.prototype.forEach.call(pk.querySelectorAll('[data-pk-ago]'),function(b){b.setAttribute('aria-pressed',iso(add(today(),-(+b.getAttribute('data-pk-ago'))))===si?'true':'false')});
      if(focus){var f=grid.querySelector('.is-sel');if(f)f.focus({preventScroll:true})}
    }
    function pick(d,focus){sel=d;vy=d.getFullYear();vm=d.getMonth();month(focus);result()}
    grid.addEventListener('click',function(e){var b=e.target.closest('.pk4-d');if(b)pick(parse(b.getAttribute('data-d'))||sel,true)});
    grid.addEventListener('keydown',function(e){var k={ArrowLeft:-1,ArrowRight:1,ArrowUp:-7,ArrowDown:7}[e.key];if(!k)return;e.preventDefault();pick(add(sel,k),true)});
    q('[data-pk-prev]').addEventListener('click',function(){vm--;if(vm<0){vm=11;vy--}month()});
    q('[data-pk-next]').addEventListener('click',function(){vm++;if(vm>11){vm=0;vy++}month()});
    Array.prototype.forEach.call(pk.querySelectorAll('[data-pk-ago]'),function(b){b.addEventListener('click',function(){pick(add(today(),-(+b.getAttribute('data-pk-ago'))))})});
    pick(sel);
  })();
  /* pay days (19 Nov): a Monday-to-Sunday week is paid on the Friday two weeks later (12 days after its Sunday). The 400 DKK for 8 missions isn't shown here: it comes with the following week's pay */
  (function(){
    var DN=['Sunday','Monday','Tuesday','Wednesday','Thursday','Friday','Saturday'],MN=['January','February','March','April','May','June','July','August','September','October','November','December'];
    function mk(y,m,d){return new Date(y,m,d,12)}
    function add(d,n){return mk(d.getFullYear(),d.getMonth(),d.getDate()+n)}
    function today(){var n=new Date();return mk(n.getFullYear(),n.getMonth(),n.getDate())}
    function gap(a,b){return Math.round((b-a)/864e5)}
    function sh(d){return DN[d.getDay()].slice(0,3)+' '+d.getDate()+' '+MN[d.getMonth()].slice(0,3)}
    function lg(d){return DN[d.getDay()]+' '+d.getDate()+' '+MN[d.getMonth()]}
    function span(a,b){return a.getMonth()===b.getMonth()?a.getDate()+' to '+b.getDate()+' '+MN[b.getMonth()].slice(0,3):a.getDate()+' '+MN[a.getMonth()].slice(0,3)+' to '+b.getDate()+' '+MN[b.getMonth()].slice(0,3)}
    function rel(n){return n===0?'Today':n===1?'Tomorrow':'In '+n+' days'}
    function wk(a,b){return 'Mon '+a.getDate()+(a.getMonth()===b.getMonth()?'':' '+MN[a.getMonth()].slice(0,3))+' to Sun '+b.getDate()+' '+MN[b.getMonth()].slice(0,3)}
    var t=today(),mon=add(t,-((t.getDay()+6)%7)),f0=add(t,(5-t.getDay()+7)%7);
    var g=document.querySelector('[data-pn-g]');
    if(g){var h='';for(var k=0;k<3;k++){var F=add(f0,7*k),ws=add(F,-18),we=add(F,-12),bs=add(F,-11),be=add(F,-5),n=gap(t,F),tag=ws.getTime()===mon.getTime()?'This week\u2019s missions':add(ws,7).getTime()===mon.getTime()?'Last week\u2019s missions':'Missions';
      h+='<div class="pn-c'+(k===0?' is-next':'')+'"><p class="pn-k">'+(k===0?'Next pay day':'Pay day')+'<span>'+rel(n)+'</span></p><p class="pn-d">'+sh(F)+'</p>'
        +'<p class="pn-w"><small>'+tag+'</small><b>'+wk(ws,we)+'</b></p>'
        +'<p class="pn-x"><span>Invoice in the app</span><b>'+sh(add(F,-2))+'</b></p></div>'}
      g.innerHTML=h}
    var ph=document.querySelectorAll('[data-pay-this]');
    Array.prototype.forEach.call(ph,function(el){var we=add(mon,6),F=add(we,12);el.textContent='This week\u2019s missions ('+wk(mon,we)+') are paid on '+lg(F)+'.'});
    var pd=document.querySelector('[data-pd-live]');
    if(pd){var rows=pd.querySelectorAll('.pd2-r:not(.pd2-h)');
      Array.prototype.forEach.call(rows,function(r,ri){Array.prototype.forEach.call(r.querySelectorAll('.pd2-d'),function(c,ci){var d=add(mon,ri*7+ci);c.innerHTML=(d.getDate()===1&&!(ri===0&&ci===0)?'<small>'+MN[d.getMonth()].slice(0,3)+'</small>':'')+d.getDate()})});
      var we=add(mon,6),m=pd.querySelector('[data-pd-m]'),last=add(mon,20);if(m)m.textContent=MN[mon.getMonth()]===MN[last.getMonth()]?MN[mon.getMonth()]:MN[mon.getMonth()].slice(0,3)+' to '+MN[last.getMonth()].slice(0,3);
      var cap=pd.querySelector('[data-pd-cap]');if(cap)cap.innerHTML='<strong>This week, as an example:</strong> you do missions from Monday '+mon.getDate()+' to Sunday '+lg(we).replace(/^Sunday /,'')+'. Your invoice shows in the app on '+lg(add(we,10))+', and <strong>your missions are paid on '+lg(add(we,12))+'</strong>.';
      pd.setAttribute('aria-label','Example with this week: missions from Monday '+lg(mon).replace(/^Monday /,'')+' to Sunday '+lg(we).replace(/^Sunday /,'')+'. Invoice in the app on '+lg(add(we,10))+'. Missions paid on '+lg(add(we,12))+'.')}
  })();
  document.addEventListener('click',function(e){
    var b=e.target.closest&&e.target.closest('[data-tl-copy]');if(b){e.preventDefault();if(tlText)copy(tlText,b,'Copied');return}
    var cl=e.target.closest&&e.target.closest('[data-tln-clear]');if(cl){var t=cl.closest('[data-tln]');Array.prototype.forEach.call(t.querySelectorAll('input[type=checkbox]'),function(x){x.checked=false});tlnCount(t)}
  });
  function tlnCount(t){var n=t.querySelectorAll('input[type=checkbox]:checked').length,el=t.querySelector('[data-tln-n]');if(el)el.textContent=n}
  document.addEventListener('change',function(e){var t=e.target.closest&&e.target.closest('[data-tln]');if(t)tlnCount(t)});
  all('.copy-ans').forEach(function(b){
    b.addEventListener('click',function(e){e.preventDefault();e.stopPropagation();copy(answerText(b.closest('details.q')),b,'Answer copied')});
  });
  all('[data-copy]').forEach(function(b){
    b.addEventListener('click',function(e){e.preventDefault();copy(b.getAttribute('data-copy'),b,b.classList.contains('msg-copy')?'Copied. Now paste it':'Copied')});
  });

  if(window.innerWidth<440)input.placeholder='Search…';

  /* ---------- your city: remembered on this device, used for pickups, group chats and messages ---------- */
  var CITIES=[];try{CITIES=JSON.parse(($('city-data')||{}).textContent||'[]')}catch(_){}
  function cityById(id){for(var i=0;i<CITIES.length;i++)if(CITIES[i].id===id)return CITIES[i];return null}
  var toastT;
  function toast(msg){var t=$('toast');if(!t)return;t.textContent=msg;t.hidden=false;clearTimeout(toastT);toastT=setTimeout(function(){t.hidden=true},4200)}
  function mapsUrl(c){return 'https://www.google.com/maps/search/?api=1&query='+encodeURIComponent((c.place?c.place+', ':'')+c.addr)}
  function cardHtml(c){
    if(!c)return '<p class="cc-empty">Pick your city to see its pickup times, address and group chat.</p>';
    var tlf=tlCall(c,null), nx=nextSlot(c), wk=slotsFor(c,8);
    var h='<p class="cc-title">Pickups in '+escapeHtml(c.name)+'</p>';
    var sch=weekViewHtml(c);
    h+=noticesHtml(c)+(sch||'<p class="cc-empty">'+escapeHtml(tlf)+' posts the pickup times in the '+escapeHtml(c.name)+' group chat.</p>');
    if(c.addr)h+='<p class="cc-addr"><b>'+escapeHtml(c.place||'Pickup')+(c.unit?', '+escapeHtml(c.unit):'')+'</b>'+escapeHtml(c.addr)+' <a href="'+mapsUrl(c)+'" target="_blank" rel="noopener">Open in Maps</a></p>';
    tlsOf(c).forEach(function(t,i,l){h+='<div class="cc-tl"><span>Team leader</span><b>'+escapeHtml(t.name)+'</b>'+(t.tel?'<a href="'+waLink(t.tel,'')+'" target="_blank" rel="noopener">WhatsApp</a><a href="tel:'+escapeHtml(t.tel)+'">Call '+escapeHtml(t.show||t.tel)+'</a>':'')+'</div>'});
    h+='<div class="cc-acts"><a class="btn btn-primary btn-sm" href="#" data-group-open>'+ICON_WA+'<span>Open the '+escapeHtml(c.name)+' group chat</span></a><a class="btn btn-sm" href="#city">All of '+escapeHtml(c.name)+'’s info</a></div>';
    h+=noneHtml();
    return h;
  }
  var ICON_WA=(document.querySelector('.send svg, [data-pf-send] svg')||{outerHTML:''}).outerHTML;
  var ICON_TEL=(document.querySelector('.urg-foot svg')||{outerHTML:''}).outerHTML;
  var ICON_THUMB='<svg class="i" viewBox="0 0 24 24" aria-hidden="true"><path d="M7 10v12"/><path d="M15 5.88 14 10h5.83a2 2 0 0 1 1.92 2.56l-2.33 8A2 2 0 0 1 17.5 22H4a2 2 0 0 1-2-2v-8a2 2 0 0 1 2-2h2.76a2 2 0 0 0 1.79-1.11L12 2a3.13 3.13 0 0 1 3 3.88Z"/></svg>';
  var ICON_CALX='<svg class="i" viewBox="0 0 24 24" aria-hidden="true"><rect x="3" y="4" width="18" height="18" rx="2"/><path d="M16 2v4M8 2v4M3 10h18M10 14l4 4M14 14l-4 4"/></svg>';
  var ICON_CHEV='<svg class="i cc-none-c" viewBox="0 0 24 24" aria-hidden="true"><path d="m9 18 6-6-6-6"/></svg>';
  /* App chat hours: live "Online now / Offline now", in Danish time, with days off from the build */
  var OPJ={start:540,end:1050,away:[]};try{OPJ=JSON.parse(($('opj-data')||{}).textContent||'')||OPJ}catch(_){}
  var WD=['Sunday','Monday','Tuesday','Wednesday','Thursday','Friday','Saturday'];
  function dkNow(){
    var o={};try{new Intl.DateTimeFormat('en-GB',{timeZone:'Europe/Copenhagen',year:'numeric',month:'2-digit',day:'2-digit',hour:'2-digit',minute:'2-digit',hourCycle:'h23'}).formatToParts(new Date()).forEach(function(p){o[p.type]=p.value})}catch(_){var n=new Date();o={year:n.getFullYear(),month:n.getMonth()+1,day:n.getDate(),hour:n.getHours(),minute:n.getMinutes()}}
    return {d:new Date(Date.UTC(+o.year,+o.month-1,+o.day)),m:(+o.hour%24)*60+(+o.minute)}
  }
  function ymd(d){return d.toISOString().slice(0,10)}
  function awayLabel(d){var k=ymd(d);for(var i=0;i<(OPJ.away||[]).length;i++)if(OPJ.away[i][0]===k)return OPJ.away[i][1]||k;return null}
  function workDay(d){var w=d.getUTCDay();return w>0&&w<6&&!awayLabel(d)}
  function dayLabel(d,ahead){if(ahead===0)return 'today';if(ahead===1)return 'tomorrow';if(ahead<7)return WD[d.getUTCDay()];return WD[d.getUTCDay()]+' '+d.getUTCDate()+' '+d.toLocaleString('en-GB',{month:'long',timeZone:'UTC'})}
  function opjState(){
    var n=dkNow(),today=n.d,fmt=function(m){var h=Math.floor(m/60),mm=m%60;return (h%12||12)+':'+(mm<10?'0':'')+mm+' '+(h<12?'AM':'PM')};
    var st={on:false,off:!!awayLabel(today),startT:fmt(OPJ.start),endT:fmt(OPJ.end),notice:null};
    if(workDay(today)&&n.m>=OPJ.start&&n.m<OPJ.end){st.on=true}
    else{for(var i=(workDay(today)&&n.m<OPJ.start)?0:1;i<30;i++){var d=new Date(today.getTime()+i*864e5);if(workDay(d)){st.back=dayLabel(d,i);st.backShort=i===0?'today':WD[d.getUTCDay()].slice(0,3);break}}}
    for(var j=1;j<7;j++){var dd=new Date(today.getTime()+j*864e5),lab=awayLabel(dd);if(lab){st.notice='Heads-up: replies in the app chat may be slower on '+lab+'.';break}}
    return st;
  }
  function renderOpj(){
    var s=opjState();
    all('[data-opj-status]').forEach(function(el){
      var short=el.hasAttribute('data-short'),t;
      if(s.on)t=short?'App chat answered until '+s.endT:'The app chat is answered now, until '+s.endT+'.';
      else if(short)t='App chat '+(s.off?'quieter today':'closed')+(s.backShort?', back '+s.backShort+' '+s.startT:'');
      else t=(s.off?'Replies in the app chat may be slower today':'The app chat is closed now')+(s.back?', back '+s.back+' at '+s.startT:'')+'. Need help now? Ask your team leader.';
      var tt=el.querySelector('.oh-t');if(tt)tt.textContent=t;
      el.classList.toggle('is-on',s.on);el.classList.toggle('is-off',!s.on);el.hidden=false;
    });
    all('[data-opj-away]').forEach(function(el){el.textContent=s.notice||'';el.hidden=!s.notice});
    /* Can't check in? (26 Nov) Tag the path that applies right now: Monday to Friday in app chat hours, or weekends and out of hours (Danish time) */
    var dn=dkNow(),wd=dn.d.getUTCDay(),inH=wd>0&&wd<6&&dn.m>=OPJ.start&&dn.m<OPJ.end;
    all('[data-ci-when]').forEach(function(el){var on=(el.getAttribute('data-ci-when')==='day')===inH;el.classList.toggle('is-now',on);var t=el.querySelector('.cix-now');if(t)t.hidden=!on});
  }
  function waLink(tel,text){return 'https://wa.me/'+String(tel).replace(/\D/g,'')+(text?'?text='+encodeURIComponent(text):'')}
  function firstName(n){return String(n||'').split(' ')[0]}
  /* team leaders (29 Oct): a city can have more than one. Each pickup in the sheet can say who runs it */
  function tlsOf(c){if(!c)return [];if(c.tls&&c.tls.length)return c.tls;return c.tl?[{name:c.tl,tel:c.tl_tel||'',show:c.tl_show||''}]:[]}
  function andList(l){return l.length<2?(l[0]||''):l.slice(0,-1).join(', ')+' and '+l[l.length-1]}
  function whoText(r){return r&&r.who&&r.who.length?andList(r.who.map(function(t){return firstName(t.name)})):''}
  /* the name to use in a sentence: the person running that pickup, the only team leader, or "your team leader" */
  function tlCall(c,r){var w=whoText(r);if(w)return w;var l=tlsOf(c);return l.length===1?firstName(l[0].name):'your team leader'}
  function matchTL(c,raw){
    var parts=String(raw||'').split(/\s*(?:\/|\+|&|,|\band\b|\bog\b)\s*/i).filter(function(x){return x.trim()}),L=tlsOf(c),out=[];
    for(var i=0;i<parts.length;i++){
      var v=norm(parts[i]).replace(/[^a-z ]/g,'').trim();if(!v)return null;
      var hits=L.filter(function(t){var full=norm(t.name).replace(/[^a-z ]/g,'').trim(),f=full.split(' ')[0];return v===full||v===f||(v.length>=3&&f.indexOf(v)===0)||(v.length>=5&&lev1(v,f))});
      if(hits.length!==1)return null;if(out.indexOf(hits[0])<0)out.push(hits[0]);
    }
    return out.length?out:null;
  }
  function pickerHtml(){return '<div class="city-pick">'+CITIES.map(function(x){return '<button type="button" class="cp-b" data-city="'+x.id+'" aria-pressed="false">'+escapeHtml(x.name)+'</button>'}).join('')+'</div>'}
  /* every ready-to-send message: the Oppizi app chat (copy, then paste in the app), your team leader, or your city's group chat */
  var ICON_CHAT='<svg class="i" viewBox="0 0 24 24" aria-hidden="true"><path d="M3 20l1.3-3.9A9 9 0 1 1 7.7 19.3L3 20"/></svg>';
  function sendHtml(box,c){
    var t=box.getAttribute('data-msg')||'', rec=box.getAttribute('data-rec')||'app', urg=box.getAttribute('data-urgent')==='1';
    var app='<button type="button" class="send-o'+(rec==='app'?' is-rec':'')+'" data-send-app>'+ICON_CHAT+'<b>Oppizi app chat</b><span>Copy, then paste it in the app</span></button>';
    if(!c)return '<p class="send-l">Where to send it</p><div class="send-b">'+app+'</div><p class="send-l">Or pick your city for your team leader and group chat:</p>'+pickerHtml();
    var TL=tlsOf(c).filter(function(x){return x.tel});
    var h='<p class="send-l">Where to send it</p><div class="send-b'+(TL.length>1?' n4':'')+'">'
      +'<button type="button" class="send-o'+(rec==='group'?' is-rec':'')+'" data-send-group>'+ICON_WA+'<b>Group chat</b><span>'+escapeHtml(c.name)+' team</span></button>'
      +TL.map(function(x){return '<a class="send-o'+(rec==='tl'?' is-rec':'')+'" href="'+waLink(x.tel,t)+'" target="_blank" rel="noopener">'+ICON_WA+'<b>'+escapeHtml(firstName(x.name))+'</b><span>Team leader</span></a>'}).join('')+app+'</div>';
    if(urg&&TL.length)h+='<p class="send-l">Or call your team leader</p><div class="send-c">'+TL.map(function(x){return '<a class="btn btn-sm" href="tel:'+escapeHtml(x.tel)+'">'+ICON_TEL+'<span>Call '+escapeHtml(firstName(x.name))+'</span></a>'}).join('')+'</div>';
    h+='<p class="send-n">The app chat and the group chat can\u2019t fill in a message for you, so we copy it: paste it in and send.</p>';
    return h;
  }
  /* pickup times: mark the next one coming up */
  var DAYS=['sunday','monday','tuesday','wednesday','thursday','friday','saturday'];
  function mins(t){var m=/^(\d{1,2}):(\d{2})\s*(AM|PM)$/i.exec(String(t).trim());if(!m)return null;var h=+m[1]%12;if(/pm/i.test(m[3]))h+=12;return h*60+(+m[2])}
  function nextPickup(c){
    var now=new Date(),d=now.getDay(),cur=now.getHours()*60+now.getMinutes(),best=null;
    (c.pickups||[]).forEach(function(s,i){var di=DAYS.indexOf(String(s[0]).toLowerCase()),a=mins(s[1]),b=mins(s[2]);if(di<0||a===null||b===null)return;
      var ahead=(di-d+7)%7;if(ahead===0&&cur>=b)ahead=7;var key=ahead*1440+a;if(!best||key<best.key)best={key:key,i:i,ahead:ahead,live:ahead===0&&cur>=a&&cur<b}});
    return best;
  }
  function bookUntil(){var n=new Date();n.setHours(12,0,0,0);var add=(8-n.getDay())%7||7;n.setDate(n.getDate()+add+7);return n}
  function renderBookUntil(){var d=bookUntil();var txt='Right now, that means booking through to Monday '+d.getDate()+' '+d.toLocaleString('en-GB',{month:'long'})+'.';all('[data-book-until]').forEach(function(el){el.textContent=txt;el.hidden=false})}
  var NOSLOT=(function(){var q=all('details.q').filter(function(d){return /None of the pickup times work/.test(d.querySelector('.qt').textContent)})[0];return q?'#'+q.id:'#contact'})();

  /* ---------- v2: pickup times. Dated rows (a sheet, or this week's group-chat times) plus set weekly times, all in Danish time ---------- */
  var MONTHS=['January','February','March','April','May','June','July','August','September','October','November','December'];
  var DOW=['sun','mon','tue','wed','thu','fri','sat'],MON3=['jan','feb','mar','apr','may','jun','jul','aug','sep','oct','nov','dec'];
  var SHEET=null;
  /* times: 3:00 PM, 3pm, 15:00, 15.00, 15:00:00 */
  function parseT(t){t=String(t||'').trim().toLowerCase().replace(/\s+/g,'');var m=/^(\d{1,2})(?:[:.](\d{2}))?(?::\d{2})?(am|pm)?$/.exec(t);if(!m)return null;var h=+m[1],mm=+(m[2]||0);if(m[3]){h=h%12;if(m[3]==='pm')h+=12}if(h>23||mm>59)return null;return h*60+mm}
  function mkDate(day,mon,y){if(mon<0||mon>11||day<1||day>31)return null;if(y===null){var t=dkNow().d.getTime(),ty=new Date(t).getUTCFullYear(),best=null;[ty-1,ty,ty+1].forEach(function(yy){var v=Date.UTC(yy,mon,day);if(best===null||Math.abs(v-t)<Math.abs(best-t))best=v});return {d:best}}return {d:Date.UTC(y,mon,day)}}
  /* days: "Every Monday" (weekly), 2026-10-16, 16/10/2026, 16.10, "Thu 16 Oct 2026", "16 Oct", "Oct 16" */
  function parseDay(s){
    s=String(s||'').trim().toLowerCase().replace(/\.$/,'');if(!s)return null;
    var w=/^(?:every\s+)?(sun|mon|tue|wed|thu|fri|sat)[a-z]*$/.exec(s);if(w)return {wd:DOW.indexOf(w[1])};
    var m=/^(\d{4})-(\d{1,2})-(\d{1,2})/.exec(s);if(m)return {d:Date.UTC(+m[1],m[2]-1,+m[3])};
    m=/^(\d{1,2})[\/.\-](\d{1,2})(?:[\/.\-](\d{2,4}))?$/.exec(s);
    if(m){var a=+m[1],b=+m[2],y=m[3]?+m[3]:null;if(y!==null&&y<100)y+=2000;return b>12&&a<=12?mkDate(b,a-1,y):mkDate(a,b-1,y)}
    s=s.replace(/^(sun|mon|tue|wed|thu|fri|sat)[a-z]*[,.\s]+/,'');
    m=/^(\d{1,2})[\/.\-](\d{1,2})(?:[\/.\-](\d{2,4}))?$/.exec(s);
    if(m){var a2=+m[1],b2=+m[2],y2=m[3]?+m[3]:null;if(y2!==null&&y2<100)y2+=2000;return b2>12&&a2<=12?mkDate(b2,a2-1,y2):mkDate(a2,b2-1,y2)}
    m=/^(\d{1,2})(?:st|nd|rd|th)?[\s\-]+([a-z]{3})[a-z]*\.?(?:[\s\-,]+(\d{2,4}))?$/.exec(s);
    if(m&&MON3.indexOf(m[2])>-1){var yy=m[3]?+m[3]:null;if(yy!==null&&yy<100)yy+=2000;return mkDate(+m[1],MON3.indexOf(m[2]),yy)}
    m=/^([a-z]{3})[a-z]*\.?\s+(\d{1,2})(?:st|nd|rd|th)?(?:,?\s+(\d{4}))?$/.exec(s);
    if(m&&MON3.indexOf(m[1])>-1)return mkDate(+m[2],MON3.indexOf(m[1]),m[3]?+m[3]:null);
    return null;
  }
  function parseD(d){var x=parseDay(d);return x&&x.d!==undefined?x.d:null}
  function fmtT(m){var h=Math.floor(m/60),mm=m%60;return (h%12||12)+':'+(mm<10?'0':'')+mm+' '+(h<12?'AM':'PM')}
  /* one model for both sources: weekly rows plus dated rows (a dated row replaces the weekly one on that day, or cancels it) */
  function rowsFor(c){
    var b=builtIn(c),x=SHEET&&SHEET.pickups[c.id];if(!x)return b;
    return {weekly:x.weekly||[],extra:x.extra||[],instead:x.instead||[],cancel:x.cancel||[],date:x.date||[]};
  }
  function builtIn(c){
    return {weekly:c.weekly?(c.pickups||[]).map(function(p){return {wd:DOW.indexOf(String(p[0]).slice(0,3).toLowerCase()),s:parseT(p[1]),e:parseT(p[2]),note:''}}):[],
            extra:(PK.dated||[]).filter(function(r){return r[0]===c.id}).map(function(r){return {d:parseD(r[1]),s:parseT(r[2]),e:parseT(r[3]),note:r[4]||''}}),instead:[],cancel:[],date:[]};
  }
  /* a week runs Monday to Sunday. "Instead" rows replace that week's set times; extras add; cancelled rows strike a slot through */
  function weekOf(d){var wd=new Date(d).getUTCDay();return d-((wd+6)%7)*864e5}
  function slotsFor(c,days){
    var t0=dkNow().d.getTime(),src=rowsFor(c),out=[],inst={},dated={};
    (src.instead||[]).forEach(function(r){if(r.d!==null)inst[weekOf(r.d)]=1});
    (src.date||[]).forEach(function(r){if(r.d!==null)dated[r.d]=1});
    for(var i=0;i<days;i++){
      var d=t0+i*864e5,wd=new Date(d).getUTCDay(),day=[];
      if(dated[d])(src.date||[]).forEach(function(r){if(r.d===d&&r.s!==null)day.push({d:d,s:r.s,e:r.e,note:r.note||'',dated:true,who:r.who||null})});
      else if(inst[weekOf(d)])(src.instead||[]).forEach(function(r){if(r.d===d&&r.s!==null)day.push({d:d,s:r.s,e:r.e,note:r.note||'',who:r.who||null})});
      else (src.weekly||[]).forEach(function(p){if(p.wd===wd&&p.s!==null)day.push({d:d,s:p.s,e:p.e,note:p.note||'',weekly:true,who:p.who||null})});
      (src.extra||[]).forEach(function(r){if(r.d===d&&r.s!==null)day.push({d:d,s:r.s,e:r.e,note:r.note||'',extra:true,who:r.who||null})});
      /* a cancelled row strikes its pickup through. If that pickup isn't listed on its own row, the cancelled row still shows, so nobody turns up for it */
      (src.cancel||[]).forEach(function(x){if(x.d!==d)return;var hit=false;day.forEach(function(sl){if(x.s===null||x.s===sl.s){sl.cancelled=true;hit=true}});
        if(!hit&&x.s!==null&&x.s!==undefined)day.push({d:d,s:x.s,e:x.e===undefined?null:x.e,note:'',dated:true,cancelled:true,who:x.who||null})});
      out=out.concat(day);
    }
    return out.sort(function(a,b){return a.d-b.d||a.s-b.s});
  }
  /* the card: the set weekly schedule first, then any changes the team leader has made (extra, this week only, cancelled) */
  function shortDate(d){var x=new Date(d);return WD[x.getUTCDay()].slice(0,3)+' '+x.getUTCDate()+' '+MONTHS[x.getUTCMonth()].slice(0,3)}
  function tRange(s,e){return s===null||s===undefined?'All day':fmtT(s)+(e!==null&&e!==undefined?' to '+fmtT(e):'')}
  function schedHtml(c,withNext){
    var src=rowsFor(c),nx=withNext?nextSlot(c):null,t0=dkNow().d.getTime(),t1=t0+14*864e5,h='';
    var nxLabel=nx?(daysAway(nx)===0?'today':daysAway(nx)===1?'tomorrow':shortDate(nx.d)):'';
    var wk=(src.weekly||[]).slice().sort(function(a,b){return ((a.wd+6)%7)-((b.wd+6)%7)||a.s-b.s});
    if(wk.length)h+='<p class="sc-k">Every week</p><ul class="cc-slots">'+wk.map(function(p){
      var isNx=nx&&nx.weekly&&nx.s===p.s&&new Date(nx.d).getUTCDay()===p.wd;
      return '<li'+(isNx?' class="is-next"':'')+'><b>'+WD[p.wd]+'</b><span>'+tRange(p.s,p.e)+(isNx?'<em class="sc-next">Next: '+nxLabel+'</em>':'')+'</span></li>'}).join('')+'</ul>';
    var ch=[],weeks={};
    (src.instead||[]).forEach(function(r){if(r.d>=t0&&r.d<t1){ch.push({d:r.d,s:r.s,e:r.e,note:r.note,tag:'This week only'});weeks[weekOf(r.d)]=1}});
    (src.extra||[]).forEach(function(r){if(r.d>=t0&&r.d<t1)ch.push({d:r.d,s:r.s,e:r.e,note:r.note,who:r.who,tag:'Extra'})});
    (src.date||[]).forEach(function(r){if(r.d>=t0&&r.d<t1){var wn=new Date(r.d).getUTCDay(),was=(src.weekly||[]).filter(function(p){return p.wd===wn}),
        same=was.some(function(p){return p.s===r.s&&(p.e===r.e||r.e===null)}),gone=was.filter(function(p){return !(src.date||[]).some(function(q){return q.d===r.d&&q.s===p.s})});
      if(same&&!r.note&&!(r.who&&r.who.length))return;
      ch.push({d:r.d,s:r.s,e:r.e,note:r.note,who:r.who,tag:!wk.length?'':same?'Note':was.length?'New time':'Extra',was:!same&&gone.length?'Instead of the usual '+gone.map(function(p){return fmtT(p.s)}).join(' and '):''})}});
    (src.cancel||[]).forEach(function(x){if(x.d>=t0&&x.d<t1)ch.push({d:x.d,s:x.s,e:x.e===undefined?null:x.e,tag:'Cancelled',cancelled:true})});
    if(ch.length){
      ch.sort(function(a,b){return a.d-b.d||(a.s||0)-(b.s||0)});
      h+='<p class="sc-k">'+(wk.length?'Changes':'Coming up')+'</p>';
      Object.keys(weeks).sort().forEach(function(w){h+='<p class="sc-ov">Different times in the week of '+shortDate(+w)+'. They replace the usual times for that week only.</p>'});
      h+='<ul class="cp-list cp-list-sm">'+ch.map(function(r){
        var isNx=nx&&!r.cancelled&&nx.d===r.d&&nx.s===r.s,d=new Date(r.d);
        return '<li class="cp-li'+(r.cancelled?' is-cancelled':'')+(isNx?' is-next':'')+'"><span class="cp-d"><b>'+(daysAway(r)===0?'Today':WD[d.getUTCDay()].slice(0,3))+'</b><small>'+d.getUTCDate()+' '+MONTHS[d.getUTCMonth()].slice(0,3)+'</small></span><span class="cp-t">'+tRange(r.s,r.e)+(r.was?'<small>'+r.was+'</small>':'')+(whoText(r)&&!r.cancelled?'<small class="cp-who">with '+escapeHtml(whoText(r))+'</small>':'')+(r.note?'<small>'+escapeHtml(r.note)+'</small>':'')+'</span>'+((isNx||r.tag)?'<span class="cp-tag">'+(isNx?'Next':r.tag)+'</span>':'')+'</li>'}).join('')+'</ul>';
    }
    return h;
  }
  function stateOf(r){var n=dkNow(),t0=n.d.getTime(),e=(r.e===null||r.e===undefined)?r.s+60:r.e;if(r.d<t0||(r.d===t0&&n.m>=e))return 'past';if(r.d===t0&&n.m>=r.s)return 'now';return 'soon'}
  function nextSlot(c){var l=slotsFor(c,15);for(var i=0;i<l.length;i++)if(!l[i].cancelled&&stateOf(l[i])!=='past')return l[i];return null}
  function daysAway(r){return Math.round((r.d-dkNow().d.getTime())/864e5)}
  function dateLong(r){var d=new Date(r.d);return WD[d.getUTCDay()]+' '+d.getUTCDate()+' '+MONTHS[d.getUTCMonth()]}
  function dayName(r){var k=daysAway(r);return k===0?'Today':k===1?'Tomorrow':dateLong(r)}
  function relText(r){
    var st=stateOf(r);if(st==='now')return 'Happening now, until '+fmtT(r.e);
    var k=daysAway(r);
    if(k===0){var m=r.s-dkNow().m,hh=Math.floor(m/60),mm=m%60;if(hh>=3)mm=0;return 'Starts in '+(hh?hh+' hr'+(hh>1?'s':''):'')+(hh&&mm?' ':'')+(mm?mm+' min':'')}
    if(k===1)return '';return 'In '+k+' days';
  }
  function liHtml(r,nx){
    var st=stateOf(r),d=new Date(r.d),tag=r.cancelled?'Cancelled':st==='past'?'Done':st==='now'?'Now':(nx&&r.d===nx.d&&r.s===nx.s?'Next':'');
    return '<li class="cp-li is-'+st+(tag==='Next'?' is-next':'')+(r.cancelled?' is-cancelled':'')+'"><span class="cp-d"><b>'+(daysAway(r)===0?'Today':WD[d.getUTCDay()].slice(0,3))+'</b><small>'+d.getUTCDate()+' '+MONTHS[d.getUTCMonth()].slice(0,3)+'</small></span><span class="cp-t">'+fmtT(r.s)+(r.e!==null&&r.e!==undefined?' to '+fmtT(r.e):'')+(r.note&&!r.cancelled?'<small>'+escapeHtml(r.note)+'</small>':'')+'</span>'+(tag?'<span class="cp-tag">'+tag+'</span>':'')+'</li>';
  }
  function starText(c){return 'The week’s pickup times are pinned in the '+escapeHtml(c.name)+' group chat, and your team leader posts a pickup notice on the day or the day before.'}
  function goingHtml(c){var tlf=escapeHtml(tlCall(c,null));return '<p class="cc-going">'+ICON_THUMB+'<span><b>Booked your missions? Pick your pickup.</b> When '+tlf+' posts the pickup notice, on the day or the day before, give it a thumbs up so they know you’re coming. <b>Just joined the group?</b> You’ll see the message history, and the week’s pickup times are pinned at the top. Don’t see them? Message '+tlf+' directly.</span></p>'}
  function noneHtml(){return '<a class="cc-none" href="'+NOSLOT+'">'+ICON_CALX+'<span class="cc-none-t"><b>Can’t make any of these times?</b><small>Plan your week around one first. If you genuinely can’t, tell your team leader as early as you can.</small></span>'+ICON_CHEV+'</a>'}
  function noticesFor(c){
    var t0=dkNow().d.getTime(),list=SHEET?SHEET.notices:(PK.notices||[]);
    return list.filter(function(n){var u=parseD(n[1]);if(u===null&&n[1])return false;return (n[0]==='all'||(c&&n[0]===c.id))&&(u===null||u>=t0)});
  }
  function noticesHtml(c){var l=noticesFor(c);if(!l.length)return '';return '<div class="ntc"><p class="ntc-k">'+ICON_BELL+'From your team leader</p><ul>'+l.map(function(n){return '<li>'+escapeHtml(n[2])+'</li>'}).join('')+'</ul></div>'}
  var ICON_BELL='<svg class="i" viewBox="0 0 24 24" aria-hidden="true"><path d="M10 5a2 2 0 1 1 4 0 7 7 0 0 1 4 6v3a4 4 0 0 0 2 3H4a4 4 0 0 0 2-3v-3a7 7 0 0 1 4-6"/><path d="M9 17v1a3 3 0 0 0 6 0v-1"/></svg>';
  var ICON_PIN='<svg class="i" viewBox="0 0 24 24" aria-hidden="true"><path d="M9 11a3 3 0 1 0 6 0 3 3 0 0 0-6 0"/><path d="M17.657 16.657l-4.243 4.243a2 2 0 0 1-2.827 0l-4.244-4.243a8 8 0 1 1 11.314 0z"/></svg>';
  function weeklyOn(c,r){var wd=new Date(r.d).getUTCDay();return (rowsFor(c).weekly||[]).some(function(p){return p.wd===wd})}
  function slotTag(c,r,nx){
    if(r.cancelled)return 'Cancelled';
    if(nx&&r.d===nx.d&&r.s===nx.s)return stateOf(r)==='now'?'Now':'Next';
    var hasWeekly=(rowsFor(c).weekly||[]).length>0;
    if(r.dated)return !hasWeekly?'':weeklyOn(c,r)?'New time':'Extra';
    return r.extra&&hasWeekly?'Extra':'';
  }
  function slotLi(c,r,nx){
    var d=new Date(r.d),tag=slotTag(c,r,nx);
    return '<li class="cp-li'+(tag==='Next'?' is-next':'')+(tag==='Now'?' is-now':'')+(r.cancelled?' is-cancelled':'')+(tag==='New time'||tag==='Extra'?' is-changed':'')+'"><span class="cp-d"><b>'+(daysAway(r)===0?'Today':WD[d.getUTCDay()].slice(0,3))+'</b><small>'+d.getUTCDate()+' '+MONTHS[d.getUTCMonth()].slice(0,3)+'</small></span><span class="cp-t">'+tRange(r.s,r.e)+(whoText(r)&&!r.cancelled?'<small class="cp-who">with '+escapeHtml(whoText(r))+'</small>':'')+(r.note&&!r.cancelled?'<small>'+escapeHtml(r.note)+'</small>':'')+'</span>'+(tag?'<span class="cp-tag">'+tag+'</span>':'')+'</li>';
  }
  /* the next two weeks as real dates, with any change from the sheet already applied */
  /* week by week (25 Nov): one week at a time, one line per day with that day's pickup times. Arrows move between weeks.
     Team leaders' own notes in the sheet (offboarding, cleaning, extra pickups) are theirs, so BAs don't see them here */
  var WKSEL=null;
  var ICON_L='<svg class="i" viewBox="0 0 24 24" aria-hidden="true"><path d="M15 6l-6 6 6 6"/></svg>',ICON_R='<svg class="i" viewBox="0 0 24 24" aria-hidden="true"><path d="M9 6l6 6-6 6"/></svg>';
  function cRange(s,e){if(e===null||e===undefined)return fmtT(s);var a=fmtT(s),b=fmtT(e);return (s<720)===(e<720)?a.replace(/ (AM|PM)$/,'')+'\u2013'+b:a+'\u2013'+b}
  function weekViewHtml(c){
    var W7=7*864e5,w0=weekOf(dkNow().d.getTime()),nx=nextSlot(c);
    var all=slotsFor(c,21).filter(function(r){return r.cancelled?r.d>=dkNow().d.getTime():stateOf(r)!=='past'});
    var maxK=0;all.forEach(function(r){var k=Math.round((weekOf(r.d)-w0)/W7);if(k>maxK&&k<=2)maxK=k});
    var auto=nx?Math.min(2,Math.round((weekOf(nx.d)-w0)/W7)):0,k=WKSEL===null?auto:Math.max(0,Math.min(maxK,WKSEL)),ws=w0+k*W7;
    var list=all.filter(function(r){return weekOf(r.d)===ws}),days={};
    list.forEach(function(r){(days[r.d]=days[r.d]||[]).push(r)});
    var h='<div class="wv" data-wv-k="'+k+'"><div class="wv-h"><button type="button" class="wv-a" data-wv="-1" aria-label="Previous week"'+(k<=0?' disabled':'')+'>'+ICON_L+'</button>'
      +'<p class="wv-t" aria-live="polite"><b>'+(k===0?'This week':k===1?'Next week':'Week after next')+'</b><small>'+shortDate(ws)+' to '+shortDate(ws+6*W7/7)+'</small></p>'
      +'<button type="button" class="wv-a" data-wv="1" aria-label="Next week"'+(k>=maxK?' disabled':'')+'>'+ICON_R+'</button></div>';
    var keys=Object.keys(days).sort();
    if(!keys.length)return h+'<p class="wv-none">No pickups posted for this week yet. Check the pinned message in the '+escapeHtml(c.name)+' group chat.</p></div>';
    h+='<ul class="wv-l">'+keys.map(function(d){var rs=days[d].sort(function(a,b){return a.s-b.s}),dd=new Date(+d),ag=daysAway(rs[0]);
      return '<li class="wv-d'+(ag===0?' is-today':'')+'"><span class="wv-day"><b>'+(ag===0?'Today':ag===1?'Tomorrow':WD[dd.getUTCDay()])+'</b><small>'+dd.getUTCDate()+' '+MONTHS[dd.getUTCMonth()].slice(0,3)+'</small></span><span class="wv-ts">'
        +rs.map(function(r){var isNx=nx&&!r.cancelled&&nx.d===r.d&&nx.s===r.s,now=isNx&&stateOf(r)==='now',w=whoText(r);
          return '<span class="wv-c'+(r.cancelled?' is-x':'')+(isNx?' is-next':'')+'"><span class="wv-tm"><b>'+cRange(r.s,r.e)+'</b></span>'
            +(r.cancelled?'<em>Cancelled</em>':isNx?'<em>'+(now?'Now':'Next')+'</em>':'')+(w&&!r.cancelled?'<small class="wv-who">with '+escapeHtml(w)+'</small>':'')+'</span>'}).join('')+'</span></li>'}).join('')+'</ul>';
    return h+'<p class="wv-f">Come any time within the pickup window.</p></div>';
  }
  document.addEventListener('click',function(e){var a=e.target.closest&&e.target.closest('[data-wv]');if(!a||a.disabled)return;e.preventDefault();var box=a.closest('[data-wv-k]');WKSEL=Math.max(0,(+box.getAttribute('data-wv-k'))+(+a.getAttribute('data-wv')));renderPickups()});
  function weeksHtml(c,nx){
    var w0=weekOf(dkNow().d.getTime()),W={},h='';
    slotsFor(c,14).forEach(function(r){if(!r.cancelled&&stateOf(r)==='past')return;var w=weekOf(r.d);if(w>w0+7*864e5)return;(W[w]=W[w]||[]).push(r)});
    Object.keys(W).sort().forEach(function(k){var w=+k;h+='<p class="cy-wl">'+(w===w0?'This week':'Next week')+'<small>'+shortDate(w)+' to '+shortDate(w+6*864e5)+'</small></p><ul class="cp-list">'+W[k].map(function(r){return slotLi(c,r,nx)}).join('')+'</ul>'});
    return h||'<p class="cp-none">No pickup times posted yet. Check the pinned message in the group chat.</p>';
  }
  var ICON_PINMSG='<svg class="i" viewBox="0 0 24 24" aria-hidden="true"><path d="M12 17v5"/><path d="M9 10.76a2 2 0 0 1-1.11 1.79l-1.78.9A2 2 0 0 0 5 15.24V16a1 1 0 0 0 1 1h12a1 1 0 0 0 1-1v-.76a2 2 0 0 0-1.11-1.79l-1.78-.9A2 2 0 0 1 15 10.76V7a1 1 0 0 1 1-1 2 2 0 0 0 0-4H8a2 2 0 0 0 0 4 1 1 0 0 1 1 1z"/></svg>';
  function cityPageHtml(c){
    if(!c)return '<div class="cp-empty"><p class="cp-ek">Which city are you doing missions in?</p><p>Pick it once and we’ll remember it on this device.</p>'+pickerHtml()+'</div>';
    var tlf=escapeHtml(tlCall(c,null)),TLS=tlsOf(c),multi=TLS.length>1,nx=nextSlot(c),h=noticesHtml(c);
    h+='<div class="cy-top"><div class="cp-next cy-next'+(nx&&stateOf(nx)==='now'?' is-now':'')+'"><p class="cp-k">Next pickup</p>';
    h+=nx?'<p class="cp-day">'+dayName(nx)+'</p><p class="cp-time">'+tRange(nx.s,nx.e)+'</p>'+(daysAway(nx)<2?'<p class="cy-date">'+dateLong(nx)+'</p>':'')+(relText(nx)?'<p class="cp-rel"><span class="cp-dot"></span>'+relText(nx)+'</p>':'')+(whoText(nx)?'<p class="cp-nn cp-who-n">With '+escapeHtml(whoText(nx))+'</p>':'')
          :'<p class="cp-day cp-day-sm">No upcoming pickups posted yet</p><p class="cp-nn">Check the pinned message in the '+escapeHtml(c.name)+' group chat.</p>';
    h+='<p class="cp-place">'+ICON_PIN+'<span><b>'+escapeHtml(c.place||'Pickup')+(c.unit?', '+escapeHtml(c.unit):'')+'</b>'+escapeHtml(c.addr||'')+' <a href="'+mapsUrl(c)+'" target="_blank" rel="noopener">Open in Maps</a></span></p></div>';
    h+='<div class="cy-sched"><p class="cp-wk">Pickup times</p>'+weekViewHtml(c)+'<p class="cy-pin">'+ICON_PINMSG+'<span>The week’s times are also pinned in the '+escapeHtml(c.name)+' group chat.</span></p></div>';
    h+='<div class="cy-how"><p class="cp-wk">How to get your packs</p><ol class="cy-steps">'
      +'<li><b>Book your missions first</b><span>Your packs are matched to the missions you’ve booked.</span></li>'
      +(multi?'<li><b>Tell your team leader you’re coming</b><span>Give the pickup notice a thumbs up. It’s posted on the day or the day before.</span></li>'
         +'<li><b>Message them when you arrive</b><span>Each pickup above says who’s running it. They’ll come and meet you.</span></li>'
        :'<li><b>Tell '+tlf+' you’re coming</b><span>Give the pickup notice a thumbs up. It’s posted on the day or the day before.</span></li>'
         +'<li><b>Message '+tlf+' when you arrive</b><span>They’ll come and meet you.</span></li>')
      +'<li><b>Scan every pack before you leave</b><span>Into the Pickup tab in the app. No scan, no check-in.</span></li></ol></div></div>';
    h+='<div class="cy-contact'+(multi?' n3':'')+'">'+TLS.map(function(t){return '<div class="cy-c"><p class="cp-wk">'+(multi?'Team leader':'Your team leader')+'</p><p class="cy-n">'+escapeHtml(t.name)+'</p><div class="cy-acts">'+(t.tel?'<a class="btn btn-sm btn-primary" href="'+waLink(t.tel,'')+'" target="_blank" rel="noopener">'+ICON_WA+'<span>WhatsApp '+escapeHtml(firstName(t.name))+'</span></a><a class="btn btn-sm" href="tel:'+escapeHtml(t.tel)+'">'+ICON_TEL+'<span>Call '+escapeHtml(t.show||t.tel)+'</span></a>':'')+'</div></div>'}).join('')
      +'<div class="cy-c"><p class="cp-wk">Group chat</p><p class="cy-n">'+escapeHtml(c.name)+' team</p><div class="cy-acts"><a class="btn btn-sm" href="#" data-group-open>'+ICON_WA+'<span>Open the group chat</span></a></div><p class="cy-x"><b>Just joined?</b> You’ll see the message history, and this week’s pickup times are pinned at the top. Don’t see them? Message '+tlf+' directly.</p></div></div>';
    h+=noneHtml();
    return h;
  }
  /* team leader page: their sheet, this week as the team sees it, and the Monday post written from the sheet */
  var tlText='';
  function tlWeek(){var t0=dkNow().d.getTime(),wd=new Date(t0).getUTCDay(),mon=weekOf(t0),nxt=wd===6||wd===0;if(nxt)mon+=7*864e5;return {s:mon,e:mon+6*864e5,next:nxt}}
  var tlNotice='';
  function noticeText(c,r,where){
    var d=new Date(r.d),k=daysAway(r),dd=('0'+d.getUTCDate()).slice(-2)+'.'+('0'+(d.getUTCMonth()+1)).slice(-2)+'.'+d.getUTCFullYear();
    var when=k===0?'today, '+dd:k===1?'tomorrow, '+dd:'on '+WD[d.getUTCDay()]+', '+dd;
    return '\uD83D\uDCE6 PACK PICKUP NOTICE\nHi Guys! Pickup is available '+when+', at '+tRange(r.s,r.e)+' at '+(c.unit?c.unit+', ':'')+(c.place||'')+'.\n\nThe pickup time is a window, so you can come anytime within that hour. If you\u2019re coming to collect packs, please react \uD83D\uDC4D to this message so I know to expect you. I will wait for you at '+(where||'[where you\u2019ll wait]')+'.';
  }
  function renderNotice(c){
    var box=document.querySelector('[data-tl-notice]');if(!box)return;
    var sel=box.querySelector('[data-tln-pick]'),wh=box.querySelector('[data-tln-where]'),out=box.querySelector('[data-tln-t]');
    if(!c){sel.innerHTML='';out.textContent='Pick your city at the top of this page.';tlNotice='';return}
    var up=slotsFor(c,9).filter(function(r){return !r.cancelled&&stateOf(r)!=='past'}).slice(0,8),keep=sel.value;
    sel.innerHTML=up.map(function(r,i){var d=new Date(r.d);return '<option value="'+r.d+'|'+r.s+'">'+(daysAway(r)===0?'Today':daysAway(r)===1?'Tomorrow':WD[d.getUTCDay()].slice(0,3)+' '+d.getUTCDate()+' '+MONTHS[d.getUTCMonth()].slice(0,3))+', '+tRange(r.s,r.e)+(whoText(r)?', '+escapeHtml(whoText(r)):'')+'</option>'}).join('');
    if(keep&&up.some(function(r){return r.d+'|'+r.s===keep}))sel.value=keep;
    var w=store.get('opz-tl-where-'+c.id);if(wh.getAttribute('data-c')!==c.id){wh.value=w||'';wh.setAttribute('data-c',c.id)}
    var r=up.filter(function(x){return x.d+'|'+x.s===sel.value})[0]||up[0];
    if(!r){out.textContent='No upcoming pickups in your sheet yet.';tlNotice='';return}
    tlNotice=noticeText(c,r,wh.value.trim());out.textContent=tlNotice;
  }
  document.addEventListener('change',function(e){if(e.target.matches&&e.target.matches('[data-tln-pick]'))renderNotice(currentCity())});
  document.addEventListener('input',function(e){if(e.target.matches&&e.target.matches('[data-tln-where]')){var c=currentCity();if(c)store.set('opz-tl-where-'+c.id,e.target.value);renderNotice(c)}});
  document.addEventListener('click',function(e){var b=e.target.closest&&e.target.closest('[data-tln-copy]');if(b){e.preventDefault();if(tlNotice)copy(tlNotice,b,'Copied')}});
  function syncHtml(c){
    var x=c&&SYNC[c.id];if(!x)return '';
    if(x.st==='checking')return '<p class="tl-sync is-wait"><i></i><span>Checking your sheet\u2026</span></p>';
    if(x.st==='live'){var d=new Date(x.at),h=d.getHours(),m=d.getMinutes(),t=(h%12||12)+':'+(m<10?'0':'')+m+' '+(h<12?'AM':'PM');
      return '<p class="tl-sync is-ok"><i></i><span><b>Connected to your sheet.</b> Read at '+t+' ('+x.rows+' row'+(x.rows===1?'':'s')+'). Changes show here within a few minutes: refresh to check.</span></p>'
        +(x.unknown&&x.unknown.length?'<p class="tl-sync is-warn"><i></i><span><b>'+x.unknown.length+' upcoming row'+(x.unknown.length===1?' has a name':'s have a name')+' in Type that isn\u2019t one of your team leaders</b>: '+x.unknown.slice(0,4).map(function(b){return '\u201c'+escapeHtml(b)+'\u201d'}).join(', ')+'. '+(x.unknown.length===1?'It shows':'They show')+' without a name. Use '+escapeHtml(andList(tlsOf(c).map(function(t){return firstName(t.name)})).replace(' and ',' or '))+'.</span></p>':'')
        +(tlsOf(c).length>1?(function(){var n=slotsFor(c,14).filter(function(r){return !r.cancelled&&stateOf(r)!=='past'&&!whoText(r)}).length;return n?'<p class="tl-sync is-info"><i></i><span><b>'+n+' pickup'+(n===1?'':'s')+' in the next 2 weeks '+(n===1?'has':'have')+' no name in Type yet.</b> Add who\u2019s running '+(n===1?'it':'each one')+', so BAs know who to message when they arrive.</span></p>':''})():'')
        +(x.bad&&x.bad.length?'<p class="tl-sync is-warn"><i></i><span><b>'+x.bad.length+' row'+(x.bad.length===1?'':'s')+' couldn\u2019t be read</b>, so '+(x.bad.length===1?'it isn\u2019t':'they aren\u2019t')+' showing: '+x.bad.slice(0,4).map(function(b){return '\u201c'+escapeHtml(b)+'\u201d'}).join(', ')+'. Use dates like Fri 23 Oct and times like 3:00 PM.</span></p>':'')}
    if(x.st==='cached')return '<p class="tl-sync is-warn"><i></i><span><b>Can\u2019t reach your sheet right now.</b> Showing what it said the last time it was read.</span></p>';
    return '<p class="tl-sync is-bad"><i></i><span><b>Not connected.</b> The guide can\u2019t read your sheet, so your team sees the old times. The sheet\u2019s General access needs to be \u201cAnyone with the link: Viewer\u201d. Tell the Oppizi team.</span></p>';
  }
  function renderTL(c){
    renderNotice(c);
    all('[data-tl-sync]').forEach(function(el){el.innerHTML=syncHtml(c)});
    var root=$('team-leaders');if(!root)return;
    var live=root.getAttribute('data-live')||'';
    all('[data-tl-sheet]').forEach(function(a){var on=c&&a.getAttribute('data-tl-sheet')===c.id;a.hidden=!!c&&!on;a.classList.toggle('is-on',!!on)});
    var nm=weekOf(dkNow().d.getTime())+7*864e5;
    all('#team-leaders [data-ex]').forEach(function(el){el.textContent=shortDate(nm+(+el.getAttribute('data-ex'))*864e5)});
    all('#team-leaders [data-tl-goal]').forEach(function(el){el.hidden=!c||el.getAttribute('data-tl-goal')!==c.id});
    var gn=root.querySelector('[data-tl-goal-none]');if(gn)gn.hidden=!!c;
    var wk=root.querySelector('[data-tl-week]'),post=root.querySelector('[data-tl-post]'),pt=root.querySelector('[data-tl-post-t]');
    if(!c){wk.innerHTML='<p class="cp-none">Pick your city at the top of this page.</p>';post.hidden=true;tlText='';return}
    var W=tlWeek(),nx=nextSlot(c),sl=slotsFor(c,15).filter(function(r){return r.d>=W.s&&r.d<=W.e});
    wk.innerHTML='<p class="cy-wl">'+(W.next?'Next week':'This week')+' in '+escapeHtml(c.name)+'<small>'+shortDate(W.s)+' to '+shortDate(W.e)+'</small></p>'+(sl.length?'<ul class="cp-list">'+sl.map(function(r){return slotLi(c,r,nx)}).join('')+'</ul>':'<p class="cp-none">No pickups in your sheet for this week yet.</p>');
    var act=sl.filter(function(r){return !r.cancelled});
    post.hidden=false;
    if(!act.length){tlText='';pt.textContent='Add this week’s pickups to your sheet, then refresh this page. Your post appears here.';return}
    var place=(c.place||'')+(c.unit?', '+c.unit:'')+(c.addr?' ('+c.addr+')':'');
    tlText='Hi team! Pickups '+(W.next?'next':'this')+' week at '+place+':\n'
      +act.map(function(r){var d=new Date(r.d);return WD[d.getUTCDay()].slice(0,3)+' '+d.getUTCDate()+' '+MONTHS[d.getUTCMonth()].slice(0,3)+', '+tRange(r.s,r.e)+(whoText(r)?', with '+whoText(r):'')}).join('\n')
      +'\n\nBook your missions in the app first: your packs are matched to the missions you’ve booked. On the day or the day before each pickup '+(tlsOf(c).length>1?'we’ll':'I’ll')+' post a pickup notice: give it a thumbs up if you’re coming. Please plan ahead and come to one of these. Can’t make any of them? Let '+(tlsOf(c).length>1?'us':'me')+' know as early as you can.'
      +(live?'\n\nAll the times are in the guide too: '+live+'#city':'');
    pt.textContent=tlText;
  }
  function miniHtml(c){
    if(!c)return '<div class="cmini-e"><p><b>Pick your city</b> to see its pickup times here.</p>'+pickerHtml()+'</div>';
    var nx=nextSlot(c);
    return '<a class="cmini-a" href="#city"><span class="cmini-k">Next pickup in '+escapeHtml(c.name)+'</span><span class="cmini-w">'+(nx?dayName(nx)+', '+fmtT(nx.s)+' to '+fmtT(nx.e):'No upcoming pickups posted yet')+'</span>'+(nx&&relText(nx)?'<span class="cmini-r">'+relText(nx)+'</span>':'')+'<span class="cmini-p">'+escapeHtml(c.place||'')+(c.unit?', '+escapeHtml(c.unit):'')+(nx&&whoText(nx)?' \u00b7 with '+escapeHtml(whoText(nx)):'')+'</span><span class="cmini-go">All pickup times and your team leader'+ICON_CHEV+'</span></a>';
  }
  function intentNext(c){
    if(!c)return '<span>Pick your city to see your next pickup</span>'+ICON_CHEV;
    var nx=nextSlot(c);return '<span><small>Next pickup in '+escapeHtml(c.name)+'</small><b>'+(nx?dayName(nx)+', '+fmtT(nx.s):'No upcoming pickups posted yet')+'</b></span>'+ICON_CHEV;
  }
  /* the sidebar's field pass: your city's next pickup, like a ticket */
  function passHtml(c){
    if(!c)return '<div class="pass-top pass-e"><span class="pass-k">Your city</span><span class="pass-q">Pick it once, and your next pickup shows here.</span>'+pickerHtml()+'</div>';
    var nx=nextSlot(c),rel=nx?relText(nx):'',now=nx&&stateOf(nx)==='now';
    var h='<a class="pass-top'+(now?' is-now':'')+'" href="#city"><span class="pass-k"><span>Next pickup</span><span class="pass-city">'+ICON_PIN+escapeHtml(c.name)+'</span></span>';
    h+=nx?'<span class="pass-day">'+(daysAway(nx)<2?dayName(nx):shortDate(nx.d))+'</span><span class="pass-time">'+fmtT(nx.s)+'<small> to '+fmtT(nx.e===null||nx.e===undefined?nx.s+60:nx.e)+'</small></span>'+(rel?'<span class="pass-rel"><i></i>'+rel+'</span>':'')
         :'<span class="pass-day pass-day-sm">No pickups posted yet</span><span class="pass-time"><small>Check the '+escapeHtml(c.name)+' group chat</small></span>';
    h+='</a><div class="pass-stub"><a href="#" data-group-open>'+ICON_WA+'<span>Group chat</span></a><a href="#city"><span>All times</span>'+ICON_CHEV+'</a></div>';
    return h;
  }
  function renderPickups(){
    var c=currentCity();
    all('[data-side-pass]').forEach(function(el){el.innerHTML=passHtml(c)});
    all('[data-city-page]').forEach(function(el){el.innerHTML=cityPageHtml(c)});
    all('[data-city-mini]').forEach(function(el){el.innerHTML=miniHtml(c)});
    all('[data-city-next]').forEach(function(el){el.innerHTML=intentNext(c)});
    all('[data-cc-body]').forEach(function(el){el.innerHTML=cardHtml(c)});
    all('[data-notices]').forEach(function(el){var h=noticesHtml(c);el.innerHTML=h;el.hidden=!h});
    renderTL(c);
  }
  /* the pickup sheet: City | Date | Start | End | Note, published as CSV */
  function parseCSV(t){var rows=[],row=[],f='',q=false;for(var i=0;i<t.length;i++){var ch=t[i];if(q){if(ch==='"'){if(t[i+1]==='"'){f+='"';i++}else q=false}else f+=ch}else if(ch==='"')q=true;else if(ch===','){row.push(f);f=''}else if(ch==='\n'||ch==='\r'){if(ch==='\r'&&t[i+1]==='\n')i++;row.push(f);rows.push(row);row=[];f=''}else f+=ch}if(f||row.length){row.push(f);rows.push(row)}return rows}
  function cityFromName(n){var k=norm(n).replace(/[^a-z]/g,'');for(var i=0;i<CITIES.length;i++){var c=CITIES[i];if(k===c.id||k===norm(c.name).replace(/[^a-z]/g,'')||(c.id==='copenhagen'&&/^k.?benhavn$/.test(k)))return c.id}return k==='all'||k==='alle'?'all':null}
  function applySheet(t,only){
    var rows=parseCSV(t),hd=(rows.shift()||[]).map(function(x){return norm(x).trim()});
    var ix=function(){for(var i=0;i<arguments.length;i++){var k=hd.indexOf(arguments[i]);if(k>-1)return k}return -1};
    var iC=ix('city'),iT=ix('type','repeats'),iD=ix('day or date','date','day'),iS=ix('start'),iE=ix('end'),iN=ix('note','notes');
    if(iD<0||(iC<0&&!only))return false;
    var g=function(r,i){return i<0?'':String(r[i]||'').trim()},S={pickups:{},notices:[],bad:[],unknown:[],rows:0},T0=dkNow().d.getTime();
    rows.forEach(function(r){
      if(!r.some(function(v){return String(v||'').trim()}))return;S.rows++;
      var cid=iC>-1&&g(r,iC)?cityFromName(g(r,iC)):only;if(!cid)return;
      var ty=norm(g(r,iT)),day=parseDay(g(r,iD)),st=g(r,iS),s0=parseT(st),e0=parseT(g(r,iE)),note=g(r,iN);
      if(s0===null){var rg=/^(.+?)\s*(?:-|–|to)\s*(.+)$/.exec(st);if(rg){s0=parseT(rg[1]);if(e0===null)e0=parseT(rg[2])}}
      var kind=/^(every|weekly|recurr|regular|normal)/.test(ty)?'weekly':/^(this date|date only|just this|this day|one day|new time|changed|moved)/.test(ty)?'date':/^(extra|one|add)/.test(ty)?'extra':/^(instead|this week|replace)/.test(ty)?'instead':/^(cancel|not executed|not happening|no pickup|called off|aflyst)/.test(ty)?'cancel':/^(notice|message)/.test(ty)?'notice':'';
      /* Type can also say who runs the pickup: a team leader's name, or two names ("Name and Name") */
      var who=null;if(!kind&&ty){who=matchTL(cityById(cid),g(r,iT));if(!who&&day&&s0!==null&&(day.d===undefined||day.d>=T0))S.unknown.push(g(r,iT))}
      if(!kind){if(/^(cancel|not executed|aflyst)/i.test(note))kind='cancel';else if(s0===null&&note&&!who)kind='notice';else if(day&&day.wd!==undefined)kind='weekly';else kind='date'}
      if(kind==='notice'){if(note)S.notices.push([cid,g(r,iD),note]);return}
      if(cid==='all')return;
      if(!day||(kind!=='cancel'&&s0===null)){S.bad.push([g(r,iD),g(r,iS),g(r,iE)].filter(Boolean).join(', '));return}
      var P=S.pickups[cid]=S.pickups[cid]||{weekly:[],extra:[],instead:[],cancel:[],date:[]};
      if(kind==='weekly'){if(s0!==null)P.weekly.push({wd:day.wd!==undefined?day.wd:new Date(day.d).getUTCDay(),s:s0,e:e0,note:note,who:who})}
      else if(kind==='cancel'){if(day.d!==undefined)P.cancel.push({d:day.d,s:s0,e:e0,who:who})}
      else if(day.d!==undefined&&s0!==null)P[kind].push({d:day.d,s:s0,e:e0,note:note,who:who});
    });
    if(only)S.ok=true;else SHEET=S;
    return only?S:true;
  }
  var PER={};
  function mergeSheets(){var S={pickups:{},notices:[]};Object.keys(PER).forEach(function(k){var x=PER[k];if(x.pickups[k])S.pickups[k]=x.pickups[k];S.notices=S.notices.concat(x.notices)});SHEET=S}
  var SYNC={};
  function fetchFirst(urls,ok,fail){(function next(i){if(i>=urls.length){if(fail)fail();return}fetch(urls[i],{cache:'no-store'}).then(function(r){if(!r.ok)throw 0;return r.text()}).then(function(t){if(!ok(t))throw 0}).catch(function(){next(i+1)})})(0)}
  function loadSheet(){
    if(!PK.sheet)return;
    if(typeof PK.sheet==='object'&&!(PK.sheet instanceof Array)){
      Object.keys(PK.sheet).forEach(function(cid){
        var key='opz-sheet-'+cid,cached=store.get(key),x=cached&&applySheet(cached,cid);
        if(x&&x.ok){PER[cid]=x;mergeSheets();renderPickups()}
        SYNC[cid]={st:'checking',cached:!!(x&&x.ok)};
        if(window.fetch)fetchFirst([].concat(PK.sheet[cid]),function(t){var y=applySheet(t,cid);if(!y||!y.ok)return false;PER[cid]=y;store.set(key,t);SYNC[cid]={st:'live',at:Date.now(),rows:y.rows,bad:y.bad,unknown:y.unknown};mergeSheets();renderPickups();return true},function(){SYNC[cid]={st:SYNC[cid]&&SYNC[cid].cached?'cached':'off'};renderPickups()});
      });
      return;
    }
    var cached=store.get('opz-sheet');if(cached&&applySheet(cached))renderPickups();
    if(!window.fetch)return;
    /* try each address in turn: the published CSV first, then the link-shared sheet. If none answers, the set times stay */
    var urls=[].concat(PK.sheet);
    (function next(i){if(i>=urls.length)return;fetch(urls[i],{cache:'no-store'}).then(function(r){if(!r.ok)throw 0;return r.text()}).then(function(t){if(!applySheet(t))throw 0;store.set('opz-sheet',t);renderPickups()}).catch(function(){next(i+1)})})(0);
  }
  function applyCity(id){
    var c=cityById(id);
    all('.cp-b').forEach(function(b){b.setAttribute('aria-pressed',b.getAttribute('data-city')===id?'true':'false')});
    all('.city-name').forEach(function(el){el.textContent=c?'the '+c.name:'your city\u2019s'});
    renderPickups();
    all('[data-city-label]').forEach(function(el){el.textContent=c?c.name:'Pick your city'});
    all('[data-city-short]').forEach(function(el){el.textContent=c?c.name:'My city';el.classList.toggle('long',!!c&&c.name.length>8)});
    all('[data-city-h1]').forEach(function(el){el.textContent=c?c.name:'Your city'});
    all('[data-city-select]').forEach(function(sel){if(c)sel.value=c.id});
    all('.msg[data-msg]').forEach(function(box){var s=box.querySelector('[data-send]');if(s)s.innerHTML=sendHtml(box,c)});
    var TLS=tlsOf(c).filter(function(t){return t.tel});
    all('[data-pf-tls]').forEach(function(el){el.innerHTML=TLS.map(function(t,i){return '<button type="button" class="btn btn-primary" data-pf-tl="'+i+'">'+ICON_WA+'<span>WhatsApp '+escapeHtml(firstName(t.name))+'</span></button>'}).join('')});
    all('[data-tl-line]').forEach(function(el){
      var L=tlsOf(c);
      if(c&&L.length>1){el.innerHTML=escapeHtml(andList(L.map(function(t){return t.name})))+' lead the '+escapeHtml(c.name)+' team. '+L.map(function(t){return escapeHtml(firstName(t.name))+(t.tel?': <a href="'+waLink(t.tel,'')+'" target="_blank" rel="noopener">WhatsApp</a> or <a href="tel:'+escapeHtml(t.tel)+'">call '+escapeHtml(t.show||t.tel)+'</a>':'')}).join('. ')+'.'}
      else if(c&&L.length){var t=L[0];el.innerHTML=escapeHtml(t.name)+' leads the '+escapeHtml(c.name)+' team.'+(t.tel?' <a href="'+waLink(t.tel,'')+'" target="_blank" rel="noopener">WhatsApp</a> or <a href="tel:'+escapeHtml(t.tel)+'">call '+escapeHtml(t.show||t.tel)+'</a>.':'')}
      else el.textContent='Pick your city above to see your team leader. Their number is in your city\u2019s group chat too.';
    });
  }
  function setCity(id){store.set('opz-city',id);WKSEL=null;applyCity(id)}
  function currentCity(){return cityById(store.get('opz-city')||'')}
  function openGroup(text){
    var c=currentCity();
    if(text)copyText(text);
    if(!c){toast(text?'Message copied. Pick your city first, then open its group chat.':'Pick your city first.');var p=document.querySelector('.view:not([hidden]) .city-pick');if(p&&p.scrollIntoView)p.scrollIntoView({block:'center',behavior:reduce?'auto':'smooth'});else location.hash='#city';return}
    if(!c.group){toast((text?'Message copied. ':'')+'The '+c.name+' group link isn\u2019t in the guide yet. Ask your team leader for it.');return}
    window.open(c.group,'_blank','noopener');
    if(text)toast('Message copied. Paste it into the '+c.name+' group chat and send.');
  }
  function copyText(t){
    if(navigator.clipboard&&navigator.clipboard.writeText){navigator.clipboard.writeText(t).catch(function(){})}
    else{var ta=document.createElement('textarea');ta.value=t;ta.style.position='fixed';ta.style.opacity='0';document.body.appendChild(ta);ta.select();try{document.execCommand('copy')}catch(_){}document.body.removeChild(ta)}
  }
  document.addEventListener('click',function(e){
    var b=e.target.closest&&e.target.closest('.cp-b');
    if(b){setCity(b.getAttribute('data-city'));return}
    var g=e.target.closest&&e.target.closest('[data-group-open]');
    if(g){e.preventDefault();openGroup('');return}
    var sa=e.target.closest&&e.target.closest('[data-send-app]');
    if(sa){e.preventDefault();copyText(sa.closest('.msg').getAttribute('data-msg'));toast('Message copied. Open the Oppizi app, go to the chat, paste it in and send.');return}
    var sg=e.target.closest&&e.target.closest('[data-send-group]');
    if(sg){e.preventDefault();openGroup(sg.closest('.msg').getAttribute('data-msg'));return}
    var tg=e.target.closest&&e.target.closest('.to-group');
    if(tg){e.preventDefault();openGroup(tg.getAttribute('data-copy-open'));return}
    var w=e.target.closest&&e.target.closest('[data-welcomed]');
    if(w)store.set('opz-welcomed','1');
  });
  all('[data-city-select]').forEach(function(sel){sel.addEventListener('change',function(){if(sel.value)setCity(sel.value)})});
  function pickupMessage(f){
    var c=cityById(f.city.value)||currentCity();
    var v=function(n){return (f[n].value||'').trim()};
    var lines=['Hi! I can\u2019t make any of this week\u2019s pickup times'+(c?' in '+c.name:'')+'.'];
    if(v('name'))lines.push('Name: '+v('name'));
    lines.push('My booked missions (as shown in the app): '+(v('missions')||'[day, time, location]'));
    lines.push('I could collect: '+(v('when')||'[day and time]'));
    if(v('other'))lines.push(v('other'));
    return lines.join('\n');
  }
  all('[data-pickup-form]').forEach(function(f){
    f.querySelector('[data-pf-send]').addEventListener('click',function(){if(f.city.value)setCity(f.city.value);openGroup(pickupMessage(f))});
    f.querySelector('[data-pf-copy]').addEventListener('click',function(){copyText(pickupMessage(f));toast('Message copied.')});
    f.addEventListener('click',function(e){var b=e.target.closest&&e.target.closest('[data-pf-tl]');if(!b)return;var c=currentCity(),t=tlsOf(c).filter(function(x){return x.tel})[+b.getAttribute('data-pf-tl')];if(t)window.open(waLink(t.tel,pickupMessage(f)),'_blank','noopener')});
  });
  applyCity((currentCity()||{}).id||'');
  renderBookUntil();renderOpj();setInterval(function(){renderOpj();renderPickups()},60000);loadSheet();

  /* ---------- v2: city switcher in the top bar ---------- */
  var pill=$('city-pill'),cmenu=$('city-menu');
  function closeCity(){if(cmenu&&!cmenu.hidden){cmenu.hidden=true;pill.setAttribute('aria-expanded','false')}}
  if(pill)pill.addEventListener('click',function(e){e.stopPropagation();var open=cmenu.hidden;cmenu.hidden=!open;pill.setAttribute('aria-expanded',open?'true':'false')});
  document.addEventListener('click',function(e){
    if(cmenu&&!cmenu.hidden&&(!e.target.closest('#cityswitch')||e.target.closest('.cm-b,.cm-go')))setTimeout(closeCity,0);
    var sb=e.target.closest&&e.target.closest('[data-tab-search]');
    if(sb){e.preventDefault();closeDrawer();input.focus();renderResults()}
    var ds=e.target.closest&&e.target.closest('[data-demo-search]');
    if(ds){e.preventDefault();window.scrollTo(0,0);input.value=ds.getAttribute('data-demo-search');input.focus();renderResults()}
    var pk=e.target.closest&&e.target.closest('.results .cp-b');
    if(pk){var rr=pk.closest('.results');setTimeout(rr===bigRes&&S2?S2.render:renderResults,0)}
  });
  document.addEventListener('keydown',function(e){if(e.key==='Escape')closeCity()});

  /* the hero map moves; hold it still for people who prefer less motion */
  all('svg.mp, svg.lens').forEach(function(m){if(reduce&&m.pauseAnimations)m.pauseAnimations()});
})();
