"""Turn an export of real BA messages into a test set, with personal details removed.

    python3 agent/tools/anonymise_export.py export.csv --names names.txt > agent/evals/real-messages.csv

export.csv needs a "message" column (and "city" if you have it). names.txt: one first or last name per line (BAs, team
leaders), so they are removed too. The output has empty "expected" and "tier" columns for a person to fill in, using the
answer link names (doc 04) and the tiers in doc 09. Read every row before committing it: the clean-up catches most
details, not all."""
import argparse, csv, os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from handoff_log import clean
ap = argparse.ArgumentParser(); ap.add_argument('export'); ap.add_argument('--names')
a = ap.parse_args()
names = [l.strip() for l in open(a.names, encoding='utf-8')] if a.names else []
w = csv.writer(sys.stdout); w.writerow(['message', 'city', 'expected', 'tier'])
for r in csv.DictReader(open(a.export, encoding='utf-8')):
    m = clean(r.get('message', ''), names).strip()
    if m: w.writerow([m, r.get('city', ''), '', ''])
