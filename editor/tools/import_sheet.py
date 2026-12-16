"""Import the draft Google Sheet (one CSV per tab) into the editor's content files.

    python3 editor/tools/import_sheet.py [folder-with-csvs]

Default folder: reference/draft-sheet. Each tab is read by its own layout:
  Shared wording     -> content/shared/<link name>.json
  Website text       -> content/site.json (headings, messages, topics)
  Amount names       -> content/amounts.json
  Countries and cities -> content/countries/<code>.json, content/cities/<country>-<city>.json
  <country> tabs     -> amounts in the country file; the country's own versions in content/country-answers/
  City changes       -> content/city-changes/<city>-<answer>.json
  Pickup times       -> the pickups list on each city
The sheet stays usable while the editor is trialled: re-run this to bring the editor up to date.
"""
import csv, json, os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))          # editor/
REPO = os.path.dirname(ROOT)
SRC = sys.argv[1] if len(sys.argv) > 1 else os.path.join(REPO, 'reference', 'draft-sheet')
OUT = os.path.join(ROOT, 'content')

def rows(name):
    p = os.path.join(SRC, name + '.csv')
    return list(csv.reader(open(p, encoding='utf-8'))) if os.path.exists(p) else []

def cell(r, i):
    return r[i].strip() if i < len(r) else ''

def lines(s):
    return [x.strip().lstrip('•').strip() for x in s.split('\n') if x.strip()]

def write(rel, data):
    p = os.path.join(OUT, rel)
    os.makedirs(os.path.dirname(p), exist_ok=True)
    json.dump(data, open(p, 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
    open(p, 'a').write('\n')

def kind(short, steps):
    text = short + ' ' + ' '.join(steps)
    if not short and not steps:
        return 'own'
    return 'fill' if re.search(r'\{[a-z_]+\}', text) else 'shared'

def main():
    # topics and website text
    site = {'text': {}, 'topics': []}
    for r in rows('Website_text'):
        no = cell(r, 0)
        if re.fullmatch(r'W\d+', no) and cell(r, 2) and cell(r, 4):
            site['text'][cell(r, 4)] = cell(r, 2)
        if re.fullmatch(r'T\d+', no) and cell(r, 2):
            site['topics'].append({'no': no, 'name': cell(r, 2), 'sub': cell(r, 3), 'link': cell(r, 4)})
    write('site.json', site)

    # amount names
    amounts = []
    for r in rows('Amount_names'):
        if re.fullmatch(r'A\d+', cell(r, 0)) and cell(r, 2).startswith('{'):
            amounts.append({'no': cell(r, 0), 'label': cell(r, 1), 'name': cell(r, 2).strip('{}'), 'example': cell(r, 3)})
    write('amounts.json', {'amounts': amounts})
    by_label = {a['label']: a['name'] for a in amounts}

    # shared wording
    topic_no = {t['no']: t['link'] for t in site['topics']}
    n = 0
    for r in rows('Shared_wording'):
        no, link = cell(r, 0), cell(r, 10)
        if not re.fullmatch(r'Q\d+', no) or not cell(r, 3):
            continue
        short, steps = cell(r, 5), lines(cell(r, 6))
        prev = os.path.join(OUT, 'shared', f'{link}.json')   # keep fields that only exist in the editor
        keep = json.load(open(prev)) if os.path.exists(prev) else {}
        write(f'shared/{link}.json', {
            'no': no, 'id': link, 'topic': topic_no.get(cell(r, 1), cell(r, 1)), 'question': cell(r, 3),
            'needed_everywhere': cell(r, 4).lower() != 'no', 'short': short, 'steps': steps,
            'note': cell(r, 7), 'picture': cell(r, 8), 'urgent': cell(r, 9).lower() == 'yes',
            'type': kind(short, steps), 'ready_to_send': keep.get('ready_to_send', ''), 'contact': keep.get('contact', ''),
            'search_words': keep.get('search_words', '')})
        n += 1
    shared_ids = {json.load(open(os.path.join(OUT, 'shared', f)))['no']: f[:-5] for f in os.listdir(os.path.join(OUT, 'shared'))}

    # countries and cities
    countries, cities = {}, {}
    for r in rows('Countries_and_cities')[5:]:
        if cell(r, 0) and cell(r, 1):
            countries[cell(r, 0)] = {'code': cell(r, 1), 'name': cell(r, 0), 'owner': cell(r, 2), 'backup': cell(r, 3),
                                     'language': 'English', 'time_zone': '', 'clock': '12-hour', 'amounts': {}}
        if cell(r, 6) and cell(r, 8):
            cities[cell(r, 6)] = {'code': cell(r, 8), 'name': cell(r, 6), 'country_name': cell(r, 7), 'owner': cell(r, 9),
                                  'backup': cell(r, 10), 'pickup_method': 'team-leader', 'pickup_sheet': '', 'pickups': []}

    # each country's tab: amounts and its own versions
    versions = 0
    for cname, c in countries.items():
        tab = rows(re.sub(r'[^A-Za-z0-9]+', '_', cname))
        for r in tab:
            no = cell(r, 0)
            if re.fullmatch(r'A\d+', no) and cell(r, 2) and cell(r, 5):
                c['amounts'][by_label.get(cell(r, 2), cell(r, 2))] = cell(r, 5)
            if re.fullmatch(r'Q\d+', no) and no in shared_ids and (cell(r, 5) or cell(r, 6)):
                write(f"country-answers/{c['code']}-{shared_ids[no]}.json", {
                    'country': c['code'], 'answer': shared_ids[no], 'short': cell(r, 5), 'steps': lines(cell(r, 6)),
                    'note': cell(r, 7), 'picture': cell(r, 8), 'status': 'approved'})
                versions += 1
    if 'Denmark' in countries:
        countries['Denmark']['time_zone'] = 'Europe/Copenhagen'
    if 'United States' in countries:
        countries['United States']['time_zone'] = 'America/New_York'

    # pickups (weekly rows) onto their city
    for r in rows('Pickup_times')[4:]:
        if cell(r, 0) in cities and cell(r, 1) and cell(r, 2):
            cities[cell(r, 0)]['pickups'].append({'day': cell(r, 1), 'time': cell(r, 2), 'address': cell(r, 3), 'note': cell(r, 4)})

    # city changes
    changes = 0
    for r in rows('City_changes')[5:]:
        city, what = cell(r, 0), cell(r, 2)
        m = re.match(r'(Q\d+)\b', what)
        if city in cities and m and m.group(1) in shared_ids and (cell(r, 5) or cell(r, 6)):
            write(f"city-changes/{cities[city]['code']}-{shared_ids[m.group(1)]}.json", {
                'city': cities[city]['code'], 'answer': shared_ids[m.group(1)], 'short': cell(r, 5),
                'steps': lines(cell(r, 6)), 'note': cell(r, 7), 'picture': cell(r, 8), 'status': 'approved'})
            changes += 1

    code_of = {name: c['code'] for name, c in countries.items()}
    for c in countries.values():
        write(f"countries/{c['code']}.json", c)
    for city in cities.values():
        city['country'] = code_of.get(city.pop('country_name'), '')
        rel = f"cities/{city['country']}-{city['code']}.json"
        old = os.path.join(OUT, rel)
        if os.path.exists(old):   # keep what was set in the editor and isn't in the sheet
            prev = json.load(open(old, encoding='utf-8'))
            for k in ('pickup_method', 'pickup_sheet', 'place', 'address', 'group_link', 'team_leaders'):
                if prev.get(k):
                    city[k] = prev[k]
        write(rel, city)
    print(f"{n} shared answers, {len(countries)} countries, {len(cities)} cities, {versions} country versions, {changes} city changes -> {OUT}")

if __name__ == '__main__':
    main()
