// node editor/tools/test_pickups.js : checks the pickup sheet reader against the real Denmark exports
const fs = require('fs'), path = require('path'), P = require('../site-src/pickups.js');
const ref = path.join(__dirname, '..', '..', 'reference', 'pickup-sheets');
const today = new Date(2026, 11, 16);   // Wednesday 16 December 2026
let fail = 0; const ok = (c, m) => { console.log((c ? 'PASS ' : 'FAIL ') + m); if (!c) fail++; };
const aal = P.upcoming(fs.readFileSync(path.join(ref, 'aalborg-pickups.csv'), 'utf8'), today, 14);
ok(aal.pickups.length === 10, `Aalborg: 10 pickups in the next 14 days (got ${aal.pickups.length})`);
ok(aal.pickups[0].text === 'Wednesday 16 Dec, 3:00 PM to 4:00 PM', `Aalborg: next is today 3:00 PM (got ${aal.pickups[0].text})`);
ok(aal.pickups.some(p => p.text === 'Friday 18 Dec, 6:00 PM to 7:00 PM'), 'Aalborg: Friday is 6:00 PM');
const cph = P.upcoming(fs.readFileSync(path.join(ref, 'copenhagen-pickups.csv'), 'utf8'), today, 14);
ok(cph.pickups.length === 0, `Copenhagen: nothing upcoming, last row is 7 December (got ${cph.pickups.length})`);
const past = P.upcoming(fs.readFileSync(path.join(ref, 'copenhagen-pickups.csv'), 'utf8'), new Date(2026, 10, 18), 7);
ok(past.pickups.some(p => p.text.startsWith('Wednesday 18 Nov, 5:30 PM')), 'Copenhagen on 18 Nov: reads the 05.30 PM row');
ok(!past.pickups.some(p => p.text.startsWith('Saturday 14 Nov')), 'Copenhagen: "not executed" rows are dropped');
const custom = 'Type,Day or date,Start,End,Note\nEvery week,Tuesday,3:00 PM,4:00 PM\nThis date only,Tue 22 Dec,9:00 AM,10:00 AM\nCancelled,Thu 17 Dec,,\nEvery week,Thursday,3:00 PM,4:00 PM\nNotice,Sun 20 Dec,,,New missions are out, book now!\n';
const c = P.upcoming(custom, today, 8);
ok(c.pickups.map(p => p.text).join(' | ') === 'Tuesday 22 Dec, 9:00 AM to 10:00 AM', 'One-off date replaces the weekly time, and a cancelled date is skipped');
ok(c.notices.length === 1, 'A notice shows until its date');
console.log(fail ? `${fail} failed` : 'all passed'); process.exit(fail ? 1 : 0);
