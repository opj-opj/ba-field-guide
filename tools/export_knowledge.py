"""Export the guide's content as one structured file, for the chat agent or for filling a sheet.

Run from the repo root:
    python3 tools/export_knowledge.py            # writes data/knowledge-denmark.json
It builds the site from src/ (the live version, PREVIEW=0) in a temporary folder, then reads:
  - every answer from the built page (id, number, topic, question, short answer, full text, search words, links)
  - the ready-to-send messages, who each one goes to, and the search patterns, from build.py itself
Nothing personal is exported: the repo's build.py holds placeholder contacts only.
"""
import json, os, re, runpy, shutil, sys, tempfile
from bs4 import BeautifulSoup

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(ROOT, 'src')
OUT = os.path.join(ROOT, 'data', 'knowledge-denmark.json')
LIVE = 'https://old-hall-2170.opjtrash.workers.dev/'

def text_of(el):
    for x in el.select('svg,script,style,button,.rel,.a-foot,.pk4,.pdia,.pnow,figure,.msg-f'):
        x.decompose()
    t = el.get_text(' ', strip=True)
    return re.sub(r'\s+', ' ', t)

def main():
    tmp = tempfile.mkdtemp()
    shutil.copytree(SRC, tmp, dirs_exist_ok=True)
    cwd = os.getcwd(); os.chdir(tmp)
    os.environ['PREVIEW'] = '0'; os.environ.pop('POC', None)
    sys.argv = ['build.py']; sys.path.insert(0, tmp)
    import io, contextlib
    with contextlib.redirect_stdout(io.StringIO()):
        g = runpy.run_path('build.py')
    html = open(os.path.join(tmp, 'site', 'index.html'), encoding='utf-8').read()
    os.chdir(cwd)
    soup = BeautifulSoup(html, 'html.parser')

    topics = []
    for s in g['SECTIONS']:
        topics.append({'id': s['id'], 'title': s.get('title'), 'key': s.get('key'), 'sub': s.get('sub'),
                       'questions': [g['NEWID'].get(q[0], '') for q in s['qs']]})
    tmap = {q: t['id'] for t in topics for q in t['questions']}

    answers = []
    for d in soup.select('details.q'):
        aid = d.get('id')
        if not aid or aid not in tmap:
            continue
        num = d.select_one('.qn'); title = d.select_one('.qt'); body = d.select_one('.a')
        lead = body.select_one('.lead') if body else None
        links = sorted({a['href'][1:] for a in (body.select('a[href^="#"]') if body else []) if len(a['href']) > 1})
        msgs = [b.get('data-msg') for b in (body.select('[data-msg]') if body else []) if b.get('data-msg')]
        answers.append({
            'id': aid, 'number': num.get_text(strip=True) if num else '', 'topic': tmap[aid],
            'question': title.get_text(' ', strip=True) if title else '',
            'short_answer': lead.get_text(' ', strip=True) if lead else '',
            'full_text': text_of(body) if body else '',
            'search_words': d.get('data-kw', ''),
            'links_to': links, 'messages': msgs,
            'url': LIVE + '#' + aid,
        })

    messages = {k: {kk: v for kk, v in m.items()} for k, m in g['MSGS'].items()}
    routing = g.get('WHO_MAP', {})
    intents = [{'pattern': p, 'goes_to': t, 'weight': w, 'note': n or ''} for p, t, w, n in g['INTENTS']]
    out = {
        'country': 'Denmark', 'source': 'src/build.py and src/v89_content.py', 'live_site': LIVE,
        'note': 'Answers are Denmark content. Each id is stable and never changes; old ids redirect (see aliases).',
        'topics': topics, 'answers': answers, 'ready_to_send_messages': messages,
        'who_to_message': {'codes': {'g': 'city group chat', 'tl': 'team leader', 'app': 'Oppizi app chat'},
                           'by_topic': routing},
        'search_patterns': intents,
        'aliases': {'old_ids': g.get('ALIAS', {}), 'old_titles': g.get('TITLE_ALIAS', {})},
    }
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    json.dump(out, open(OUT, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print(f'{len(answers)} answers, {len(messages)} messages, {len(intents)} search patterns -> {OUT}')
    shutil.rmtree(tmp, ignore_errors=True)

if __name__ == '__main__':
    main()
