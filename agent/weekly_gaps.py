"""Every week: group what the agent handed off (and searches on the site that found nothing) into "Questions to answer".

    python3 agent/weekly_gaps.py [--feedback feedback.json]

Writes one file per group into editor/content/questions/, which shows in the editor as section 10, and prints a summary.
Messages that must always go to a person (someone hurt, legal, disputes) are counted but never turned into questions.
--feedback takes the JSON from GET /api/feedback (the site's searches with no answer)."""
import argparse, datetime, json, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__)); REPO = os.path.dirname(HERE); sys.path.insert(0, HERE)
import handoff_log, guide_lookup
OUT = os.path.join(REPO, 'editor', 'content', 'questions')
SAFETY_WHYS = {r['why'] for r in guide_lookup.SAFETY['rules']}

def main(argv=None):
    ap = argparse.ArgumentParser(); ap.add_argument('--feedback'); ap.add_argument('--today')
    a = ap.parse_args(argv)
    today = datetime.date.fromisoformat(a.today) if a.today else datetime.date.today()
    groups, safety = {}, 0
    cc_of = {code: cc for cc, d in guide_lookup._countries().items() for code in d['cities']}
    for e in handoff_log.entries():
        if e['why'] in SAFETY_WHYS: safety += 1; continue
        key = (cc_of.get(e['city'], ''), e['nearest'] or 'none')
        groups.setdefault(key, []).append(e['message'])
    if a.feedback:
        fb = json.load(open(a.feedback))
        for q, n in fb.get('searches_with_no_answer', {}).items():
            groups.setdefault(('', 'none'), []).extend([q] * n)
    os.makedirs(OUT, exist_ok=True)
    lines = []
    for (cc, nearest), msgs in sorted(groups.items(), key=lambda kv: -len(kv[1])):
        ex = list(dict.fromkeys(msgs))[:5]
        name = f'{cc or "all"}-{today.isoformat()}-{nearest}'
        json.dump({'country': cc, 'examples': ex, 'count': len(msgs), 'nearest': nearest, 'action': '', 'done': False},
                  open(os.path.join(OUT, name + '.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
        lines.append(f'- {len(msgs)} x near "{nearest}" ({cc or "all"}): ' + ' | '.join(ex[:2]))
    print(f'Questions to answer, week to {today}:\n' + ('\n'.join(lines) or '- none') + f'\nSent to a person on safety grounds (not turned into questions): {safety}')

if __name__ == '__main__':
    main()
