"""The agent's hand-off log: what it couldn't answer, cleaned of personal details, kept for a set number of days.

    from handoff_log import log, prune
    log('copenhagen', message, find_result)     # after every message the agent hands to a person
    prune()                                     # daily: deletes entries older than retention_days (agent/settings.json)
"""
import datetime, json, os, re
HERE = os.path.dirname(os.path.abspath(__file__)); REPO = os.path.dirname(HERE)
S = json.load(open(os.path.join(HERE, 'settings.json')))
PATH = os.path.join(REPO, S['log_path'])
RULES = [(re.compile(r'[\w.+-]+@[\w-]+\.[\w.]+'), '[email]'),
         (re.compile(r'\b[A-Z]{2}\d{2}(?: ?[A-Z0-9]{1,4}){3,8}\b'), '[bank number]'),       # IBAN
         (re.compile(r'\b\d{6}-?\d{4}\b'), '[id number]'),                                # Danish CPR and similar
         (re.compile(r'\+?\d[\d ()-]{6,}\d'), '[number]'),
         (re.compile(r'(?i:\b(my name is|i am|i\'m|im|this is|hi|hey|hello))[\s,]+([A-ZÆØÅ][a-zæøå]+)'), r'\1 [name]')]

def clean(text, names=()):
    for rx, to in RULES: text = rx.sub(to, text)
    for n in names:
        if n: text = re.sub(r'\b' + re.escape(n) + r'\b', '[name]', text, flags=re.I)
    return text

def log(city, message, result, names=(), when=None):
    os.makedirs(os.path.dirname(PATH), exist_ok=True)
    rec = {'t': (when or datetime.datetime.now(datetime.timezone.utc)).isoformat(timespec='seconds'), 'city': city,
           'message': clean(message, names), 'why': result.get('why', ''), 'tier': result.get('tier', ''),
           'nearest': (result.get('answer') or {}).get('id', '')}
    with open(PATH, 'a', encoding='utf-8') as f: f.write(json.dumps(rec, ensure_ascii=False) + '\n')
    return rec

def entries():
    if not os.path.exists(PATH): return []
    return [json.loads(l) for l in open(PATH, encoding='utf-8') if l.strip()]

def prune(today=None):
    now = today or datetime.datetime.now(datetime.timezone.utc)
    keep = [e for e in entries() if (now - datetime.datetime.fromisoformat(e['t'])).days < S['retention_days']]
    with open(PATH, 'w', encoding='utf-8') as f:
        for e in keep: f.write(json.dumps(e, ensure_ascii=False) + '\n')
    return len(keep)
