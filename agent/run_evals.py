"""Score the answer finder against a set of real-style BA messages.
    python3 agent/run_evals.py [agent/evals/denmark-messages.csv]
Prints right / wrong / handed off. Wrong is the number that matters: a wrong answer sent to a BA is worse than a
hand-off to a person. Fix misses by adding words to "Other words BAs use" on the answer, not by changing code."""
import csv, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from guide_lookup import find
path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(os.path.abspath(__file__)), 'evals', 'denmark-messages.csv')
rows = list(csv.DictReader(open(path)))
right = wrong = handoff = top3 = 0
for r in rows:
    res = find(r['city'], r['message'])
    got = res['answer']['id'] if res['answer'] else None
    near = [got] + [o['id'] for o in res['others']]
    top3 += r['expected'] in near
    if res['handoff']:
        handoff += 1; mark = 'HAND OFF' + (' (right one was suggested)' if got == r['expected'] else '')
    elif got == r['expected']:
        right += 1; mark = 'RIGHT'
    else:
        wrong += 1; mark = f'WRONG (gave {got})'
    if mark != 'RIGHT': print(f'{mark:40} {r["message"]}  -> expected {r["expected"]}')
n = len(rows)
print(f'\n{n} messages: {right} answered right, {wrong} answered wrong, {handoff} handed to a person. Right answer in the top 3: {top3} of {n}.')
sys.exit(1 if wrong > n * 0.1 else 0)
