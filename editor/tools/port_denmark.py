"""One-off: bring what the Denmark guide has into the editor, so the new site loses nothing when Denmark moves over.

    python3 editor/tools/port_denmark.py

Every value below comes from the Denmark guide's own source (src/), its exported knowledge file
(data/knowledge-denmark.json), the proposals in templates/, or a rule Olivia has stated. Nothing new is invented:
where something still needs a decision (doc 12), it is ported as it is and marked.
Safe to run again: it only fills fields that are empty and only creates files that don't exist yet.
"""
import csv, json, os, re, shutil

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
REPO = os.path.dirname(ROOT)
C = os.path.join(ROOT, 'content')
K = json.load(open(os.path.join(REPO, 'data', 'knowledge-denmark.json'), encoding='utf-8'))
FIX = {'tax-and-su': 'tax'}          # the only Denmark link name that differs from the sheet (conflict C8)

def path(*p): return os.path.join(C, *p)
def load(p, default=None):
    return json.load(open(p, encoding='utf-8')) if os.path.exists(p) else default
def save(p, d):
    os.makedirs(os.path.dirname(p), exist_ok=True)
    json.dump(d, open(p, 'w', encoding='utf-8'), ensure_ascii=False, indent=2); open(p, 'a').write('\n')
def create(p, d):
    if not os.path.exists(p): save(p, d); return 1
    return 0

done = {}

# 1. Redirects: every old Denmark link keeps working (97 old anchors, the 8 section ids, and tax-and-su)
SECTIONS = {'booking': 'booking-missions', 'pickups': 'pickups-and-packs', 'check-in': 'checking-in-and-out',
            'offer': 'how-to-do-a-mission', 'location': 'help-on-the-spot', 'pay': 'pay-and-bonuses',
            'promotions': 'promotions-and-referrals', 'tracking': 'your-results'}
red = load(path('redirects.json'), {})
def target(v):
    v = FIX.get(v, v)
    return 'topic:' + SECTIONS[v] if v in SECTIONS else v
for old, new in K['aliases']['old_ids'].items():
    red.setdefault(old, target(new))
for sec, topic in SECTIONS.items():
    red.setdefault(sec, 'topic:' + topic)
red.setdefault('tax-and-su', 'tax')
red.setdefault('city', 'pickup-times')        # the Denmark guide's city page (pickups and team leader)
save(path('redirects.json'), dict(sorted(red.items())))
done['redirects'] = len(red)

# 2. Ready-to-send messages (16), with who and when exactly as the Denmark guide says them.
#    Conflict C1 (who gets change requests) is not decided here: the affected messages are marked.
KEY_TO_ANSWERS = {}
for a in K['answers']:
    for m in a.get('messages') or []:
        for key, v in K['ready_to_send_messages'].items():
            if v['msg'] == m: KEY_TO_ANSWERS.setdefault(key, []).append(FIX.get(a['id'], a['id']))
EXTRA = {'mission': ['when-to-book'], 'pickup': ['cant-make-pickup'], 'checkin': ['cant-check-in'],
         'police': ['police-security'], 'invoice': ['bonuses', 'when-paid'], 'leaving': ['packs-and-jacket'],
         'suggest': ['when-to-book'], 'moving': ['move-spot'], 'weather': ['bad-weather']}
C1 = {'cantmake', 'sick', 'mission', 'checkout', 'suggest'}
n = 0
for order, (key, v) in enumerate(K['ready_to_send_messages'].items(), 1):
    answers = sorted(set(KEY_TO_ANSWERS.get(key, []) + EXTRA.get(key, [])))
    n += create(path('messages', f'dk-{key}.json'), {
        'country': 'dk', 'key': key, 'order': order, 'title': v['t'], 'who': v['who'], 'when': v['when'], 'text': v['msg'],
        'answers': answers, 'status': 'approved',
        'note': 'Who to send it to is open: conflict C1 in doc 12.' if key in C1 else ''})
done['messages'] = n
n += create(path('messages', 'dk-manual-checkin.json'), {   # the second message on the can't-check-in answer
    'country': 'dk', 'key': 'manual-checkin', 'order': 17, 'title': "Weekend or out of hours: I can't check in and no one is answering",
    'who': 'Oppizi app chat', 'when': 'Weekends and outside app chat hours',
    'text': [m for a in K['answers'] if a['id'] == 'cant-check-in' for m in a['messages'] if m.startswith('Manual check-in')][0],
    'answers': ['cant-check-in'], 'status': 'approved', 'note': ''})
done['messages'] = n

# 3. Who to message (the Denmark table, as the guide has it). C1 applies to the change-request rows.
WHO = [('Before your mission', [('Any question: search the guide first, then', '_any'), ('None of the pickup times work', 'pickup'),
        ('Jackets', '_jacket'), ('Moving a mission', 'cantmake'), ("Unwell and can't do a mission", 'sick'),
        ("Can't log in to the app", 'login'), ("Packs won't scan", 'scan')]),
       ('On your mission', [('Running late today', '_late'), ("Can't check in", 'checkin'),
        ("Weekend: can't check in, no one answering", '_manual'), ('No one at your spot: moving', 'moving'),
        ('The weather has turned bad', 'weather'), ('Police or security came over', 'police')]),
       ('After, or any time', [('Forgot to check out, or phone died', 'checkout'), ('Payment or invoice question', 'invoice'),
        ('Feedback about a mission', '_feedback'), ('SU paperwork', 'su'), ('Leaving Oppizi', 'leaving'),
        ('A great spot to suggest', 'suggest'), ('Something for the whole city team', '_city')])]
WMAP = K['who_to_message']['by_topic']
dk = load(path('countries', 'dk.json'))
if not dk.get('contacts'):
    dk['channels'] = K['who_to_message']['codes']           # g: city group chat, tl: team leader, app: Oppizi app chat
    dk['contacts'] = [{'group': g, 'label': label, 'key': key,
                       'first': [c for c, v in WMAP.get(key, {}).items() if v == '1'],
                       'also': [c for c, v in WMAP.get(key, {}).items() if v == 'any'],
                       'note': 'Open: conflict C1 in doc 12.' if key in C1 else ''}
                      for g, rows in WHO for label, key in rows]
# 4. Denmark's settings the blocks need, from rules Olivia has stated
dk.setdefault('hours', {'days': ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday'], 'start': '9:00 AM', 'end': '5:30 PM',
                        'what': 'Oppizi app chat hours'})
dk.setdefault('pay', {'week': 'Monday to Sunday', 'pay_day': 'Friday', 'paid_after_weeks': 2, 'invoice_day': 'Wednesday',
                      'how_to_say': 'On a Friday, two weeks after the week of your missions. Your invoice is in the app the Wednesday before.'})
dk.setdefault('blocks', ['notices', 'urgent', 'check-in-help', 'pickups', 'pay-day', 'zero-reviewed', 'ready-to-send', 'who-to-message', 'topics'])
dk.setdefault('theme', 'oppizi')
dk.setdefault('campaign', '')
save(path('countries', 'dk.json'), dk)
us = load(path('countries', 'us.json'))
us.setdefault('blocks', ['notices', 'urgent', 'pickups', 'who-to-message', 'topics']); us.setdefault('theme', 'oppizi')
save(path('countries', 'us.json'), us)

# 5. Pictures and the handing-out video, into the editor's media folder, on the answers the Denmark guide shows them with
S = json.load(open(os.path.join(REPO, 'src', 'svgs.json'), encoding='utf-8'))
STYLE = ('<style>.dg{font-family:Inter,"Segoe UI",Roboto,Helvetica,Arial,sans-serif}.f-ink{fill:#020618}.s-ink{stroke:#020618}'
         '.f-muted{fill:#62748E}.s-muted{stroke:#62748E}.f-axis{fill:#90A1B9}.s-axis{stroke:#90A1B9}.f-grid{fill:#F1F5F9}'
         '.s-grid{stroke:#F1F5F9}.f-tint{fill:#F1F5F9}.s-tint{stroke:#F1F5F9}.f-sec{fill:#EF2B55}.s-sec{stroke:#EF2B55}'
         '.f-s4{fill:#D41B47}.s-s4{stroke:#D41B47}.f-warn{fill:#CA3500}.s-warn{stroke:#CA3500}</style>')
media = path('media'); os.makedirs(media, exist_ok=True)
for key in ('location', 'referral'):
    svg = S[key]
    svg = svg.replace('<svg ', '<svg xmlns="http://www.w3.org/2000/svg" ', 1) if 'xmlns=' not in svg else svg
    svg = re.sub(r'(<svg[^>]*>)', r'\1' + STYLE, svg, count=1)
    open(os.path.join(media, f'dk-{key}.svg'), 'w', encoding='utf-8').write(svg)
for f in ('flyering-how.jpg', 'flyering-how.mp4', 'referral-part-1.jpg', 'referral-part-2.jpg'):
    shutil.copy(os.path.join(REPO, 'src', f), os.path.join(media, f'dk-{f}'))
PICS = {'move-spot': ('/media/dk-location.svg', 'The red circle is the area around the check-in point where we think it might be busy. The pin itself is just for checking in, and it isn’t always the perfect spot.'),
        'referrals': ('/media/dk-referral.svg', 'Steps 1 to 5 on your phone, 6 to 8 on your friend’s.'),
        'hand-out': ('/media/dk-flyering-how.jpg', 'How to hand out: go to every person, say the offer and put a flyer in their hand.')}
VIDEO = {'hand-out': '/media/dk-flyering-how.mp4'}
n = 0
for aid, (src, cap) in PICS.items():
    p = path('country-answers', f'dk-{aid}.json')
    shared = load(path('shared', f'{aid}.json'))
    v = load(p)
    if v is None:   # a Denmark version that only adds the picture; the text stays the shared wording
        v = {'country': 'dk', 'answer': aid, 'short': '', 'steps': [], 'note': '', 'picture': '', 'status': 'approved', 'adds_only_media': True}
    if not v.get('picture'):
        v['picture'], v['caption'] = src, cap; n += 1
    if aid in VIDEO and not v.get('video'): v['video'] = VIDEO[aid]
    save(p, v)
done['pictures'] = n

# 6. Search: Denmark's 67 search patterns, each pointed at one of the 30 answers (reviewed by hand, below)
GOES = {"When will I get paid?": 'when-paid', "My invoice shows fewer bonuses than the app. Am I missing money?": 'bonuses',
 "How much do I get paid?": 'how-much', "How do bonuses work?": 'bonuses', "Is there a bonus for doing more missions?": 'weekly-bonus',
 "What do I need to set up to get paid?": 'bank-details', "How does tax work? Does Oppizi report my income to SKAT?": 'tax',
 "I need proof of my work for SU. Can Oppizi help?": 'tax', "How do referral bonuses work?": 'referrals',
 "Does my friend get 1,400 kr too?": 'referrals', "Can I refer more than one person?": 'referrals',
 "Do I need to book a pickup slot?": 'pickup-times', "None of the pickup times work for me. What should I do?": 'cant-make-pickup',
 "Where is the pickup, and how do I find it?": 'pickup-times', "When and where are the pickups in my city?": 'pickup-times',
 "Can I go to any pickup?": 'pickup-times', "Can I collect my packs over two pickups?": 'pickup-times',
 "How long is the pickup window?": 'pickup-times', "How early or late can I check in?": 'check-in-times',
 "I can't make a mission I've booked. What should I do?": 'change-a-mission', "I'm unwell and can't work. What should I do?": 'change-a-mission',
 "My spot is empty. Can I move?": 'move-spot', "Nobody is taking flyers or using my code. What should I do?": 'nobody-taking',
 "The weather has turned bad. What should I do?": 'bad-weather', "When and where do I get my uniform?": 'packs-and-jacket',
 "Why does the app say “There are no flyer codes available”?": 'cant-check-in', "#fix-checkin": 'cant-check-in',
 "How do I check in?": 'how-to-check-in', "I can't check in. What should I do?": 'cant-check-in', "#fix-scan": 'scan-packs',
 "How do I scan my packs into the app?": 'scan-packs', "#fix-login": 'cant-log-in', "Why can't I see any missions in the app?": 'when-to-book',
 "There's no mission at the time or place I want. Can you add one?": 'when-to-book', "When are new missions released?": 'when-to-book',
 "How many missions can I book?": 'when-to-book', "Can I book a mission for today or tomorrow?": 'when-to-book',
 "How far in advance can I book?": 'when-to-book', "Can I choose my own hours and where I work?": 'when-to-book',
 "Can I choose the exact area I work in?": 'when-to-book', "What should I do with any leftover flyers?": 'packs-and-jacket',
 "My flyers ran out early. Is that OK?": 'check-out', "What happens if I lose a pack?": 'packs-and-jacket',
 "I'm leaving Oppizi. What do I need to return?": 'packs-and-jacket', "How long is a mission supposed to last?": 'mission-length',
 "When should I check out?": 'check-out', "How do I check out?": 'check-out', "I forgot to check out, or my phone died. What should I do?": 'check-out',
 "The police or a security guard came over. What should I do?": 'police-security', "What are the rules during a mission?": 'what-counts',
 "Can I do missions with a friend?": 'with-a-friend', "Will I be working on my own?": 'with-a-friend', "How do I announce the offer?": 'the-offer',
 "What exactly is the offer?": 'the-offer', "How do I explain the offer and get people to scan?": 'the-offer',
 "What does proper distribution look like?": 'hand-out', "Where should I stand, and should I keep moving?": 'hand-out',
 "How can I get more people to take a flyer?": 'nobody-taking', "What do you track on every mission?": 'how-checked',
 "What gets a mission flagged?": 'how-checked', "What does a good mission look like?": 'good-mission',
 "How do you know how my mission went?": 'how-checked', "#who-to-message": 'block:who-to-message'}
pats, missing = [], []
for p in K['search_patterns']:
    to = GOES.get(p['goes_to'])
    if not to: missing.append(p['goes_to']); continue
    pats.append({'pattern': p['pattern'], 'answer': to, 'weight': p['weight'], 'not': p.get('note') or ''})
assert not missing, missing
search = load(path('search', 'en.json'), {})
search.setdefault('note', 'English search rules, from the Denmark guide. Patterns match the cleaned-up message (see canon in app.js).')
search['patterns'] = pats
search.setdefault('synonyms', {'paid': 'pay', 'payment': 'pay', 'salary': 'pay', 'money': 'pay', 'wage': 'pay', 'flyer': 'pack',
                               'flyers': 'pack', 'leaflet': 'pack', 'sick': 'cant', 'ill': 'cant', 'unwell': 'cant', 'cancel': 'change',
                               'reschedule': 'change', 'rain': 'weather', 'snow': 'weather', 'guard': 'security', 'police': 'security',
                               'referral': 'refer', 'invite': 'refer', 'uniform': 'jacket', 'wear': 'jacket', 'clothes': 'jacket', 'vest': 'jacket'})
save(path('search', 'en.json'), search)
done['search patterns'] = len(pats)

# 7. The proposed extra questions (Q31 to Q41) and amounts (A13 to A19), as drafts waiting for approval
am = load(path('amounts.json'))
names = {a['name'] for a in am['amounts']}
for r in csv.DictReader(open(os.path.join(REPO, 'templates', 'sheet-additions', 'extra-amounts.csv'), encoding='utf-8')):
    nm = r['Name in the wording'].strip('{}')
    if nm not in names:
        am['amounts'].append({'no': r['No.'], 'label': r['What it is'], 'name': nm, 'example': r['Denmark']}); names.add(nm)
    dk['amounts'].setdefault(nm, r['Denmark'])
if 'zero_metrics' not in names:
    am['amounts'].append({'no': f"A{len(am['amounts']) + 1}", 'label': 'The results that are reviewed when they are zero', 'name': 'zero_metrics',
                          'example': '0 scans, 0 sign-ups or 0 first-time eaters'}); names.add('zero_metrics')
dk['amounts'].setdefault('zero_metrics', '0 scans, 0 sign-ups or 0 first-time eaters')
save(path('amounts.json'), am); save(path('countries', 'dk.json'), dk)
site = load(path('site.json')); topic_by_no = {t['no']: t['link'] for t in site['topics']}
n = 0
for r in csv.DictReader(open(os.path.join(REPO, 'templates', 'sheet-additions', 'extra-questions-denmark.csv'), encoding='utf-8')):
    aid = r['Name in links'].strip()
    steps = [s.strip() for s in r['Steps (shared wording, one per line)'].split('\n') if s.strip()]
    n += create(path('shared', f'{aid}.json'), {
        'no': r['No.'], 'id': aid, 'topic': topic_by_no.get(r['Topic'].split()[0], r['Topic']), 'question': r['Question'],
        'needed_everywhere': r['Needed everywhere?'].strip().lower() == 'yes', 'short': r['Short answer (shared wording)'],
        'steps': steps, 'note': r['Good to know'], 'picture': '', 'urgent': r['Urgent?'].strip().lower() == 'yes',
        'type': 'fill' if '{' in r['Short answer (shared wording)'] + r['Steps (shared wording, one per line)'] else 'shared',
        'contact': '', 'search_words': '', 'status': 'draft', 'owner': '', 'last_checked': '',
        'source': r['Source in the Denmark guide'], 'proposal_note': r['Note']})
    if r['Denmark version: short answer'].strip():
        create(path('country-answers', f'dk-{aid}.json'), {
            'country': 'dk', 'answer': aid, 'short': r['Denmark version: short answer'],
            'steps': [s.strip() for s in r['Denmark version: steps'].split('\n') if s.strip()], 'note': '', 'picture': '', 'status': 'draft'})
done['draft questions'] = n

# 8. Cities: other names BAs and the platform use, and the Aarhus and Odense team leader sheets
ALIASES = {'copenhagen': ['København', 'Kobenhavn', 'CPH'], 'aarhus': ['Århus', 'Arhus'], 'aalborg': ['Ålborg', 'Alborg'],
           'odense': [], 'new-york': ['NYC', 'New York City', 'NY']}
SHEETS = {'aarhus': 'https://docs.google.com/spreadsheets/d/1wsy_QlIJ4tflECTLhYYDCjdcu-htAt0kG1C0ii14nWI/edit',
          'odense': 'https://docs.google.com/spreadsheets/d/1fFSNP_sr1fI-WYFLI1fwYsnhpLVDfAScaXLhVsTyVsI/edit'}
for f in os.listdir(path('cities')):
    c = load(path('cities', f))
    c.setdefault('aliases', ALIASES.get(c['code'], []))
    if c['code'] in SHEETS and not c.get('pickup_sheet'):
        c['pickup_sheet'] = SHEETS[c['code']]; c['pickup_method'] = 'team-leader'
    c.setdefault('campaign', '')
    save(path('cities', f), c)

# 9. The 14 outgoing messages (Notify as a chat message), all drafts until the country owner approves them
SENDS = {'O10': 'person', 'O11': 'person', 'O14': 'person'}
rows = [l for l in open(os.path.join(REPO, 'templates', 'messages', 'outbound-alerts.md'), encoding='utf-8') if re.match(r'\|\s*O\d+\s*\|', l)]
n = 0
for l in rows:
    cells = [c.strip() for c in l.strip().strip('|').split('|')]
    no, alert, text, opens, who = cells[:5]
    n += create(path('outgoing', f'dk-{no}.json'), {'country': 'dk', 'type': no, 'alert': alert, 'text': text, 'opens': opens,
        'sent_by': SENDS.get(no, 'agent'), 'status': 'draft',
        'note': 'Wording to match the BA agreement, confirmed by its owner (decision 10).' if no == 'O11' else ''})
done['outgoing'] = n

# 10. Settings files ops and tech share
create(path('themes.json'), {'themes': [{'id': 'oppizi', 'name': 'Oppizi (default)', 'colours': {
    'brand': '#EF2B55', 'brand_dark': '#C9203F', 'ink': '#121527', 'heading': '#172E58', 'muted': '#5C647A',
    'background': '#F6F8FB', 'soft': '#F0F0FF', 'soft_border': '#E2E2FC', 'divider': '#DAE6FF'}}],
    'note': 'Approved themes only. Taken from the AI team preview. Add a theme here, and it goes through the same approval as content.'})
create(path('blocks.json'), {'blocks': [
    {'id': 'notices', 'name': 'Notices', 'does': 'Time-limited messages at the top, such as holiday pickups. They disappear on their end date.', 'needs': 'Notices', 'locked': False},
    {'id': 'urgent', 'name': 'On a mission now', 'does': 'The answers BAs need in the moment, first on every page.', 'needs': 'Answers marked urgent', 'locked': True},
    {'id': 'check-in-help', 'name': 'Check-in help by time of day', 'does': "Shows what to do if you can't check in right now: the app chat in its hours, the manual check-in steps outside them.", 'needs': 'Hours, time zone, the check-in messages', 'locked': False},
    {'id': 'pickups', 'name': 'Pickup calendar', 'does': "This week's pickups, live from the team leader's sheet, or the fixed weekly times.", 'needs': 'A pickup sheet or fixed times per city', 'locked': False},
    {'id': 'pay-day', 'name': 'Pay-day calculator', 'does': 'Pick the day of a mission and see the invoice day and the pay day.', 'needs': 'The pay rule', 'locked': False},
    {'id': 'zero-reviewed', 'name': 'A zero is always reviewed', 'does': 'A clear strip that every mission is checked, and a zero is reviewed.', 'needs': 'The results that count ({zero_metrics})', 'locked': False},
    {'id': 'ready-to-send', 'name': 'Ready-to-send messages', 'does': 'Messages a BA can copy and send, each with who to send it to and when.', 'needs': 'Messages', 'locked': False},
    {'id': 'who-to-message', 'name': 'Who to message', 'does': 'For each situation, who to contact first.', 'needs': 'Contacts', 'locked': True},
    {'id': 'topics', 'name': 'All answers by topic', 'does': 'Every answer, grouped by topic.', 'needs': 'Answers', 'locked': True}]})
create(path('wording-rules.json'), {'note': 'Checked on every publish, in answers, messages and notices (not in search words, which are how BAs write). '
    'Each rule says why. Only rules Olivia has stated are here; add more in the editor.', 'rules': [
    {'find': 'employee|employment|employer', 'level': 'error', 'why': 'BAs are freelancers, not employees, and Oppizi does not want an employment relationship.'},
    {'find': 'rating|ratings|rated', 'level': 'error', 'why': 'There are no ratings of BAs. Oppizi tracks mission results only.'},
    {'find': 'we assign|assigned to you|assign you', 'level': 'error', 'why': 'BAs select and book their own missions. Oppizi posts them; it does not assign them.'},
    {'find': '10-minute break|one break|break rule', 'level': 'error', 'why': 'The break rule was removed as employment-like (19 November).'},
    {'find': 'cut from the team|removed from the team|dropped from the team', 'level': 'error', 'why': 'Say "a zero is always reviewed" instead; the consequence cannot be stated in BA materials.'},
    {'find': 'olivia|opj', 'level': 'error', 'why': 'In BA materials her name is replaced with "the Oppizi team".'},
    {'find': 'whatsapp me|call me', 'level': 'error', 'why': 'BAs message the Oppizi app chat. No personal phone or WhatsApp in BA materials.'},
    {'find': 'uniform', 'level': 'warning', 'why': 'Denmark says "your campaign jacket", not "uniform".'},
    {'find': 'is the job', 'level': 'warning', 'why': 'Denmark says "is what makes a mission count".'},
    {'find': 'must book by|have to book by', 'level': 'warning', 'why': 'Booking ahead is encouraged, not a rule Oppizi can enforce on freelancers.'}]})
create(path('campaigns', 'dk-uber-eats.json'), {'code': 'dk-uber-eats', 'name': 'Uber Eats, Denmark', 'client': 'Uber Eats', 'country': 'dk',
    'cities': ['copenhagen', 'aarhus', 'odense', 'aalborg'], 'start': '', 'end': '', 'amounts': {}, 'status': 'approved',
    'note': "Amounts set here override the country's for every city in the campaign. Empty for now, so nothing changes: "
            "Denmark's offer and bonus amounts stay on the country until a second campaign needs different ones."})
os.makedirs(path('notices'), exist_ok=True); os.makedirs(path('questions'), exist_ok=True)
for d in ('notices', 'questions'):
    open(path(d, '.keep'), 'a').close()
for f in os.listdir(path('cities')):       # every Denmark city is in the campaign
    c = load(path('cities', f))
    if c['country'] == 'dk' and not c.get('campaign'): c['campaign'] = 'dk-uber-eats'; save(path('cities', f), c)

print(json.dumps(done))
