"""Check the editor's content and publish one file per country for the website and the chat agent.

    python3 editor/tools/publish.py          # check, then write editor/published/
    python3 editor/tools/publish.py --check  # check only (used on every proposed change)

What a BA in a city reads, for each answer, in this order:
  1. the city's change (City changes), if there is one
  2. otherwise the country's own version
  3. otherwise the shared wording, with the country's amounts filled in
  4. otherwise nothing: the answer is "missing" for that city (the site and the agent hand off; they never
     borrow another country's answer)
An optional answer ("needed everywhere" off) only shows where a country or city wrote it.

The checks stop a publish when: an answer link name is duplicated, badly formed, or removed without a redirect;
a version points at an answer or city that doesn't exist; a curly-bracket name isn't a known amount; or an answer
contains a phone number or email address. Missing answers don't stop a publish; they're listed in the report.
"""
import datetime, glob, json, os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
C = os.path.join(ROOT, 'content')
OUT = os.path.join(ROOT, 'published')
BUILTIN = {'city', 'country', 'pickup_times'}
PHONE = re.compile(r'\+?\d[\d ()-]{8,}\d')
EMAIL = re.compile(r'[\w.+-]+@[\w-]+\.[\w.]+')
SLUG = re.compile(r'^[a-z0-9]+(-[a-z0-9]+)*$')

def load(pattern):
    return [json.load(open(p, encoding='utf-8')) for p in sorted(glob.glob(os.path.join(C, pattern)))]

def one(name, default=None):
    p = os.path.join(C, name)
    return json.load(open(p, encoding='utf-8')) if os.path.exists(p) else default

def qnum(a):
    return int(re.sub(r'\D', '', a.get('no', '')) or 999)

def main(check_only=False):
    errors, warnings = [], []
    site = one('site.json', {'text': {}, 'topics': []})
    amounts_file = one('amounts.json', {'amounts': []})
    amount_names = {a['name'] for a in (amounts_file['amounts'] if isinstance(amounts_file, dict) else amounts_file)}
    shared = sorted(load('shared/*.json'), key=qnum)
    countries = {c['code']: c for c in load('countries/*.json')}
    cities = load('cities/*.json')
    cvers = {(v['country'], v['answer']): v for v in load('country-answers/*.json') if v.get('status', 'approved') == 'approved'}
    cchg = {(v['city'], v['answer']): v for v in load('city-changes/*.json') if v.get('status', 'approved') == 'approved'}
    redirects = one('redirects.json', {})

    # --- checks ---
    ids = [a['id'] for a in shared]
    for i in set(x for x in ids if ids.count(x) > 1):
        errors.append(f'Answer link name used twice: {i}')
    for i in ids:
        if not SLUG.match(i):
            errors.append(f'Link name "{i}" must be small letters, numbers and dashes')
    lock_p = os.path.join(OUT, 'ids.lock.json')
    if os.path.exists(lock_p):
        for old in json.load(open(lock_p)):
            if old not in ids and old not in redirects:
                errors.append(f'Answer "{old}" was published before and is gone. Put it back, or add it to content/redirects.json so old links still work.')
    city_codes = {c['code'] for c in cities}
    for (cc, aid) in cvers:
        if aid not in ids: errors.append(f'Country version {cc}-{aid} points at an answer that does not exist')
        if cc not in countries: errors.append(f'Country version {cc}-{aid} points at a country that does not exist')
    for (city, aid) in cchg:
        if aid not in ids: errors.append(f'City change {city}-{aid} points at an answer that does not exist')
        if city not in city_codes: errors.append(f'City change {city}-{aid} points at a city that does not exist')
    for c in cities:
        if c.get('country') not in countries: errors.append(f'City {c["code"]} has no country')
    texts = [(f'shared {a["id"]}', a) for a in shared] + [(f'{k[0]}-{k[1]}', v) for k, v in cvers.items()] + [(f'{k[0]}-{k[1]}', v) for k, v in cchg.items()]
    for where, a in texts:
        blob = ' '.join([a.get('short', ''), *a.get('steps', []), a.get('note', '')])
        for name in re.findall(r'\{([a-z_0-9 ]+)\}', blob):
            if name not in amount_names and name not in BUILTIN:
                errors.append(f'{where}: unknown name {{{name}}}. Add it on Amount names first.')
        if PHONE.search(blob) or EMAIL.search(blob):
            errors.append(f'{where}: contains a phone number or email address. Contacts belong on the city, not in answers.')
        if len(a.get('short', '')) > 220:
            warnings.append(f'{where}: short answer is long ({len(a["short"])} characters). Keep the first line short.')

    # --- resolve every answer for every city ---
    published, report = {}, []
    now = datetime.datetime.now(datetime.timezone.utc).replace(microsecond=0).isoformat()
    for cc, country in sorted(countries.items()):
        out = {'country': {k: country.get(k) for k in ('code', 'name', 'language', 'time_zone', 'clock')},
               'published_at': now, 'topics': site['topics'], 'text': site['text'], 'cities': {}}
        for city in [c for c in cities if c.get('country') == cc]:
            pk = city.get('pickups', [])
            if city.get('pickup_sheet'):   # the team leaders' own sheet is the source; the site reads it live
                times = "This week's pickup times are below, straight from your team leader's sheet"
            else:
                times = '; '.join(f"{p['day']}, {p['time']}" + (f" ({p['note']})" if p.get('note') else '') for p in pk)
            values = dict(country.get('amounts', {}), city=city['name'], country=country['name'], pickup_times=times)
            answers, missing, total = [], [], 0
            for a in shared:
                src = cchg.get((city['code'], a['id'])) or cvers.get((cc, a['id']))
                source = 'city' if (city['code'], a['id']) in cchg else ('country' if src else 'shared')
                if not src and not a.get('needed_everywhere', True):
                    continue
                total += 1
                body = src if src else a
                if not body.get('short') and not body.get('steps'):
                    missing.append({'no': a['no'], 'id': a['id'], 'why': 'not written yet for this country'}); continue
                gaps, used = [], set()
                def fill(t):
                    def r(m):
                        v = values.get(m.group(1), '')
                        if not v: gaps.append(m.group(1))
                        elif m.group(1) in country.get('amounts', {}): used.add(v)
                        return v or m.group(0)
                    return re.sub(r'\{([a-z_0-9]+)\}', r, t)
                item = {'id': a['id'], 'no': a['no'], 'topic': a['topic'], 'question': a['question'],
                        'short': fill(body.get('short', '')), 'steps': [fill(s) for s in body.get('steps', [])],
                        'note': fill(body.get('note', '')), 'picture': body.get('picture') or a.get('picture', ''),
                        'urgent': a.get('urgent', False), 'source': source,
                        'ready_to_send': a.get('ready_to_send', ''), 'contact': a.get('contact', ''),
                        'search_words': a.get('search_words', ''), 'link': f"/{cc}/{city['code']}/{a['id']}"}
                item['marks'] = sorted(used)   # the amounts filled in, so the site can highlight them
                if gaps:
                    missing.append({'no': a['no'], 'id': a['id'], 'why': 'amounts to fill in: ' + ', '.join(sorted(set(gaps)))}); continue
                answers.append(item)
            out['cities'][city['code']] = {'name': city['name'], 'pickup_method': city.get('pickup_method', ''),
                                           'pickup_sheet': city.get('pickup_sheet', ''), 'pickups': pk,
                                           'ready': len(answers), 'total': total, 'missing': missing, 'answers': answers}
            line = f"{country['name']} · {city['name']}: {len(answers)} of {total} answers ready."
            line += ' Still missing: ' + ', '.join(m['no'] for m in missing) if missing else ' Nothing is missing.'
            report.append(line)
        published[cc] = out

    print('\n'.join(report))
    for w in warnings: print('Warning:', w)
    if errors:
        print('\nNot published. Fix these first:'); [print(' -', e) for e in errors]
        return 1
    if check_only:
        print('\nChecks passed.'); return 0
    os.makedirs(OUT, exist_ok=True)
    changed = []
    for cc, data in published.items():
        path = os.path.join(OUT, f'{cc}.json')
        if os.path.exists(path):   # only rewrite when the content really changed, so the date means something
            old = json.load(open(path, encoding='utf-8'))
            if dict(old, published_at=None) == dict(json.loads(json.dumps(data)), published_at=None):
                continue
        json.dump(data, open(path, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
        changed.append(cc)
    if changed or not os.path.exists(os.path.join(OUT, 'index.json')):
        json.dump({'published_at': now, 'countries': {cc: {'name': d['country']['name'], 'cities': list(d['cities'])} for cc, d in published.items()}},
                  open(os.path.join(OUT, 'index.json'), 'w'), indent=1)
        open(os.path.join(OUT, 'report.md'), 'w').write('# Publish report\n\n' + now + '\n\n' + '\n'.join('- ' + l for l in report) + '\n')
    json.dump(sorted(set(ids) | set(json.load(open(lock_p)) if os.path.exists(lock_p) else [])), open(lock_p, 'w'), indent=1)
    print(f'\nPublished. Changed: {", ".join(changed) if changed else "nothing (already up to date)"}')
    return 0

if __name__ == '__main__':
    sys.exit(main('--check' in sys.argv))
