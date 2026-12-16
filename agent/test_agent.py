"""Tests for the hand-off log, the weekly gaps report, city names and the anonymiser.  python3 agent/test_agent.py"""
import csv, datetime, importlib, io, json, os, shutil, subprocess, sys, tempfile
HERE = os.path.dirname(os.path.abspath(__file__)); REPO = os.path.dirname(HERE); sys.path.insert(0, HERE)
fails = 0
def ok(c, m):
    global fails; fails += not c; print(('PASS ' if c else 'FAIL ') + m)
import guide_lookup as G, handoff_log as H
ok(G.resolve_city('København') == 'copenhagen' and G.resolve_city('CPH') == 'copenhagen' and G.resolve_city('Århus') == 'aarhus', 'City names: København, CPH and Århus are understood')
ok(G.resolve_city('Narnia') is None, 'City names: an unknown city is not guessed')
c = H.clean('Hi, my name is Maja, call +45 12 34 56 78 or maja@mail.dk, CPR 010203-1234, IBAN DK50 0040 0440 1162 43', names=['Maja'])
ok('Maja' not in c and '12 34' not in c and '@' not in c and '1234' not in c and '0440' not in c, 'Clean-up removes the name, phone, email, ID and bank number: ' + c)
tmp = tempfile.mkdtemp(); H.PATH = os.path.join(tmp, 'log.jsonl')
now = datetime.datetime(2026, 12, 16, 10, tzinfo=datetime.timezone.utc)
for msg, city in [('where do i collect my flyers', 'copenhagen'), ('where do i pick up the flyers', 'copenhagen'), ('I got hurt on my mission', 'aarhus')]:
    H.log(city, msg, G.find(city, msg), when=now)
H.log('odense', 'old message', {'why': 'x'}, when=now - datetime.timedelta(days=40))
ok(H.prune(today=now) == 3, 'The log deletes entries older than 30 days')
import weekly_gaps as W
W.OUT = os.path.join(tmp, 'questions'); out = io.StringIO(); sys.stdout = out
W.main(['--today', '2026-12-16']); sys.stdout = sys.__stdout__
files = os.listdir(W.OUT); txt = out.getvalue()
ok(len(files) >= 1 and 'Sent to a person on safety grounds (not turned into questions): 1' in txt, 'Weekly gaps: groups hand-offs into questions, and keeps safety cases out')
exp = os.path.join(tmp, 'export.csv'); open(exp, 'w').write('message,city\n"Hi I\'m Jonas, my packs wont scan",aarhus\n')
r = subprocess.run([sys.executable, os.path.join(HERE, 'tools', 'anonymise_export.py'), exp], capture_output=True, text=True)
ok('Jonas' not in r.stdout and 'packs wont scan' in r.stdout, 'Anonymiser: turns a real export into a test set without names')
shutil.rmtree(tmp)
print('all passed' if not fails else f'{fails} failed'); sys.exit(1 if fails else 0)
