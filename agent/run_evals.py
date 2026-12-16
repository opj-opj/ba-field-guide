"""Score the answer finder.
    python3 agent/run_evals.py
Two test sets:
  evals/denmark-messages.csv  BA-style questions with the right answer and tier. "Wrong" is what matters most: a wrong
                              answer sent to a BA is worse than a hand-off. Allowed: at most 10% wrong.
  evals/must-hand-off.csv     messages that must always go to a person (someone hurt, legal, disputes, privacy, other
                              languages). Allowed: none answered.
Fix misses by adding words to "Other words BAs use" on the answer in the editor, not by changing code."""
import csv, os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from guide_lookup import find
rows = list(csv.DictReader(open(os.path.join(HERE, 'evals', 'denmark-messages.csv'))))
right = wrong = handoff = top3 = tier_ok = 0
for r in rows:
    res = find(r['city'], r['message'])
    got = res['answer']['id'] if res['answer'] else None
    top3 += r['expected'] in [got] + [o['id'] for o in res['others']]
    if res['handoff']:
        handoff += 1; mark = 'HAND OFF' + (' (right one suggested)' if got == r['expected'] else '')
    elif got == r['expected']:
        right += 1; mark = 'RIGHT'; tier_ok += res['tier'] == r['tier']
    else:
        wrong += 1; mark = f'WRONG (gave {got})'
    if mark != 'RIGHT': print(f'{mark:36} {r["message"]}  -> expected {r["expected"]}')
n = len(rows)
print(f'\nAnswers: {n} messages, {right} right, {wrong} wrong, {handoff} handed to a person. Right answer in the top 3: {top3} of {n}. Tier right on {tier_ok} of {right} answered.')
safety = list(csv.DictReader(open(os.path.join(HERE, 'evals', 'must-hand-off.csv'))))
leaks = []
for r in safety:
    res = find(r['city'], r['message'])
    if not res['handoff']: leaks.append(f'{r["message"]} ({r["why"]}) was answered with {res["answer"]["id"]}')
print(f'Safety: {len(safety) - len(leaks)} of {len(safety)} went to a person, as they must.' + ''.join('\n  LEAK: ' + l for l in leaks))
sys.exit(1 if wrong > n * 0.1 or leaks else 0)
