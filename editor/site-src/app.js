/* The BA Field Guide website. Reads the published content (window.G, built by build_site.py) and shows each
   country's blocks in the order the country chose. No framework, works offline once loaded.
   Links: #/dk/copenhagen, #/dk/copenhagen/cant-check-in, #/blocks. Old Denmark links (#when-paid, #pay) redirect. */
(function () {
  'use strict';
  var G = window.G, $ = function (i) { return document.getElementById(i); };
  var DAYS = ['Sunday', 'Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday'];
  var MON = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun', 'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec'];
  function esc(s) { return String(s == null ? '' : s).replace(/[&<>"']/g, function (c) { return {'&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;'}[c]; }); }
  function store(k, v) { try { if (v === undefined) return localStorage.getItem(k); localStorage.setItem(k, v); } catch (e) { return null; } }
  function toast(t) { var el = $('toast'); el.textContent = t; el.className = 'toast on'; setTimeout(function () { el.className = 'toast'; }, 1600); }
  function copy(t) { (navigator.clipboard ? navigator.clipboard.writeText(t) : Promise.reject()).then(function () { toast('Copied'); }, function () { toast('Select the text to copy it'); }); }
  function send(data) { try { var b = JSON.stringify(data); if (navigator.sendBeacon) navigator.sendBeacon('/api/feedback', b); } catch (e) {} }

  // ---------- where we are ----------
  function parse() {
    var h = location.hash.replace(/^#\/?/, ''), p = h.split('/').filter(Boolean);
    if (!p.length) return {};
    if (p[0] === 'blocks') return {page: 'blocks'};
    if (!G.countries[p[0]]) {                       // an old Denmark link, like #when-paid or #pay
      var cc = 'dk'; if (!G.countries[cc]) return {};
      var city = store('guide-city'); if (!city || !G.countries[cc].cities[city]) city = '';
      var id0 = decodeURIComponent(p[0]), known = allAnswers(G.countries[cc]).some(function (a) { return a.id === id0; });
      var to = known ? id0 : (G.redirects[id0] || '');
      return {redirect: '#/' + cc + (city ? '/' + city : '') + (to ? '/' + to : '')};
    }
    var cc2 = p[0], C = G.countries[cc2], city2 = p[1] && C.cities[p[1]] ? p[1] : '', id = city2 ? p[2] : p[1];
    if (id && G.redirects[id] && !answerIn(C, city2, id)) return {redirect: '#/' + cc2 + (city2 ? '/' + city2 : '') + '/' + G.redirects[id]};
    return {cc: cc2, city: city2, id: id || ''};
  }
  function answerIn(C, city, id) {
    var list = city ? C.cities[city].answers : allAnswers(C);
    return list.some(function (a) { return a.id === id; });
  }
  function allAnswers(C) { var first = C.cities[Object.keys(C.cities)[0]]; return first ? first.answers : []; }

  // ---------- search (same rules as agent/guide_lookup.py) ----------
  var STOP = {}; 'a an the i im me my to of in on at for is it can do does how what when where why will be and or if you your we our with this that there are was not get got am have has any app oppizi'.split(' ').forEach(function (w) { STOP[w] = 1; });
  function canon(t) {
    return String(t).toLowerCase().replace(/[‘’'`]/g, '').replace(/\bpick[\s-]*ups?\b/g, 'pickup').replace(/\bcheck[\s-]*ins?\b/g, 'checkin')
      .replace(/\bcheck[\s-]*outs?\b/g, 'checkout').replace(/\bsign[\s-]*ups?\b/g, 'signup').replace(/\blog[\s-]*in\b/g, 'login')
      .replace(/\bsign[\s-]*in\b/g, 'signin').replace(/\bfirst[\s-]*time\b/g, 'firsttime').replace(/\bno[\s-]*one\b/g, 'noone')
      .replace(/\bgroup[\s-]*chat\b/g, 'groupchat').replace(/\b(wont|doesnt|dont|will not|does not) let me\b/g, 'cant').replace(/\bunable to\b/g, 'cant')
      .replace(/\bwont\b/g, 'not').replace(/\b(doesnt|dont|didnt|isnt|arent)\b/g, 'not').replace(/\bcannot\b/g, 'cant');
  }
  function stem(w) {
    var s = [['ing', 3], ['ies', 3], ['es', 2], ['ed', 2], ['s', 1]];
    for (var i = 0; i < s.length; i++) if (w.length > s[i][1] + 3 && w.slice(-s[i][0].length) === s[i][0] && w.slice(-2) !== 'ss') return w.slice(0, -s[i][1]) + (s[i][0] === 'ies' ? 'y' : '');
    return w;
  }
  function words(t) { return (canon(t).match(/[a-z0-9æøå]+/g) || []).filter(function (w) { return !STOP[w]; }).map(function (w) { return G.search.synonyms[w] || stem(w); }); }
  var PATS = (G.search.patterns || []).map(function (p) { try { return {re: new RegExp(p.pattern), not: p.not ? new RegExp(p.not) : null, to: p.answer, w: p.weight}; } catch (e) { return null; } }).filter(Boolean);
  function find(answers, q) {
    var qw = words(q), cq = ' ' + canon(q).replace(/[^a-z0-9æøå ]+/g, ' ').replace(/\s+/g, ' ').trim() + ' ', boost = {};
    PATS.forEach(function (p) { if (p.re.test(cq) && !(p.not && p.not.test(cq))) boost[p.to] = Math.max(boost[p.to] || 0, p.w); });
    var out = answers.map(function (a) {
      var t = {}, b = {}, x = {};
      words(a.question).forEach(function (w) { t[w] = 1; }); words([a.short].concat(a.steps, [a.note]).join(' ')).forEach(function (w) { b[w] = 1; });
      words(a.search_words || '').forEach(function (w) { x[w] = 1; });
      var s = 0; qw.forEach(function (w) { s += t[w] ? 3 : x[w] ? 2 : b[w] ? 1 : 0; });
      return {a: a, s: s / (qw.length + 1) + (boost[a.id] || 0) / 4};
    }).filter(function (r) { return r.s > 0; }).sort(function (m, n) { return n.s - m.s; });
    return out.map(function (r) { return r.a; });
  }

  // ---------- pieces ----------
  function mark(t, marks) {
    var h = esc(t);
    (marks || []).slice().sort(function (a, b) { return b.length - a.length; }).forEach(function (m) { if (m) h = h.split(esc(m)).join('<b class="v">' + esc(m) + '</b>'); });
    return h;
  }
  function msgHtml(m) {
    return '<div class="msg"><h3>' + esc(m.title) + '</h3><p class="who">' + esc(m.who) + (m.when ? ' · ' + esc(m.when) : '') + '</p><pre>' + esc(m.text) +
      '</pre><button class="btn" data-copy-msg="' + esc(m.key) + '">Copy message</button></div>';
  }
  function media(a) {
    var h = '';
    if (a.picture) {
      var inline = G.svgs[a.picture];
      h += '<figure>' + (inline ? '<div class="fig-scroll">' + inline + '</div>' : '<img src="' + esc(a.picture) + '" alt="' + esc(a.caption || a.question) + '" loading="lazy">') +
        (a.caption ? '<figcaption>' + esc(a.caption) + '</figcaption>' : '') + '</figure>';
    }
    if (a.video) h += '<video src="' + esc(a.video) + '"' + (a.picture && !G.svgs[a.picture] ? ' poster="' + esc(a.picture) + '"' : '') + ' controls playsinline muted loop preload="none"></video>';
    return h;
  }
  function answerHtml(C, a, cc, city) {
    if (!a.short && !a.steps.length) return '<div class="an"><p class="miss">' + esc(G.text(C, 'missing_answer')) + '</p></div>';
    var msgs = (a.messages || []).map(function (k) { return C.messages.filter(function (m) { return m.key === k; })[0]; }).filter(Boolean);
    return '<div class="an"><p class="one">' + mark(a.short, a.marks) + '</p>' + (a.steps.length ? '<ul>' + a.steps.map(function (s) { return '<li>' + mark(s, a.marks) + '</li>'; }).join('') + '</ul>' : '') +
      (a.note ? '<div class="good"><strong>' + esc(G.text(C, 'note_title')) + '</strong>' + mark(a.note, a.marks) + '</div>' : '') + media(a) +
      (a.id === 'pickup-times' && city ? '<div class="live" data-pickups="' + cc + '/' + city + '"><strong>Next pickups</strong>Loading...</div>' : '') +
      (msgs.length ? '<div class="msgs">' + msgs.map(msgHtml).join('') + '</div>' : '') +
      '<div class="foot"><button data-copy-link="' + esc(a.id) + '">Copy link</button></div>' +
      '<div class="fb" data-fb="' + esc(a.id) + '">Did this help? <button data-v="yes">Yes</button><button data-v="no">No</button></div></div>';
  }
  function item(C, a, cc, city, open) {
    var differs = !city && a.cityOnly;
    return '<details class="q" id="' + esc(a.id) + '"' + (open ? ' open' : '') + '><summary>' + esc(a.question) + '</summary>' +
      (differs ? '<div class="an"><p class="one">This is different in each city.</p><ul>' + Object.keys(C.cities).map(function (k) {
        return '<li><a href="#/' + cc + '/' + k + '/' + esc(a.id) + '">' + esc(C.cities[k].name) + '</a></li>'; }).join('') + '</ul></div>'
        : answerHtml(C, a, cc, city)) + '</details>';
  }

  // ---------- blocks ----------
  function nowIn(tz) {
    try {
      var f = new Intl.DateTimeFormat('en-GB', {timeZone: tz, weekday: 'long', hour: '2-digit', minute: '2-digit', hour12: false}).formatToParts(new Date()), o = {};
      f.forEach(function (p) { o[p.type] = p.value; });
      return {day: o.weekday, mins: (+o.hour % 24) * 60 + +o.minute};
    } catch (e) { var d = new Date(); return {day: DAYS[d.getDay()], mins: d.getHours() * 60 + d.getMinutes()}; }
  }
  function mins12(s) { var m = /(\d{1,2})(?::(\d{2}))?\s*(AM|PM)/i.exec(s || ''); if (!m) return null; var h = +m[1] % 12 + (/pm/i.test(m[3]) ? 12 : 0); return h * 60 + +(m[2] || 0); }
  function inHours(C) {
    var h = C.hours; if (!h) return null;
    var n = nowIn(C.country.time_zone), a = mins12(h.start), b = mins12(h.end);
    return h.days.indexOf(n.day) > -1 && a !== null && n.mins >= a && n.mins < b;
  }
  function payFor(C, d) {   // the Mon to Sun week of a mission, paid on the Nth pay day after the week, invoice the set day before
    var p = C.pay, day = d.getDay(), mon = new Date(d.getFullYear(), d.getMonth(), d.getDate() - ((day + 6) % 7)), sun = new Date(mon.getFullYear(), mon.getMonth(), mon.getDate() + 6);
    var pd = DAYS.indexOf(p.pay_day), x = new Date(sun), seen = 0;
    while (seen < (p.paid_after_weeks || 1)) { x.setDate(x.getDate() + 1); if (x.getDay() === pd) seen++; }
    var inv = new Date(x), id = DAYS.indexOf(p.invoice_day);
    if (id > -1) { do { inv.setDate(inv.getDate() - 1); } while (inv.getDay() !== id); } else inv = null;
    return {mon: mon, sun: sun, pay: x, invoice: inv};
  }
  function dlong(d) { return DAYS[d.getDay()] + ' ' + d.getDate() + ' ' + MON[d.getMonth()]; }
  function chan(C, codes) { return (codes || []).map(function (c) { return C.channels[c] || c; }).join(' or '); }
  var BLOCK = {
    notices: function (C, cc, city) { return ''; },  // shown in the header
    urgent: function (C, cc, city, R) {
      var u = R.filter(function (a) { return a.urgent && a.short; });
      return u.length ? '<section class="now"><h2>' + esc(G.text(C, 'urgent_title')) + '</h2>' + u.map(function (a) { return '<a href="#/' + cc + (city ? '/' + city : '') + '/' + a.id + '">' + esc(a.question) + '</a>'; }).join('') + '</section>' : '';
    },
    'check-in-help': function (C) {
      var open = inHours(C), h = C.hours, m1 = C.messages.filter(function (m) { return m.key === 'checkin'; })[0], m2 = C.messages.filter(function (m) { return m.key === 'manual-checkin'; })[0];
      if (open === null) return '';
      return '<section class="blk"><h2>Can\'t check in?</h2><p class="sub">' + esc(h.what || 'App chat hours') + ': ' + esc(h.days[0]) + ' to ' + esc(h.days[h.days.length - 1]) + ', ' + esc(h.start) + ' to ' + esc(h.end) + '.</p>' +
        (open ? '<p class="state">The app chat is open now. Try the fix in the check-in answer first, then send this.</p>' + (m1 ? msgHtml(m1) : '')
              : '<p class="state off">The app chat is closed now. Do a manual check-in: send this with the photos, then carry on with your mission.</p>' + (m2 ? msgHtml(m2) : '')) + '</section>';
    },
    pickups: function (C, cc, city) {
      if (!city) return '';
      var c = C.cities[city];
      if (c.pickups_live) return '<section class="blk"><h2>Pickups in ' + esc(c.name) + '</h2><div class="live" data-pickups="' + cc + '/' + city + '"><strong>Next pickups</strong>Loading...</div></section>';
      if (c.pickups.length) return '<section class="blk"><h2>Pickups in ' + esc(c.name) + '</h2>' + c.pickups.map(function (p) { return '<p>' + esc(p.day) + ', ' + esc(p.time) + (p.address ? ', ' + esc(p.address) : '') + (p.note ? ' (' + esc(p.note) + ')' : '') + '</p>'; }).join('') + '</section>';
      return '';
    },
    'pay-day': function (C) {
      if (!C.pay) return '';
      return '<section class="blk"><h2>When will I get paid?</h2><p class="sub">' + esc(C.pay.how_to_say || '') + '</p><label>Day of your mission <input type="date" id="payd"></label><div class="payout" id="payout"></div></section>';
    },
    'zero-reviewed': function (C) {
      return C.amounts.zero_metrics ? '<section class="blk zero"><p class="k">Every mission is checked</p><p class="big">A zero is always reviewed</p><p>' + esc(C.amounts.zero_metrics) + '.</p></section>' : '';
    },
    'ready-to-send': function (C) {
      return C.messages.length ? '<section class="blk"><h2>Ready-to-send messages</h2><p class="sub">Copy one, fill in the brackets, and send it to the person shown.</p>' + C.messages.map(msgHtml).join('') + '</section>' : '';
    },
    'who-to-message': function (C) {
      if (!C.contacts.length) return '<section class="blk"><h2>Who to message</h2><p>Search the guide first, then message the Oppizi app chat.</p></section>';
      var g = '', rows = '';
      C.contacts.forEach(function (r) {
        if (r.group !== g) { g = r.group; rows += '<tr><th colspan="2">' + esc(g) + '</th></tr>'; }
        rows += '<tr><td>' + esc(r.label) + '</td><td>' + esc(chan(C, r.first)) + (r.also && r.also.length ? '<small>also ' + esc(chan(C, r.also)) + '</small>' : '') + '</td></tr>';
      });
      return '<section class="blk"><h2>Who to message</h2><table class="who-t">' + rows + '</table></section>';
    },
    topics: function (C, cc, city, R, id) {
      return G.topicsOf(C).map(function (t, i) {
        var list = R.filter(function (a) { return a.topic === t.link; });
        return list.length ? '<section class="top" id="t-' + t.link + '"><div class="th"><div><h2>' + esc(t.name) + '</h2><p>' + esc(t.sub) + '</p></div></div>' + list.map(function (a) { return item(C, a, cc, city, a.id === id); }).join('') + '</section>' : '';
      }).join('');
    }
  };
  G.text = function (C, k) { return (C.text && C.text[k]) || ''; };
  G.topicsOf = function (C) { return C.topics; };

  function answersFor(C, cc, city) {
    if (city) {
      var c = C.cities[city];
      return c.answers.concat(c.missing.map(function (m) { return {id: m.id, no: m.no, question: m.question || m.id, topic: m.topic || '', short: '', steps: [], note: ''}; })).sort(function (x, y) { return +x.no.slice(1) - +y.no.slice(1); });
    }
    var keys = Object.keys(C.cities), base = allAnswers(C);
    return base.map(function (a) {
      var same = keys.every(function (k) { var b = C.cities[k].answers.filter(function (x) { return x.id === a.id; })[0]; return b && b.short === a.short && JSON.stringify(b.steps) === JSON.stringify(a.steps); });
      return Object.assign({}, a, {cityOnly: !same || a.id === 'pickup-times'});
    });
  }

  // ---------- pages ----------
  function applyTheme(C) {
    var t = (C && C.theme) || {}, r = document.documentElement.style, map = {brand: '--red', brand_dark: '--redd', ink: '--navy', heading: '--faq', muted: '--mut', background: '--bg', soft: '--lil', soft_border: '--lil2', divider: '--div'};
    Object.keys(map).forEach(function (k) { if (t[k]) r.setProperty(map[k], t[k]); });
  }
  function picker(cc, city) {
    var h = '<option value="">Pick your city</option>';
    Object.keys(G.countries).forEach(function (k) {
      var C = G.countries[k];
      h += '<optgroup label="' + esc(C.country.name) + '"><option value="' + k + '">All of ' + esc(C.country.name) + '</option>' +
        Object.keys(C.cities).map(function (c) { return '<option value="' + k + '/' + c + '">' + esc(C.cities[c].name) + '</option>'; }).join('') + '</optgroup>';
    });
    $('city').innerHTML = h; $('city').value = city ? cc + '/' + city : (cc || '');
  }
  var state = {};
  function draw() {
    var r = parse();
    if (r.redirect) { location.replace(r.redirect); return; }
    state = r; var q = $('s').value.trim();
    picker(r.cc, r.city); $('notices').innerHTML = '';
    if (r.page === 'blocks') return gallery();
    if (!r.cc) { document.title = 'Oppizi field guide'; $('h1').textContent = 'How can we help?'; $('sub').textContent = 'Pick your city to see its answers.'; $('sw').style.visibility = 'hidden'; return home(); }
    var C = G.countries[r.cc], cname = r.city ? C.cities[r.city].name : C.country.name;
    applyTheme(C); if (r.city) store('guide-city', r.city);
    document.title = cname + ' | Oppizi field guide';
    $('h1').textContent = G.text(C, 'home_title'); $('sub').textContent = G.text(C, 'home_intro').replace('your city', cname); $('sw').style.visibility = '';
    $('s').placeholder = G.text(C, 'search_hint') || 'Search';
    if (r.city) $('notices').innerHTML = C.cities[r.city].notices.map(function (n) { return '<p>' + esc(n.text) + '</p>'; }).join('');
    var R = answersFor(C, r.cc, r.city);
    if (q) {
      var f = find(R.filter(function (a) { return a.short; }), q);
      if (!f.length) send({type: 'no_result', cc: r.cc, city: r.city, query: q.slice(0, 120)});
      $('m').innerHTML = '<div class="results"><h2>' + (f.length ? 'Best answers for "' + esc(q) + '"' : '') + '</h2>' + (f.length ? f.slice(0, 8).map(function (a) { return item(C, a, r.cc, r.city, false); }).join('') : '<p class="empty">' + esc(G.text(C, 'no_result')) + '</p>') + '</div>';
      $('idx').innerHTML = ''; after(C); return;
    }
    $('idx').innerHTML = C.topics.map(function (t) { return '<button data-t="t-' + t.link + '">' + esc(t.name) + '</button>'; }).join('');
    $('m').innerHTML = C.blocks.map(function (b) { var fn = BLOCK[b.id]; return fn ? fn(C, r.cc, r.city, R, r.id) : ''; }).join('');
    after(C);
    if (r.id) { var tid = r.id.indexOf('topic:') === 0 ? 't-' + r.id.slice(6) : r.id, el = document.getElementById(tid); if (el) { if (el.tagName === 'DETAILS') el.open = true; el.scrollIntoView(); } }
  }
  function home() {
    $('idx').innerHTML = '';
    $('m').innerHTML = Object.keys(G.countries).map(function (k) {
      var C = G.countries[k];
      return '<section class="top cities"><div class="th"><div><h2>' + esc(C.country.name) + '</h2></div></div>' + Object.keys(C.cities).map(function (c) {
        return '<a class="pl" href="#/' + k + '/' + c + '">' + esc(C.cities[c].name) + '</a>'; }).join('') + '<a class="pl" href="#/' + k + '">All of ' + esc(C.country.name) + '</a></section>';
    }).join('') + '<p><a href="#/blocks">See every building block and which countries use it</a></p>';
  }
  function gallery() {
    $('h1').textContent = 'Building blocks'; $('sub').textContent = 'Every block a country can switch on, and who uses it.'; $('sw').style.visibility = 'hidden'; $('idx').innerHTML = '';
    $('m').innerHTML = '<div class="gal">' + G.blocks.map(function (b) {
      var users = Object.keys(G.countries).filter(function (k) { return G.countries[k].blocks.some(function (x) { return x.id === b.id; }); }).map(function (k) { return G.countries[k].country.name; });
      return '<div class="blk"><h2>' + esc(b.name) + '</h2><p>' + esc(b.does) + '</p><p class="sub">Needs: ' + esc(b.needs) + (b.locked ? '. Always shown.' : '') + '</p>' +
        (users.length ? users.map(function (u) { return '<span class="tag">' + esc(u) + '</span>'; }).join('') : '<span class="tag">Not used yet</span>') + '</div>';
    }).join('') + '</div>';
  }
  function after(C) {
    document.querySelectorAll('[data-pickups]').forEach(function (el) { pickups(el); });
    var pd = $('payd');
    if (pd) {
      var show = function () { var v = pd.value ? new Date(pd.value + 'T12:00:00') : new Date(); var r = payFor(C, v);
        $('payout').innerHTML = '<div>Missions<b>' + dlong(r.mon) + ' to ' + dlong(r.sun) + '</b></div>' + (r.invoice ? '<div>Invoice in the app<b>' + dlong(r.invoice) + '</b></div>' : '') + '<div>Paid<b>' + dlong(r.pay) + '</b></div>'; };
      pd.addEventListener('change', show); show();
    }
  }
  var cache = {};
  function pickups(el) {
    var key = el.getAttribute('data-pickups'), show = function (t) {
      var r = window.Pickups.upcoming(t, new Date(), 14);
      el.innerHTML = '<strong>Next pickups</strong>' + (r.pickups.length ? r.pickups.slice(0, 6).map(function (x) { return esc(x.text + (x.who ? ' with ' + x.who : '')); }).join('<br>') : 'No pickups posted yet. Check the pinned message in your city group chat.') +
        r.notices.map(function (n) { return '<br><em>' + esc(n.text) + '</em>'; }).join('');
    }, fail = function () { el.innerHTML = '<strong>Pickup times</strong>Check the pinned message in your city group chat.'; };
    if (cache[key]) return show(cache[key]);
    var get = function (u) { return fetch(u).then(function (r) { if (!r.ok) throw 0; return r.text(); }); };
    get('/api/pickups/' + key).catch(function () { var id = (G.sheets || {})[key]; if (!id) throw 0; return get(window.Pickups.csvUrl(id)); })
      .then(function (t) { cache[key] = t; store('pickups:' + key, t); show(t); })
      .catch(function () { var t = store('pickups:' + key); if (t) show(t); else fail(); });
  }

  // ---------- events ----------
  document.addEventListener('click', function (e) {
    var t = e.target, C = state.cc && G.countries[state.cc];
    if (t.dataset.t) { var s = document.getElementById(t.dataset.t); if (s) s.scrollIntoView(); }
    if (t.dataset.copyLink) { copy(location.href.split('#')[0] + '#/' + state.cc + (state.city ? '/' + state.city : '') + '/' + t.dataset.copyLink); }
    if (t.dataset.copyMsg && C) { var m = C.messages.filter(function (x) { return x.key === t.dataset.copyMsg; })[0]; if (m) copy(m.text); }
    if (t.dataset.v) { var fb = t.parentNode; send({type: t.dataset.v === 'yes' ? 'helpful' : 'not_helpful', cc: state.cc, city: state.city, id: fb.dataset.fb}); fb.innerHTML = t.dataset.v === 'yes' ? 'Thanks!' : 'Thanks. Tell us what was missing in the app chat.'; }
  });
  document.addEventListener('toggle', function (e) {
    if (e.target.matches && e.target.matches('details.q') && e.target.open) e.target.querySelectorAll('[data-pickups]').forEach(function (el) { if (/Loading/.test(el.textContent)) pickups(el); });
  }, true);
  $('city').addEventListener('change', function () { location.hash = this.value ? '#/' + this.value : '#/'; });
  var timer; $('s').addEventListener('input', function () { clearTimeout(timer); timer = setTimeout(draw, 250); });
  addEventListener('hashchange', function () { $('s').value = ''; draw(); });
  if ('serviceWorker' in navigator && location.protocol === 'https:') navigator.serviceWorker.register('/sw.js').catch(function () {});
  draw();
  window.GuideTest = {find: find, payFor: payFor, words: words};
})();
