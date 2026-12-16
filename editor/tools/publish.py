"""Check the editor's content and publish one file per country for the website and the chat agent.

    python3 editor/tools/publish.py                  # check, then write editor/published/ and editor/build/
    python3 editor/tools/publish.py --check          # check only (runs on every proposed change)
    python3 editor/tools/publish.py --check --base origin/main   # also refuse answers removed since main

What a BA in a city reads, for each answer, in this order:
  1. the city's change (City changes), if there is one
  2. otherwise the country's own version
  3. otherwise the shared wording, with the amounts filled in (the campaign's amounts win over the country's)
  4. otherwise nothing: "not written yet" for that city. The site and the agent never borrow another country's answer.
Drafts are kept but never published. An optional answer ("needed everywhere" off) only shows where it was written.

Outputs
  editor/published/<cc>.json   public: the website and the agent read it
  editor/published/search.json, redirects.json, index.json, report.md
  editor/build/private.json    not public: team leader sheet links and the outgoing (Notify) messages, for the
                               pickup proxy and the agent only
"""
import argparse, datetime, glob, json, os, re, subprocess, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
REPO = os.path.dirname(ROOT)
C = os.path.join(ROOT, 'content')
OUT = os.path.join(ROOT, 'published')
PRIV = os.path.join(ROOT, 'build')
BUILTIN = {'city', 'country', 'pickup_times'}
PHONE = re.compile(r'\+?\d[\d ()-]{8,}\d')
EMAIL = re.compile(r'[\w.+-]+@[\w-]+\.[\w.]+')
SLUG = re.compile(r'^[a-z0-9]+(-[a-z0-9]+)*$')
H24 = re.compile(r'(?<![\d:.])(1[3-9]|2[0-3]|00)[:.]([0-5]\d)(?![\d])')
PLACEHOLDER_OWNER = re.compile(r'^(|name here|tbc|to confirm|\?)$', re.I)
REVIEW_DAYS = 90

def load_all(pattern):
    out = []
    for p in sorted(glob.glob(os.path.join(C, pattern))):
        d = json.load(open(p, encoding='utf-8')); d['_file'] = os.path.relpath(p, C); out.append(d)
    return out

def one(name, default=None):
    p = os.path.join(C, name)
    return json.load(open(p, encoding='utf-8')) if os.path.exists(p) else default

def qnum(a):
    return int(re.sub(r'\D', '', a.get('no', '')) or 999)

def approved(d):
    return d.get('status', 'approved') == 'approved'

def texts_of(d, keys=('short', 'steps', 'note', 'text', 'caption')):
    out = []
    for k in keys:
        v = d.get(k)
        if isinstance(v, list): out += v
        elif isinstance(v, str): out.append(v)
    return ' '.join(out)

def git_ids(base):
    try:
        names = subprocess.run(['git', 'ls-tree', '--name-only', base, 'editor/content/shared/'], cwd=REPO,
                               capture_output=True, text=True, check=True).stdout.split()
        return {os.path.basename(n)[:-5] for n in names if n.endswith('.json')}
    except Exception:
        return None

def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument('--check', action='store_true'); ap.add_argument('--base'); ap.add_argument('--today')
    args = ap.parse_args(argv)
    today = datetime.date.fromisoformat(args.today) if args.today else datetime.date.today()
    errors, warnings = [], []

    site = one('site.json', {'text': {}, 'topics': []})
    amounts_def = one('amounts.json', {'amounts': []})['amounts']
    amount_names = {a['name'] for a in amounts_def}
    shared_all = sorted(load_all('shared/*.json'), key=qnum)
    shared = [a for a in shared_all if approved(a)]
    countries = {c['code']: c for c in load_all('countries/*.json')}
    cities = load_all('cities/*.json')
    cvers_all = load_all('country-answers/*.json')
    cvers = {(v['country'], v['answer']): v for v in cvers_all if approved(v)}
    cchg = {(v['city'], v['answer']): v for v in load_all('city-changes/*.json') if approved(v)}
    campaigns = {c['code']: c for c in load_all('campaigns/*.json')}
    notices = load_all('notices/*.json')
    messages = load_all('messages/*.json')
    outgoing = load_all('outgoing/*.json')
    redirects = one('redirects.json', {})
    rules = one('wording-rules.json', {'rules': []})['rules']
    blocks_cat = {b['id']: b for b in one('blocks.json', {'blocks': []})['blocks']}
    themes = {t['id']: t for t in one('themes.json', {'themes': []})['themes']}
    search = one('search/en.json', {'patterns': [], 'synonyms': {}})
    topic_links = {t['link'] for t in site['topics']}

    # ---------- checks ----------
    ids = [a['id'] for a in shared_all]
    live_ids = {a['id'] for a in shared}
    for i in sorted(set(x for x in ids if ids.count(x) > 1)):
        errors.append(f'Answer link name used twice: {i}')
    for i in ids:
        if not SLUG.match(i): errors.append(f'Link name "{i}" must be small letters, numbers and dashes')
    lock_p = os.path.join(OUT, 'ids.lock.json')
    before = set(json.load(open(lock_p))) if os.path.exists(lock_p) else set()
    if args.base:
        b = git_ids(args.base)
        if b is None: warnings.append(f'Could not read answers on {args.base}; removed-link check skipped')
        else: before |= b
    for old in sorted(before):
        if old not in ids and old not in redirects:
            errors.append(f'Answer "{old}" was published before and is gone. Put it back, or add it to Redirects so old links still work.')
    city_codes = {c['code'] for c in cities}
    for old, new in redirects.items():
        ok = (new[6:] in topic_links) if new.startswith('topic:') else (new in ids)
        if not ok: errors.append(f'Redirect "{old}" points at "{new}", which does not exist')
    for (cc, aid), v in cvers.items():
        if aid not in ids: errors.append(f'Country version {cc}-{aid} points at an answer that does not exist')
        if cc not in countries: errors.append(f'Country version {cc}-{aid} points at a country that does not exist')
    for (city, aid) in cchg:
        if aid not in ids: errors.append(f'City change {city}-{aid} points at an answer that does not exist')
        if city not in city_codes: errors.append(f'City change {city}-{aid} points at a city that does not exist')
    for c in cities:
        if c.get('country') not in countries: errors.append(f'City {c["code"]} has no country')
        if c.get('campaign') and c['campaign'] not in campaigns: errors.append(f'City {c["code"]} is in campaign "{c["campaign"]}", which does not exist')
    for m in messages:
        for aid in m.get('answers', []):
            if aid not in ids: errors.append(f'Message {m["_file"]} is linked to answer "{aid}", which does not exist')
    for n in notices:
        if n.get('country') not in countries: errors.append(f'Notice {n["_file"]} has no country')
        if n.get('city') and n['city'] not in city_codes: errors.append(f'Notice {n["_file"]} is for city "{n["city"]}", which does not exist')
    for cc, ctry in countries.items():
        if ctry.get('theme') and ctry['theme'] not in themes: errors.append(f'{ctry["name"]}: theme "{ctry["theme"]}" is not an approved theme')
        for b in ctry.get('blocks', []):
            if b not in blocks_cat: errors.append(f'{ctry["name"]}: unknown block "{b}"')
        bl = ctry.get('blocks', [])
        if 'pay-day' in bl and not ctry.get('pay'): errors.append(f'{ctry["name"]}: the pay-day block needs the pay rule')
        if 'check-in-help' in bl and not ctry.get('hours'): errors.append(f'{ctry["name"]}: the check-in help block needs the app chat hours')
        if 'zero-reviewed' in bl and not ctry.get('amounts', {}).get('zero_metrics'): errors.append(f'{ctry["name"]}: the zero-reviewed block needs {{zero_metrics}}')
        for who in ('owner', 'backup'):
            if PLACEHOLDER_OWNER.match(str(ctry.get(who, '')).strip()): warnings.append(f'{ctry["name"]}: {who} is not set')

    def check_text(where, blob, cc=None):
        for name in re.findall(r'\{([a-z_0-9 ]+)\}', blob):
            if name not in amount_names and name not in BUILTIN:
                errors.append(f'{where}: unknown name {{{name}}}. Add it on Amount names first.')
        if PHONE.search(blob) or EMAIL.search(blob):
            errors.append(f'{where}: contains a phone number or email address. Contacts belong on the city, not in answers.')
        low = blob.lower()
        for r in rules:
            if re.search(r'\b(' + r['find'] + r')\b', low):
                (errors if r.get('level') == 'error' else warnings).append(f'{where}: "{re.search(r"(" + r["find"] + r")", low).group(1)}". {r["why"]}')
        if cc and countries.get(cc, {}).get('clock', '12-hour') == '12-hour':
            m = H24.search(blob)
            if m: errors.append(f'{where}: "{m.group(0)}" is a 24-hour time. {countries[cc]["name"]} uses the 12-hour clock (for example 3:00 PM).')

    for a in shared_all:
        check_text(f'Shared {a["no"]} {a["id"]}', texts_of(a))
        if len(a.get('short', '')) > 220: warnings.append(f'Shared {a["id"]}: short answer is long ({len(a["short"])} characters). Keep the first line short.')
    for v in cvers_all: check_text(v['_file'], texts_of(v), v.get('country'))
    for (city, aid), v in cchg.items():
        cc = next((c['country'] for c in cities if c['code'] == city), None); check_text(f'city change {city}-{aid}', texts_of(v), cc)
    for m in messages: check_text(m['_file'], texts_of(m, ('title', 'who', 'when', 'text')), m.get('country'))
    for n in notices: check_text(n['_file'], texts_of(n, ('text',)), n.get('country'))
    for o in outgoing: check_text(o['_file'], texts_of(o, ('text',)), o.get('country'))
    for cc, ctry in countries.items():
        for k, v in ctry.get('amounts', {}).items(): check_text(f'{ctry["name"]} amount {k}', str(v), cc)
    for c in cities:
        for p in c.get('pickups', []): check_text(f'{c["name"]} pickup', f'{p.get("time", "")} {p.get("note", "")}', c.get('country'))

    # ---------- resolve every answer for every city ----------
    published, private, report = {}, {'sheets': {}, 'outgoing': {}}, []
    review, langs, drafts = [], [], []
    now = datetime.datetime.now(datetime.timezone.utc).replace(microsecond=0).isoformat()
    for cc, country in sorted(countries.items()):
        theme = themes.get(country.get('theme') or 'oppizi') or next(iter(themes.values()), {'colours': {}})
        bl = list(country.get('blocks') or ['urgent', 'who-to-message', 'topics'])
        for locked in [b for b, d in blocks_cat.items() if d.get('locked')]:
            if locked not in bl: bl.append(locked); warnings.append(f'{country["name"]}: "{blocks_cat[locked]["name"]}" is always shown, so it was added')
        if 'urgent' in bl:   # guardrail: urgent help comes first (only notices may sit above it)
            bl.remove('urgent'); bl.insert(1 if bl and bl[0] == 'notices' else 0, 'urgent')
        cmsgs = sorted([m for m in messages if m.get('country') == cc and approved(m)], key=lambda m: m.get('order', 99))
        out = {'country': {k: country.get(k) for k in ('code', 'name', 'language', 'time_zone', 'clock')},
               'published_at': now, 'topics': site['topics'], 'text': site['text'], 'theme': theme.get('colours', {}),
               'blocks': [dict(blocks_cat[b], id=b) for b in bl if b in blocks_cat],
               'hours': country.get('hours'), 'pay': country.get('pay'), 'channels': country.get('channels', {}),
               'contacts': country.get('contacts', []), 'amounts': country.get('amounts', {}),
               'messages': [{k: m.get(k, '') for k in ('key', 'title', 'who', 'when', 'text', 'answers', 'note')} for m in cmsgs],
               'cities': {}}
        private['outgoing'][cc] = [{k: o.get(k) for k in ('type', 'alert', 'text', 'opens', 'sent_by', 'status', 'note')}
                                   for o in sorted(outgoing, key=lambda o: int(o['type'][1:])) if o.get('country') == cc]
        nd = sorted([o['type'] for o in outgoing if o.get('country') == cc and not approved(o)], key=lambda t: int(t[1:]))
        if nd: drafts.append(f'{country["name"]}: outgoing messages still drafts: {", ".join(nd)}')
        cd = [v['answer'] for v in cvers_all if v.get('country') == cc and not approved(v)]
        if cd: drafts.append(f'{country["name"]}: country versions waiting for approval: {", ".join(cd)}')
        # review dates: an answer counts as checked for a country when its country version, or the shared wording, has a recent date
        stale = []
        for a in shared:
            v = cvers.get((cc, a['id'])); d = (v or {}).get('last_checked') or a.get('last_checked')
            try: age = (today - datetime.date.fromisoformat(d)).days if d else None
            except ValueError: age = None
            if age is None or age > REVIEW_DAYS: stale.append(a['no'])
        if stale: review.append(f'{country["name"]}: {len(stale)} answers not checked in the last {REVIEW_DAYS} days (or never): {", ".join(stale)}')
        if (country.get('language') or 'English').lower() != 'english':
            fb = [a['no'] for a in shared if (cc, a['id']) not in cvers]
            if fb: langs.append(f'{country["name"]} ({country["language"]}): {len(fb)} answers still in English: {", ".join(fb)}')
        for city in [c for c in cities if c.get('country') == cc]:
            camp = campaigns.get(city.get('campaign') or '')
            if camp and not approved(camp): camp = None
            values = dict(country.get('amounts', {}))
            if camp: values.update({k: v for k, v in camp.get('amounts', {}).items() if v})
            pk = city.get('pickups', [])
            if city.get('pickup_sheet'):
                times = "This week's pickup times are below, straight from your team leader's sheet"
                m = re.search(r'/d/([A-Za-z0-9_-]{20,})', city['pickup_sheet'])
                if m: private['sheets'][f'{cc}/{city["code"]}'] = m.group(1)
            else:
                times = '; '.join(f"{p['day']}, {p['time']}" + (f" ({p['note']})" if p.get('note') else '') for p in pk)
            values.update(city=city['name'], country=country['name'], pickup_times=times)
            answers, missing, total = [], [], 0
            for a in shared:
                src = cchg.get((city['code'], a['id'])) or cvers.get((cc, a['id']))
                source = 'city' if (city['code'], a['id']) in cchg else ('country' if src else 'shared')
                if not src and not a.get('needed_everywhere', True):
                    continue
                total += 1
                body = a if (not src or src.get('adds_only_media')) else src
                if not body.get('short') and not body.get('steps'):
                    missing.append({'no': a['no'], 'id': a['id'], 'question': a['question'], 'topic': a['topic'], 'why': 'not written yet for this country'}); continue
                gaps, used = [], set()
                def fill(t):
                    def r(m):
                        v = values.get(m.group(1), '')
                        if not v: gaps.append(m.group(1))
                        elif m.group(1) in country.get('amounts', {}) or (camp and m.group(1) in camp.get('amounts', {})): used.add(v)
                        return v or m.group(0)
                    return re.sub(r'\{([a-z_0-9]+)\}', r, t)
                media = src if src and (src.get('picture') or src.get('video')) else a
                item = {'id': a['id'], 'no': a['no'], 'topic': a['topic'], 'question': a['question'],
                        'short': fill(body.get('short', '')), 'steps': [fill(s) for s in body.get('steps', [])],
                        'note': fill(body.get('note', '')), 'picture': media.get('picture', ''), 'caption': media.get('caption', ''),
                        'video': media.get('video', ''), 'urgent': a.get('urgent', False), 'source': source,
                        'messages': [m['key'] for m in cmsgs if a['id'] in m.get('answers', [])],
                        'search_words': a.get('search_words', ''), 'link': f"/{cc}/{city['code']}/{a['id']}", 'marks': sorted(used)}
                if gaps:
                    missing.append({'no': a['no'], 'id': a['id'], 'question': a['question'], 'topic': a['topic'], 'why': 'amounts to fill in: ' + ', '.join(sorted(set(gaps)))}); continue
                answers.append(item)
            live = [{'text': n['text'], 'until': n.get('until', '')} for n in notices if approved(n) and n.get('country') == cc
                    and (not n.get('city') or n['city'] == city['code'])
                    and (not n.get('from') or datetime.date.fromisoformat(n['from']) <= today)
                    and (not n.get('until') or datetime.date.fromisoformat(n['until']) >= today)]
            out['cities'][city['code']] = {'name': city['name'], 'aliases': city.get('aliases', []),
                                           'pickup_method': city.get('pickup_method', ''), 'pickups_live': bool(city.get('pickup_sheet')),
                                           'pickups': pk, 'campaign': camp['name'] if camp else '', 'notices': live,
                                           'ready': len(answers), 'total': total, 'missing': missing, 'answers': answers}
            line = f"{country['name']} · {city['name']}: {len(answers)} of {total} answers ready."
            line += ' Still missing: ' + ', '.join(m['no'] for m in missing) if missing else ' Nothing is missing.'
            report.append(line)
        published[cc] = out
    sd = [a['no'] for a in shared_all if not approved(a)]
    if sd: drafts.insert(0, f'Shared wording waiting for approval: {", ".join(sd)}')

    print('\n'.join(report))
    for w in warnings: print('Warning:', w)
    if errors:
        print('\nNot published. Fix these first:'); [print(' -', e) for e in errors]
        return 1
    if args.check:
        print('\nChecks passed.'); return 0

    os.makedirs(OUT, exist_ok=True); os.makedirs(PRIV, exist_ok=True)
    changed = []
    for cc, data in published.items():
        path = os.path.join(OUT, f'{cc}.json')
        if os.path.exists(path):   # only rewrite when the content really changed, so the date means something
            old = json.load(open(path, encoding='utf-8'))
            if dict(old, published_at=None) == dict(json.loads(json.dumps(data)), published_at=None):
                continue
        json.dump(data, open(path, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
        changed.append(cc)
    json.dump({'patterns': search.get('patterns', []), 'synonyms': search.get('synonyms', {})},
              open(os.path.join(OUT, 'search.json'), 'w', encoding='utf-8'), ensure_ascii=False)
    json.dump(redirects, open(os.path.join(OUT, 'redirects.json'), 'w'), indent=1)
    json.dump({'published_at': now, 'countries': {cc: {'name': d['country']['name'], 'cities': list(d['cities'])} for cc, d in published.items()}},
              open(os.path.join(OUT, 'index.json'), 'w'), indent=1)
    json.dump(private, open(os.path.join(PRIV, 'private.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    rep = ['# Publish report', '', now, '', '## Answers per city', *['- ' + l for l in report]]
    if drafts: rep += ['', '## Waiting for approval', *['- ' + d for d in drafts]]
    if review: rep += ['', '## To check (owner review)', *['- ' + r for r in review]]
    if langs: rep += ['', '## Still in English', *['- ' + l for l in langs]]
    if warnings: rep += ['', '## Warnings', *['- ' + w for w in warnings]]
    open(os.path.join(OUT, 'report.md'), 'w').write('\n'.join(rep) + '\n')
    json.dump(sorted(set(ids) | before), open(lock_p, 'w'), indent=1)
    print(f'\nPublished. Changed: {", ".join(changed) if changed else "nothing (already up to date)"}')
    return 0

if __name__ == '__main__':
    sys.exit(main())
