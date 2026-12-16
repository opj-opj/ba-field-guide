// Daily check: which cities have no pickups posted for the next 7 days?
//   node editor/tools/check_sheets.js                       reads each city's team leader sheet (needs editor/build/private.json)
//   node editor/tools/check_sheets.js --local reference/pickup-sheets --today 2026-12-16   test with saved copies
// Prints a short report and exits with 2 when a city needs attention, so the scheduled job can raise an alert.
const fs = require('fs'), path = require('path'), P = require('../site-src/pickups.js');
const REPO = path.resolve(__dirname, '../..');
const arg = k => { const i = process.argv.indexOf(k); return i > -1 ? process.argv[i + 1] : null; };
const today = arg('--today') ? new Date(arg('--today') + 'T12:00:00') : new Date();
const local = arg('--local');
const days = +(arg('--days') || 7);
const priv = JSON.parse(fs.readFileSync(path.join(REPO, 'editor/build/private.json'), 'utf8'));
const LOCAL = { 'dk/aalborg': 'aalborg-pickups.csv', 'dk/copenhagen': 'copenhagen-pickups.csv' };
(async () => {
  const lines = [], bad = [];
  for (const [key, id] of Object.entries(priv.sheets)) {
    let text = null, why = '';
    try {
      if (local) { if (!LOCAL[key]) { lines.push(`- ${key}: no saved copy to test with`); continue; } text = fs.readFileSync(path.join(REPO, local, LOCAL[key]), 'utf8'); }
      else { const r = await fetch(P.csvUrl(id)); if (!r.ok) throw new Error('HTTP ' + r.status); text = await r.text(); }
    } catch (e) { why = 'the sheet could not be read (' + e.message + '). Check it is viewable by anyone with the link.'; }
    if (text !== null) {
      const up = P.upcoming(text, today, days).pickups;
      if (!up.length) why = `no pickups posted for the next ${days} days`;
      else lines.push(`- ${key}: OK, next ${up[0].text}${up[0].who ? ' with ' + up[0].who : ''}`);
    }
    if (why) { bad.push(key); lines.push(`- ${key}: NEEDS ATTENTION, ${why}`); }
  }
  console.log(`Pickup sheets on ${today.toDateString()}:\n` + lines.join('\n'));
  process.exit(bad.length ? 2 : 0);
})();
