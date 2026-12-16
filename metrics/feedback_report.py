"""Weekly: what BAs said about the answers, and what they searched for that the guide doesn't have.

    FEEDBACK_TOKEN=... python3 metrics/feedback_report.py https://<the guide>      (prints the report)
    ... --save feedback.json                                                      (then: python3 agent/weekly_gaps.py --feedback feedback.json)
Needs the FEEDBACK store connected to the site (docs/18)."""
import json, os, sys, urllib.request
url = sys.argv[1].rstrip('/') + '/api/feedback'
req = urllib.request.Request(url, headers={'authorization': 'Bearer ' + os.environ['FEEDBACK_TOKEN']})
d = json.load(urllib.request.urlopen(req, timeout=20))
if '--save' in sys.argv: json.dump(d, open(sys.argv[sys.argv.index('--save') + 1], 'w'), ensure_ascii=False, indent=1)
print('Answers people said did not help:')
for k, v in sorted(d['answers'].items(), key=lambda kv: -kv[1]['not_helpful']):
    if v['not_helpful']: print(f'  {k}: {v["not_helpful"]} no, {v["helpful"]} yes')
print('Searches with no answer:')
for q, n in sorted(d['searches_with_no_answer'].items(), key=lambda kv: -kv[1])[:30]: print(f'  {n} x {q}')
