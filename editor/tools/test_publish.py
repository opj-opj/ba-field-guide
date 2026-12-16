"""Tests for publish.py: run with  python3 editor/tools/test_publish.py
Each test copies the content to a temporary folder, changes one thing, and checks what the publish does."""
import json, os, shutil, subprocess, sys, tempfile

HERE = os.path.dirname(os.path.abspath(__file__)); EDITOR = os.path.dirname(HERE)

def run(mutate, check=True, today='2026-12-16'):
    tmp = tempfile.mkdtemp(); shutil.copytree(EDITOR, os.path.join(tmp, 'editor'), dirs_exist_ok=True,
                                              ignore=shutil.ignore_patterns('site', 'published', 'build'))
    c = os.path.join(tmp, 'editor', 'content'); p = os.path.join(tmp, 'editor', 'published')
    mutate(c, p)
    args = [sys.executable, os.path.join(tmp, 'editor', 'tools', 'publish.py'), '--today', today] + (['--check'] if check else [])
    r = subprocess.run(args, capture_output=True, text=True)
    out = {}
    if not check and r.returncode == 0:
        out = {f[:-5]: json.load(open(os.path.join(p, f))) for f in os.listdir(p) if f in ('dk.json', 'us.json')}
        out['report'] = open(os.path.join(p, 'report.md')).read()
    shutil.rmtree(tmp, ignore_errors=True)
    return r.returncode, r.stdout, out

def edit(path, fn):
    d = json.load(open(path)); fn(d); json.dump(d, open(path, 'w'))
def J(c, *p): return os.path.join(c, *p)

def t_ok(c, p): pass
def t_phone(c, p): edit(J(c, 'shared', 'cant-log-in.json'), lambda d: d['steps'].append('Call +45 12 34 56 78'))
def t_unknown(c, p): edit(J(c, 'shared', 'when-to-book.json'), lambda d: d.__setitem__('short', 'Posted every {posting_dayy}.'))
def t_removed(c, p): os.makedirs(p, exist_ok=True); json.dump(['old-answer'], open(J(p, 'ids.lock.json'), 'w'))
def t_bad_city(c, p): json.dump({'city': 'nowhere', 'answer': 'move-spot', 'short': 'x', 'steps': []}, open(J(c, 'city-changes', 'nowhere-move-spot.json'), 'w'))
def t_24h(c, p): edit(J(c, 'country-answers', 'dk-bad-weather.json'), lambda d: d['steps'].append('Message us before 17:00.'))
def t_employee(c, p): edit(J(c, 'shared', 'how-much.json'), lambda d: d.__setitem__('note', 'As an employee you get paid monthly.'))
def t_name(c, p): edit(J(c, 'messages', 'dk-friend.json'), lambda d: d.__setitem__('text', 'Message Olivia on WhatsApp'))
def t_bad_redirect(c, p): edit(J(c, 'redirects.json'), lambda d: d.__setitem__('old-thing', 'does-not-exist'))
def t_unknown_block(c, p): edit(J(c, 'countries', 'dk.json'), lambda d: d['blocks'].append('fireworks'))
def t_payday_no_rule(c, p): edit(J(c, 'countries', 'dk.json'), lambda d: d.pop('pay'))
def t_campaign(c, p): edit(J(c, 'campaigns', 'dk-uber-eats.json'), lambda d: d.__setitem__('amounts', {'pay_per_mission': '999 DKK'}))
def t_notice(c, p):
    json.dump({'country': 'dk', 'city': 'aarhus', 'text': 'Holiday pickups this week.', 'from': '2026-12-14', 'until': '2026-12-20', 'status': 'approved'}, open(J(c, 'notices', 'a.json'), 'w'))
    json.dump({'country': 'dk', 'text': 'Old notice.', 'until': '2026-12-01', 'status': 'approved'}, open(J(c, 'notices', 'b.json'), 'w'))
def t_drop_locked(c, p): edit(J(c, 'countries', 'dk.json'), lambda d: d.__setitem__('blocks', ['topics', 'pay-day', 'urgent']))

cases = [('a clean copy publishes', t_ok, 0), ('a phone number in an answer is refused', t_phone, 1),
         ('an unknown {name} is refused', t_unknown, 1), ('a removed answer without a redirect is refused', t_removed, 1),
         ('a change for a city that does not exist is refused', t_bad_city, 1), ('a 24-hour time in a 12-hour country is refused', t_24h, 1),
         ('"employee" is refused (freelance wording)', t_employee, 1), ('her name or WhatsApp in a message is refused', t_name, 1),
         ('a redirect to an answer that does not exist is refused', t_bad_redirect, 1), ('an unknown block is refused', t_unknown_block, 1),
         ('the pay-day block without a pay rule is refused', t_payday_no_rule, 1)]
failed = 0
for name, fn, want in cases:
    code, out, _ = run(fn)
    ok = code == want; failed += not ok
    print(('PASS ' if ok else 'FAIL ') + name + ('' if ok else '\n' + out[-600:]))

def expect(name, ok):
    global failed; failed += not ok; print(('PASS ' if ok else 'FAIL ') + name)
code, _, out = run(t_campaign, check=False)
hm = [a for a in out['dk']['cities']['aarhus']['answers'] if a['id'] == 'how-much'][0]
expect("a campaign's amount wins over the country's, in every city of the campaign", '999 DKK' in hm['short'] + ' '.join(hm['steps']) and '999 DKK' in hm['marks'])
code, _, out = run(t_notice, check=False)
expect('a notice shows only in its city and only between its dates',
       [n['text'] for n in out['dk']['cities']['aarhus']['notices']] == ['Holiday pickups this week.'] and out['dk']['cities']['copenhagen']['notices'] == [])
code, _, out = run(t_ok, check=False)
expect('draft answers (Q31 to Q41) are kept out of the site but listed for approval',
       not any(a['no'] == 'Q31' for a in out['dk']['cities']['copenhagen']['answers']) and 'Q31' in out['report'])
expect('team leader sheet links are not in the public files', 'docs.google.com' not in json.dumps(out['dk']))
code, _, out = run(t_drop_locked, check=False)
expect('urgent help and who to message are always shown, urgent first',
       [b['id'] for b in out['dk']['blocks']][0] == 'urgent' and 'who-to-message' in [b['id'] for b in out['dk']['blocks']])
total = len(cases) + 6
print(f'{total - failed} of {total} passed'); sys.exit(1 if failed else 0)
