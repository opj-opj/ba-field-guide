/* Reads a team leader pickup sheet (CSV: Type, Day or date, Start, End, Note) and lists the coming pickups.
   Same rules as the Denmark guide: "Every week" rows repeat; a dated row is that date only; "Cancelled"
   (or "not executed") removes that date or that start time; "Notice" shows a message until its date;
   any other word in Type is the team leader running it. Works in the browser and in Node (for tests). */
(function (root) {
  var DAYS = ['sunday', 'monday', 'tuesday', 'wednesday', 'thursday', 'friday', 'saturday'];
  var MON = ['jan', 'feb', 'mar', 'apr', 'may', 'jun', 'jul', 'aug', 'sep', 'oct', 'nov', 'dec'];
  function csv(t) {
    var rows = [], row = [], f = '', q = false;
    for (var i = 0; i < t.length; i++) {
      var c = t[i];
      if (q) { if (c === '"') { if (t[i + 1] === '"') { f += '"'; i++; } else q = false; } else f += c; }
      else if (c === '"') q = true; else if (c === ',') { row.push(f); f = ''; }
      else if (c === '\n' || c === '\r') { if (c === '\r' && t[i + 1] === '\n') i++; row.push(f); rows.push(row); row = []; f = ''; }
      else f += c;
    }
    if (f || row.length) { row.push(f); rows.push(row); }
    return rows;
  }
  function time(s) {
    var m = /^(\d{1,2})(?:[:.](\d{2}))?\s*(am|pm)?$/i.exec(String(s || '').trim());
    if (!m) return null;
    var h = +m[1] % 12, mm = +(m[2] || 0);
    if (m[3] && m[3].toLowerCase() === 'pm') h += 12; else if (!m[3] && +m[1] >= 13) h = +m[1];
    return h * 60 + mm;
  }
  function fmt(t) { var h = Math.floor(t / 60), m = t % 60; return (h % 12 || 12) + ':' + (m < 10 ? '0' : '') + m + ' ' + (h < 12 ? 'AM' : 'PM'); }
  function day(s, today) {
    s = String(s || '').trim().toLowerCase();
    for (var i = 0; i < 7; i++) if (s === DAYS[i] || s === DAYS[i].slice(0, 3)) return { weekday: i };
    var d = null, m;
    if ((m = /(\d{1,2})\/(\d{1,2})(?:\/(\d{2,4}))?/.exec(s))) d = [+m[1], +m[2] - 1, m[3] ? +m[3] : null];
    else if ((m = /(\d{1,2})\s+([a-z]{3})/.exec(s)) && MON.indexOf(m[2]) > -1) d = [+m[1], MON.indexOf(m[2]), null];
    if (!d) return null;
    var y = d[2] === null ? today.getFullYear() : (d[2] < 100 ? 2000 + d[2] : d[2]);
    var dt = new Date(y, d[1], d[0]);
    if (d[2] === null && dt < new Date(today.getFullYear(), today.getMonth() - 6, 1)) dt = new Date(y + 1, d[1], d[0]);
    return { date: dt };
  }
  function upcoming(text, today, days) {
    today = new Date(today.getFullYear(), today.getMonth(), today.getDate());
    var rows = csv(text), head = (rows.shift() || []).map(function (h) { return h.trim().toLowerCase(); });
    var iT = head.indexOf('type'), iD = head.indexOf('day or date'), iS = head.indexOf('start'), iE = head.indexOf('end'), iN = head.indexOf('note');
    var weekly = [], dated = [], cancel = [], notices = [];
    rows.forEach(function (r) {
      var ty = (r[iT] || '').trim(), tl = ty.toLowerCase(), d = day(r[iD], today), s = time(r[iS]), e = time(r[iE]), note = (r[iN] || '').trim();
      if (!d && !/^notice/.test(tl)) return;
      if (/^notice|^message/.test(tl)) { if (note) notices.push({ until: d && d.date, text: note }); return; }
      if (/^(cancel|not executed|aflyst)/.test(tl) || /^cancel/i.test(note)) { if (d && d.date) cancel.push({ date: d.date, start: s }); return; }
      var who = /^(every|weekly|this date|date only|extra)/.test(tl) || !ty ? '' : ty;
      if (d.weekday !== undefined && s !== null) weekly.push({ weekday: d.weekday, start: s, end: e, who: who });
      else if (d.date && s !== null) dated.push({ date: d.date, start: s, end: e, who: who, note: note });
    });
    var out = [];
    for (var k = 0; k < days; k++) {
      var dt = new Date(today.getFullYear(), today.getMonth(), today.getDate() + k), key = dt.getTime();
      var onDate = dated.filter(function (x) { return x.date.getTime() === key; });
      var list = onDate.length ? onDate : weekly.filter(function (x) { return x.weekday === dt.getDay(); });
      list.forEach(function (x) {
        var off = cancel.some(function (c) { return c.date.getTime() === key && (c.start === null || c.start === x.start); });
        if (!off) out.push({ date: dt, start: x.start, end: x.end, who: x.who, text: DAYS[dt.getDay()].replace(/^./, function (c) { return c.toUpperCase(); }) + ' ' + dt.getDate() + ' ' + MON[dt.getMonth()].replace(/^./, function (c) { return c.toUpperCase(); }) + ', ' + fmt(x.start) + (x.end !== null ? ' to ' + fmt(x.end) : '') });
      });
    }
    return { pickups: out, notices: notices.filter(function (n) { return !n.until || n.until >= today; }) };
  }
  var api = { upcoming: upcoming, csvUrl: function (id) { return 'https://docs.google.com/spreadsheets/d/' + id + '/gviz/tq?tqx=out:csv&sheet=Pickups'; } };
  if (typeof module !== 'undefined') module.exports = api; else root.Pickups = api;
})(this);
