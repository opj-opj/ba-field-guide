"""Find the right published answer for a BA's message. No AI: the same search rules as the website.

This is the baseline an AI agent must beat, and the safe first step (shadow mode). It:
  1. hands anything in agent/safety.json straight to a person (legal, disputes, someone hurt, privacy, tricks);
  2. hands non-English messages to a person until the guide has that language;
  3. otherwise finds the best answer for the BA's city, with its tier from doc 09 (Send, Collect, Escalate),
     and hands off when it isn't sure.
It only ever reads editor/published/, so it can never say something that hasn't been approved.

    python3 agent/guide_lookup.py copenhagen "my app wont let me check in"
"""
import json, os, re, subprocess, sys, unicodedata

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(HERE)
PUB = os.path.join(REPO, 'editor', 'published')
SITE = os.environ.get('GUIDE_URL', 'https://field-guide.example.com')

def _ensure_published():
    if not os.path.exists(os.path.join(PUB, 'search.json')):
        subprocess.run([sys.executable, os.path.join(REPO, 'editor', 'tools', 'publish.py')], check=True, capture_output=True)

_ensure_published()
SEARCH = json.load(open(os.path.join(PUB, 'search.json'), encoding='utf-8'))
TIERS = json.load(open(os.path.join(HERE, 'tiers.json'), encoding='utf-8'))
SAFETY = json.load(open(os.path.join(HERE, 'safety.json'), encoding='utf-8'))
SYN = SEARCH.get('synonyms', {})
PATS = []
for p in SEARCH.get('patterns', []):
    try: PATS.append((re.compile(p['pattern']), re.compile(p['not']) if p.get('not') else None, p['answer'], p['weight']))
    except re.error: pass
STOP = set('a an the i im me my to of in on at for is it can do does how what when where why will be and or if you your we our with this that there are was not get got am have has any app oppizi'.split())
CANON = [(r"[‘’'`]", ''), (r'\bpick[\s-]*ups?\b', 'pickup'), (r'\bcheck[\s-]*ins?\b', 'checkin'), (r'\bcheck[\s-]*outs?\b', 'checkout'),
         (r'\bsign[\s-]*ups?\b', 'signup'), (r'\blog[\s-]*in\b', 'login'), (r'\bsign[\s-]*in\b', 'signin'), (r'\bfirst[\s-]*time\b', 'firsttime'),
         (r'\bno[\s-]*one\b', 'noone'), (r'\bgroup[\s-]*chat\b', 'groupchat'), (r'\b(wont|doesnt|dont|will not|does not) let me\b', 'cant'),
         (r'\bunable to\b', 'cant'), (r'\bwont\b', 'not'), (r'\b(doesnt|dont|didnt|isnt|arent)\b', 'not'), (r'\bcannot\b', 'cant')]
SAFE_RULES = [(re.compile(r['find']), r['why']) for r in SAFETY['rules']]
NE = SAFETY['non_english']; NE_LETTERS = re.compile(NE['letters']); NE_WORDS = set(NE['words'])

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
    return [SYN.get(w, stem(w)) for w in re.findall(r'[a-z0-9æøå]+', canon(t)) if w not in STOP]

def _countries():
    out = {}
    for p in sorted(os.listdir(PUB)):
        if p.endswith('.json') and p not in ('index.json', 'ids.lock.json', 'search.json', 'redirects.json'):
            out[p[:-5]] = json.load(open(os.path.join(PUB, p), encoding='utf-8'))
    return out

def _plain(s):
    s = s.lower().replace('ø', 'o').replace('æ', 'ae')
    return ''.join(c for c in unicodedata.normalize('NFKD', s) if not unicodedata.combining(c)).strip()

def resolve_city(name):
    """The guide's city code for a name the platform or a BA uses (København, CPH, Århus...), or None."""
    n = _plain(name)
    for cc, d in _countries().items():
        for code, c in d['cities'].items():
            if n in {_plain(x) for x in [code, c['name'], *c.get('aliases', [])]}:
                return code
    return None

def load_city(city):
    code = city if any(city in d['cities'] for d in _countries().values()) else resolve_city(city)
    for cc, d in _countries().items():
        if code in d['cities']:
            return d, d['cities'][code]
    raise SystemExit(f'No city called {city}. Cities: ' + ', '.join(places()))

def places():
    return [c for d in _countries().values() for c in d['cities']]

def safety_check(message):
    low = canon(message)
    for rx, why in SAFE_RULES:
        if rx.search(low): return why
    toks = re.findall(r'[^\W\d_]+', message.lower())
    if NE_LETTERS.search(message.lower()) or sum(t in NE_WORDS for t in toks) >= 2:
        return NE['why']
    return None

def find(city, message, top=3):
    """Returns {'answer', 'others', 'handoff', 'why', 'tier', 'type'}. handoff=True means a person replies."""
    country, c = load_city(city)
    stop = safety_check(message)
    if stop:
        return {'answer': None, 'others': [], 'handoff': True, 'why': stop, 'tier': 'Escalate', 'type': ''}
    q = words(message)
    if not q:
        return {'answer': None, 'others': [], 'handoff': True, 'why': 'nothing to match', 'tier': 'Escalate', 'type': ''}
    cq = ' ' + re.sub(r'\s+', ' ', re.sub(r'[^a-z0-9æøå ]+', ' ', canon(message))).strip() + ' '
    boost = {}
    for rx, nx, to, w in PATS:
        if rx.search(cq) and not (nx and nx.search(cq)): boost[to] = max(boost.get(to, 0), w)
    scored = []
    for a in c['answers']:
        title = set(words(a['question'])); body = set(words(' '.join([a['short'], *a['steps'], a['note']])))
        extra = set(words(a.get('search_words', '')))
        s = sum(3 if w in title else 2 if w in extra else 1 if w in body else 0 for w in q) / (len(q) + 1) + boost.get(a['id'], 0) / 4
        if s: scored.append((s, a))
    scored.sort(key=lambda x: -x[0])
    if not scored:
        return {'answer': None, 'others': [], 'handoff': True, 'why': 'no answer matches the message', 'tier': 'Escalate', 'type': ''}
    best, a = scored[0]
    gap = best - (scored[1][0] if len(scored) > 1 else 0)
    sure = best >= 1.0 and gap >= 0.25
    typ, tier = TIERS['answers'].get(a['id'], ['', TIERS['default']])
    def card(x):
        return {'id': x['id'], 'question': x['question'], 'short': x['short'], 'link': SITE + '/#' + x['link']}
    return {'answer': card(a), 'others': [card(x) for _, x in scored[1:top]], 'handoff': not sure, 'tier': tier, 'type': typ,
            'why': f'score {best:.2f}, lead {gap:.2f}' + ('' if sure else ' (not sure enough to send on its own)')}

if __name__ == '__main__':
    if len(sys.argv) < 3: raise SystemExit(__doc__)
    print(json.dumps(find(sys.argv[1], ' '.join(sys.argv[2:])), ensure_ascii=False, indent=1))
