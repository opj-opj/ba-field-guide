"""Tests for publish.py: run with  python3 editor/tools/test_publish.py
Each test copies the content to a temporary folder, breaks one thing, and checks the publish refuses it."""
import json, os, shutil, subprocess, sys, tempfile

HERE = os.path.dirname(os.path.abspath(__file__)); EDITOR = os.path.dirname(HERE)

def run(mutate):
    tmp = tempfile.mkdtemp(); shutil.copytree(EDITOR, tmp, dirs_exist_ok=True)
    mutate(os.path.join(tmp, 'content'), os.path.join(tmp, 'published'))
    r = subprocess.run([sys.executable, os.path.join(tmp, 'tools', 'publish.py'), '--check'], capture_output=True, text=True)
    shutil.rmtree(tmp, ignore_errors=True); return r.returncode, r.stdout

def edit(path, fn):
    d = json.load(open(path)); fn(d); json.dump(d, open(path, 'w'))

def t_phone(c, p): edit(os.path.join(c, 'shared', 'cant-log-in.json'), lambda d: d['steps'].append('Call +45 12 34 56 78'))
def t_unknown(c, p): edit(os.path.join(c, 'shared', 'when-to-book.json'), lambda d: d.__setitem__('short', 'Posted every {posting_dayy}.'))
def t_removed(c, p):
    os.makedirs(p, exist_ok=True); json.dump(['old-answer'], open(os.path.join(p, 'ids.lock.json'), 'w'))
def t_bad_city(c, p): json.dump({'city': 'nowhere', 'answer': 'move-spot', 'short': 'x', 'steps': []}, open(os.path.join(c, 'city-changes', 'nowhere-move-spot.json'), 'w'))
def t_ok(c, p): pass

cases = [('a clean copy publishes', t_ok, 0), ('a phone number in an answer is refused', t_phone, 1),
         ('an unknown {name} is refused', t_unknown, 1), ('a removed answer without a redirect is refused', t_removed, 1),
         ('a change for a city that does not exist is refused', t_bad_city, 1)]
failed = 0
for name, fn, want in cases:
    code, out = run(fn)
    ok = code == want; failed += not ok
    print(('PASS ' if ok else 'FAIL ') + name)
print(f'{len(cases) - failed} of {len(cases)} passed'); sys.exit(1 if failed else 0)
