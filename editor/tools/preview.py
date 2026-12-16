"""Build the website from the published files, using Scott's preview design (reference/draft-website).

    python3 editor/tools/preview.py      # after publish.py; writes editor/site/

editor/site/ then holds:
  index.html             the guide, a page for every country and city (links: #/dk/copenhagen/cant-check-in)
  published/<cc>.json    what the chat agent reads (the same content)
  admin/                 the editor (Decap CMS) for ops
Cities with a team leader pickup sheet show this week's pickups live from it.
"""
import glob, json, os, re, shutil

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
REPO = os.path.dirname(ROOT)
PUB = os.path.join(ROOT, 'published')
SITE = os.path.join(ROOT, 'site')
TEMPLATE = os.path.join(REPO, 'reference', 'draft-website', 'field-guide-website.html')

def main():
    data = {os.path.basename(p)[:-5]: json.load(open(p, encoding='utf-8')) for p in glob.glob(os.path.join(PUB, '*.json'))
            if not p.endswith(('index.json', 'ids.lock.json'))}
    places, countries, rows, urgent, sheets = {}, {}, [], [], {}
    topics, text = [], {}
    for cc, d in sorted(data.items()):
        topics = d['topics']; text = d['text']
        tix = {t['link']: i for i, t in enumerate(topics)}
        countries[cc] = d['country']['name']
        places[cc] = {'n': d['country']['name'], 'c': cc}
        first = None
        for code, city in d['cities'].items():
            key = f'{cc}/{code}'
            places[key] = {'n': city['name'], 'c': cc, 'k': code[:3]}
            m = re.search(r'/d/([A-Za-z0-9_-]{20,})', city.get('pickup_sheet', ''))
            if m: sheets[key] = m.group(1)
            have = {a['id']: a for a in city['answers']}
            order = sorted([(a['no'], a['id'], a['question'], a['topic']) for a in city['answers']] +
                           [(x['no'], x['id'], None, None) for x in city['missing']], key=lambda t: int(t[0][1:]))
            for no, aid, q, topic in order:
                a = have.get(aid)
                if a:
                    marks = a.get('marks', [])
                    rows.append({'city': key, 'cityOnly': False, 'topic': tix.get(a['topic'], 0), 'id': aid, 'question': a['question'],
                                 'short': a['short'], 'steps': a['steps'], 'note': a['note'], 'picture': a['picture'], 'marks': marks})
                    if a['urgent'] and aid not in urgent: urgent.append(aid)
                else:
                    src = next((x for c2 in d['cities'].values() for x in c2['answers'] if x['id'] == aid), None)
                    rows.append({'city': key, 'cityOnly': False, 'topic': tix.get(src['topic'], 0) if src else 0, 'id': aid,
                                 'question': src['question'] if src else aid, 'short': '', 'steps': [], 'note': '', 'picture': '', 'marks': []})
            first = first or city
        # the country page: the same answers, with anything that differs by city sent to the city pages
        if first:
            per = {}
            for code, city in d['cities'].items():
                for a in city['answers']:
                    per.setdefault(a['id'], set()).add(json.dumps([a['short'], a['steps']]))
            for a in first['answers']:
                differs = len(per.get(a['id'], ())) > 1 or a['source'] == 'city' or a['id'] == 'pickup-times'
                rows.append({'city': cc, 'cityOnly': differs, 'topic': tix.get(a['topic'], 0), 'id': a['id'], 'question': a['question'],
                             'short': '' if differs else a['short'], 'steps': [] if differs else a['steps'], 'note': '' if differs else a['note'],
                             'picture': a['picture'], 'marks': []})
    D = {'places': places, 'countries': countries, 'topics': [[t['name'], t['sub']] for t in topics], 'rows': rows,
         'urgent': urgent, 'text': {k: text.get(k, '') for k in ('home_title', 'home_intro', 'urgent_title')}}
    html = open(TEMPLATE, encoding='utf-8').read()
    a = html.index('const D='); b = html.index(';let city=', a)
    html = html[:a] + 'const D=' + json.dumps(D, ensure_ascii=False).replace('</', '<\\/') + html[b:]
    live = open(os.path.join(ROOT, 'site-src', 'pickups.js')).read()
    hook = ("<script>" + live + "\n(function(){var S=" + json.dumps(sheets) + ",C={};"
            "function fill(){var p=location.hash.replace(/^#\\/?/,'').split('/');var key=p.slice(0,2).join('/'),id=S[key];"
            "var el=document.getElementById('pickup-times');if(!id||!el||el.querySelector('.live'))return;"
            "var box=document.createElement('div');box.className='live good';box.innerHTML='<strong>This week</strong>Loading the pickup times...';"
            "var an=el.querySelector('.an')||el,ft=an.querySelector('.foot');ft?an.insertBefore(box,ft):an.appendChild(box);"
            "var show=function(t){var r=Pickups.upcoming(t,new Date(),14);box.innerHTML='<strong>Next pickups</strong>'+(r.pickups.length?r.pickups.slice(0,6).map(function(x){return x.text+(x.who?' with '+x.who:'')}).join('<br>'):'No pickups posted yet. Check the pinned message in your city group chat.')+r.notices.map(function(n){return '<br><em>'+n.text+'</em>'}).join('')};"
            "if(C[id])return show(C[id]);fetch(Pickups.csvUrl(id)).then(function(r){return r.text()}).then(function(t){C[id]=t;show(t)}).catch(function(){box.innerHTML='<strong>Pickup times</strong>Check the pinned message in your city group chat.'})}"
            "new MutationObserver(fill).observe(document.getElementById('m'),{childList:true,subtree:true});addEventListener('hashchange',fill);fill()})();</script>")
    html = html.replace('</body>', hook + '</body>')
    if os.path.exists(SITE): shutil.rmtree(SITE)
    os.makedirs(SITE)
    open(os.path.join(SITE, 'index.html'), 'w', encoding='utf-8').write(html)
    shutil.copytree(PUB, os.path.join(SITE, 'published'))
    shutil.copytree(os.path.join(ROOT, 'admin'), os.path.join(SITE, 'admin'))
    media = os.path.join(ROOT, 'content', 'media')
    if os.path.exists(media): shutil.copytree(media, os.path.join(SITE, 'media'))
    print(f'{len(rows)} answer rows across {len(places)} pages -> {SITE}')

if __name__ == '__main__':
    main()
