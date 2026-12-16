"""Find the right published answer for a BA's message. No AI: plain word matching over the published guide.

This is the baseline an AI agent must beat, and the safe first step (shadow mode): it suggests an answer
and a link, or says "hand off" when it is not sure. It only ever reads editor/published/, so it can never
say something that hasn't been approved.

    python3 agent/guide_lookup.py copenhagen "my app wont let me check in"
"""
import json, os, re, sys

PUB = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'editor', 'published')
SITE = os.environ.get('GUIDE_URL', 'https://field-guide.example.com')   # the live guide's address, set when hosted

# Same clean-up as the Denmark guide's search: one spelling for words BAs write many ways
CANON = [(r"[‘’'`]", ''), (r'\bpick[\s-]*ups?\b', 'pickup'), (r'\bcheck[\s-]*ins?\b', 'checkin'), (r'\bcheck[\s-]*outs?\b', 'checkout'),
         (r'\blog[\s-]*in\b', 'login'), (r'\bsign[\s-]*in\b', 'login'),
         (r'\b(wont|doesnt|dont|will not|does not) let me\b', 'cant'), (r'\bunable to\b', 'cant'), (r'\bwont\b', 'not'), (r'\b(doesnt|dont|didnt|isnt|arent)\b', 'not'),
         (r'\bcannot\b', 'cant')]
STOP = set('a an the i im me my to of in on at for is it can do does how what when where why will be and or if you your we our with this that there are was not get got am have has any app oppizi'.split())
SYN = {'paid': 'pay', 'payment': 'pay', 'salary': 'pay', 'money': 'pay', 'wage': 'pay', 'flyer': 'pack', 'flyers': 'pack', 'leaflet': 'pack',
       'sick': 'cant', 'ill': 'cant', 'cancel': 'change', 'reschedule': 'change', 'rain': 'weather', 'snow': 'weather', 'cold': 'weather',
       'guard': 'security', 'police': 'security', 'friend': 'refer', 'referral': 'refer', 'invite': 'refer'}

def canon(t):
    t = t.lower()
    for a, b in CANON: t = re.sub(a, b, t)
    return t

def stem(w):
    for suf, n in (('ing', 3), ('ies', 3), ('es', 2), ('ed', 2), ('s', 1)):
        if w.endswith(suf) and len(w) > n + 3 and not w.endswith('ss'):
            return w[:-n] + ('y' if suf == 'ies' else '')
    return w

def words(t):
    out = []
    for w in re.findall(r'[a-z0-9æøå]+', canon(t)):
        if w in STOP: continue
        out.append(SYN.get(w, stem(w)))
    return out

def load_city(city):
    for p in sorted(os.listdir(PUB)):
        if p.endswith('.json') and p not in ('index.json', 'ids.lock.json'):
            d = json.load(open(os.path.join(PUB, p), encoding='utf-8'))
            if city in d['cities']:
                return d['country'], d['cities'][city]
    raise SystemExit(f'No city called {city}. Cities: ' + ', '.join(places()))

def places():
    out = []
    for p in sorted(os.listdir(PUB)):
        if p.endswith('.json') and p not in ('index.json', 'ids.lock.json'):
            out += list(json.load(open(os.path.join(PUB, p)))['cities'])
    return out

def find(city, message, top=3):
    """Returns {'answer': best or None, 'others': [...], 'handoff': bool, 'why': str}."""
    country, c = load_city(city)
    q = words(message)
    if not q:
        return {'answer': None, 'others': [], 'handoff': True, 'why': 'nothing to match'}
    scored = []
    for a in c['answers']:
        title = set(words(a['question']))
        body = set(words(' '.join([a['short'], *a['steps'], a['note']])))
        extra = set(words(a.get('search_words', '')))
        s = sum(3 if w in title else 2 if w in extra else 1 if w in body else 0 for w in q)
        if s: scored.append((s / (len(q) + 1), a))
    scored.sort(key=lambda x: -x[0])
    if not scored:
        return {'answer': None, 'others': [], 'handoff': True, 'why': 'no answer shares a word with the message'}
    best, a = scored[0]
    gap = best - (scored[1][0] if len(scored) > 1 else 0)
    sure = best >= 1.0 and gap >= 0.25
    def card(a):
        return {'id': a['id'], 'question': a['question'], 'short': a['short'], 'link': SITE + '/#' + a['link']}
    return {'answer': card(a), 'others': [card(x) for _, x in scored[1:top]], 'handoff': not sure,
            'why': f'score {best:.2f}, lead {gap:.2f}' + ('' if sure else ' (not sure enough to send on its own)')}

if __name__ == '__main__':
    if len(sys.argv) < 3: raise SystemExit(__doc__)
    print(json.dumps(find(sys.argv[1], ' '.join(sys.argv[2:])), ensure_ascii=False, indent=1))
