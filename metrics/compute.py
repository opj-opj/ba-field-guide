"""Work out the before-and-after measures (doc 10) from a chat export, so the time saved can be shown.

    python3 metrics/compute.py chats.csv --country dk >> metrics/measures.csv

chats.csv: one row per BA conversation, with columns
  started_at, first_reply_at  (ISO dates and times, for example 2026-12-14T09:12:00)
  ba                          any id for the BA (it is only counted, never stored)
  handled_by                  guide, agent or person (leave empty before the guide; empty counts as a person)
Prints one line per week, in the order of measures.csv. Record a few weeks BEFORE the guide and the agent go live:
without a before, nobody can show the saving after."""
import argparse, csv, datetime, statistics, sys
ap = argparse.ArgumentParser(); ap.add_argument('export'); ap.add_argument('--country', required=True)
a = ap.parse_args()
weeks = {}
for r in csv.DictReader(open(a.export, encoding='utf-8')):
    s = datetime.datetime.fromisoformat(r['started_at'])
    wk = (s - datetime.timedelta(days=s.weekday())).date().isoformat()
    w = weeks.setdefault(wk, {'bas': set(), 'n': 0, 'replies': [], 'auto': 0, 'person': 0})
    w['bas'].add(r.get('ba', '')); w['n'] += 1
    if r.get('first_reply_at'):
        w['replies'].append((datetime.datetime.fromisoformat(r['first_reply_at']) - s).total_seconds() / 60)
    if (r.get('handled_by') or '').lower() in ('guide', 'agent'): w['auto'] += 1
    else: w['person'] += 1
out = csv.writer(sys.stdout)
for wk in sorted(weeks):
    w = weeks[wk]
    out.writerow([wk, a.country, len(w['bas']), w['n'], round(statistics.median(w['replies'])) if w['replies'] else '', w['auto'], w['person'], '', '', '', ''])
