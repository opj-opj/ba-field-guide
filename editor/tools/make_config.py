"""Write the editor's settings (editor/admin/config.yml) from the content, so the forms always match it.
Run after adding an amount name, a topic, a block or a theme:   python3 editor/tools/make_config.py"""
import json, os
import yaml

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
C = os.path.join(ROOT, 'content')
def load(*p): return json.load(open(os.path.join(C, *p), encoding='utf-8'))

site, amounts = load('site.json'), load('amounts.json')['amounts']
blocks, themes = load('blocks.json')['blocks'], load('themes.json')['themes']
TOPICS = [{'label': t['name'], 'value': t['link']} for t in site['topics']]
STATUS = {'label': 'Status', 'name': 'status', 'widget': 'select', 'options': ['approved', 'draft'], 'default': 'draft',
          'hint': 'Drafts are kept but never shown to BAs or the agent.'}
OWNER = {'label': 'Owner', 'name': 'owner', 'widget': 'string', 'required': False, 'hint': 'Who keeps this answer right'}
CHECKED = {'label': 'Last checked', 'name': 'last_checked', 'widget': 'datetime', 'required': False, 'format': 'YYYY-MM-DD',
           'date_format': 'D MMMM YYYY', 'time_format': False, 'hint': 'The report lists answers not checked for 90 days.'}
STEPS = {'label': 'Steps', 'name': 'steps', 'widget': 'list', 'required': False, 'field': {'label': 'Step', 'name': 'step', 'widget': 'string'}}
PIC = [{'label': 'Picture', 'name': 'picture', 'widget': 'image', 'required': False, 'hint': 'A screenshot or drawing. Crop it to the part that matters.'},
       {'label': 'Picture caption', 'name': 'caption', 'widget': 'string', 'required': False},
       {'label': 'Video', 'name': 'video', 'widget': 'file', 'required': False, 'hint': 'Short, under 5 MB'}]
def rel(label, name, coll, search, value, display, **kw):
    return dict({'label': label, 'name': name, 'widget': 'relation', 'collection': coll, 'search_fields': search,
                 'value_field': value, 'display_fields': display}, **kw)
ANSWER = rel('Which answer', 'answer', 'shared', ['question', 'id', 'no'], 'id', ['{{no}} {{question}}'])
COUNTRY = rel('Country', 'country', 'countries', ['name', 'code'], 'code', ['name'])
def folder(name, label, single, path, fields, slug, summary, **kw):
    return dict({'name': name, 'label': label, 'label_singular': single, 'folder': f'editor/content/{path}', 'extension': 'json',
                 'format': 'json', 'create': True, 'slug': slug, 'summary': summary, 'fields': fields}, **kw)

collections = [
  folder('shared', '1. Shared wording (every country)', 'answer', 'shared', [
      {'label': 'Number', 'name': 'no', 'widget': 'string', 'hint': 'Q1, Q2... Never reuse a number.'},
      {'label': 'Link name', 'name': 'id', 'widget': 'string', 'pattern': ['^[a-z0-9]+(-[a-z0-9]+)*$', 'small letters, numbers and dashes'],
       'hint': 'Part of the web link. Never change it once published; add a redirect instead.'},
      {'label': 'Topic', 'name': 'topic', 'widget': 'select', 'options': TOPICS},
      {'label': 'Question (how a BA would ask it)', 'name': 'question', 'widget': 'string'},
      {'label': 'Every country needs this', 'name': 'needed_everywhere', 'widget': 'boolean', 'default': True},
      {'label': 'Short answer (first line, one sentence)', 'name': 'short', 'widget': 'text', 'required': False},
      STEPS, {'label': 'Good to know', 'name': 'note', 'widget': 'text', 'required': False}, *PIC,
      {'label': "Show under 'On a mission now'", 'name': 'urgent', 'widget': 'boolean', 'default': False},
      {'label': 'Other words BAs use', 'name': 'search_words', 'widget': 'string', 'required': False, 'hint': 'Helps search and the agent find this answer'},
      dict(STATUS, default='approved'), OWNER, CHECKED,
      {'label': 'Kind', 'name': 'type', 'widget': 'hidden', 'required': False}],
      '{{id}}', '{{no}} · {{question}} ({{status}})', identifier_field='id', delete=False,
      description='The answer every country starts from. Use {curly} names where a country\'s own amount goes. Only the global owner approves changes here.',
      sortable_fields=['no', 'question', 'topic'],
      view_groups=[{'label': 'Topic', 'field': 'topic'}, {'label': 'Status', 'field': 'status'}]),
  folder('country-answers', '2. Country versions', 'country version', 'country-answers', [
      COUNTRY, ANSWER, {'label': 'Short answer', 'name': 'short', 'widget': 'text', 'required': False}, STEPS,
      {'label': 'Good to know', 'name': 'note', 'widget': 'text', 'required': False}, *PIC,
      {'label': 'Only adds the picture or video (text stays shared)', 'name': 'adds_only_media', 'widget': 'boolean', 'default': False},
      STATUS, OWNER, CHECKED],
      '{{country}}-{{answer}}', '{{country}} · {{answer}} ({{status}})', identifier_field='answer',
      description='Only where a country is genuinely different, or writes in its own language.', view_groups=[{'label': 'Country', 'field': 'country'}]),
  folder('city-changes', '3. City changes', 'city change', 'city-changes', [
      rel('City', 'city', 'cities', ['name', 'code'], 'code', ['name']), ANSWER,
      {'label': 'Short answer', 'name': 'short', 'widget': 'text'}, STEPS, {'label': 'Good to know', 'name': 'note', 'widget': 'text', 'required': False},
      *PIC, STATUS, OWNER, CHECKED], '{{city}}-{{answer}}', '{{city}} · {{answer}}', identifier_field='answer',
      description='Only for something different in one city, such as a pickup place.'),
  folder('messages', '4. Ready-to-send messages', 'message', 'messages', [
      COUNTRY, {'label': 'Short key', 'name': 'key', 'widget': 'string', 'hint': 'For example cantmake. Never change once published.'},
      {'label': 'Order', 'name': 'order', 'widget': 'number', 'value_type': 'int', 'required': False},
      {'label': 'When a BA would send it', 'name': 'title', 'widget': 'string'},
      {'label': 'Who to send it to', 'name': 'who', 'widget': 'string'}, {'label': 'When', 'name': 'when', 'widget': 'string', 'required': False},
      {'label': 'The message (brackets for what the BA fills in)', 'name': 'text', 'widget': 'text'},
      {'label': 'Shown on these answers', 'name': 'answers', 'widget': 'relation', 'collection': 'shared', 'search_fields': ['question', 'id'],
       'value_field': 'id', 'display_fields': ['{{no}} {{question}}'], 'multiple': True, 'required': False},
      {'label': 'Open point', 'name': 'note', 'widget': 'string', 'required': False}, dict(STATUS, default='approved')],
      '{{country}}-{{key}}', '{{country}} · {{title}}', identifier_field='key', view_groups=[{'label': 'Country', 'field': 'country'}]),
  folder('notices', '5. Notices', 'notice', 'notices', [
      COUNTRY, rel('City (empty = whole country)', 'city', 'cities', ['name'], 'code', ['name'], required=False),
      {'label': 'Notice', 'name': 'text', 'widget': 'text'},
      {'label': 'Show from', 'name': 'from', 'widget': 'datetime', 'format': 'YYYY-MM-DD', 'time_format': False, 'required': False},
      {'label': 'Show until (it disappears after)', 'name': 'until', 'widget': 'datetime', 'format': 'YYYY-MM-DD', 'time_format': False},
      dict(STATUS, default='approved')], '{{country}}-{{year}}{{month}}{{day}}-{{slug}}', '{{country}} · {{until}} · {{text}}',
      identifier_field='text', description='Short-lived messages, such as holiday pickups. They disappear on their end date.'),
  folder('campaigns', '6. Campaigns', 'campaign', 'campaigns', [
      {'label': 'Code', 'name': 'code', 'widget': 'string', 'hint': 'For example dk-uber-eats'}, {'label': 'Name', 'name': 'name', 'widget': 'string'},
      {'label': 'Client', 'name': 'client', 'widget': 'string'}, COUNTRY,
      {'label': 'Cities', 'name': 'cities', 'widget': 'relation', 'collection': 'cities', 'search_fields': ['name'], 'value_field': 'code',
       'display_fields': ['name'], 'multiple': True},
      {'label': 'Starts', 'name': 'start', 'widget': 'datetime', 'format': 'YYYY-MM-DD', 'time_format': False, 'required': False},
      {'label': 'Ends', 'name': 'end', 'widget': 'datetime', 'format': 'YYYY-MM-DD', 'time_format': False, 'required': False},
      {'label': "Amounts for this campaign (empty = the country's)", 'name': 'amounts', 'widget': 'object', 'collapsed': True,
       'fields': [{'label': f'{a["label"]} (for example: {a["example"]})', 'name': a['name'], 'widget': 'string', 'required': False} for a in amounts]},
      dict(STATUS, default='approved'), {'label': 'Note', 'name': 'note', 'widget': 'text', 'required': False}],
      '{{code}}', '{{name}}', identifier_field='name', description="The offer, bonus and code wording can differ by campaign. A campaign's amounts win over the country's."),
  folder('countries', '7. Countries and their amounts', 'country', 'countries', [
      {'label': 'Country code (two letters)', 'name': 'code', 'widget': 'string', 'pattern': ['^[a-z]{2}$', 'two small letters, for example dk']},
      {'label': 'Name', 'name': 'name', 'widget': 'string'}, {'label': 'Owner', 'name': 'owner', 'widget': 'string'},
      {'label': 'Backup', 'name': 'backup', 'widget': 'string'}, {'label': 'Language', 'name': 'language', 'widget': 'string', 'default': 'English'},
      {'label': 'Time zone', 'name': 'time_zone', 'widget': 'string', 'hint': 'For example Europe/Copenhagen'},
      {'label': 'Clock', 'name': 'clock', 'widget': 'select', 'options': ['12-hour', '24-hour'], 'default': '12-hour'},
      {'label': 'Theme', 'name': 'theme', 'widget': 'select', 'options': [{'label': t['name'], 'value': t['id']} for t in themes], 'default': 'oppizi'},
      {'label': 'Blocks, in order', 'name': 'blocks', 'widget': 'list', 'hint': 'Urgent help, who to message and the answers are always shown.',
       'field': {'label': 'Block', 'name': 'block', 'widget': 'select', 'options': [{'label': b['name'], 'value': b['id']} for b in blocks]}},
      {'label': 'Campaign', 'name': 'campaign', 'widget': 'string', 'required': False},
      {'label': 'Amounts and names', 'name': 'amounts', 'widget': 'object', 'collapsed': False,
       'fields': [{'label': f'{a["label"]} (for example: {a["example"]})', 'name': a['name'], 'widget': 'string', 'required': False} for a in amounts]},
      {'label': 'App chat hours (for check-in help)', 'name': 'hours', 'widget': 'object', 'required': False, 'fields': [
          {'label': 'Days', 'name': 'days', 'widget': 'select', 'multiple': True, 'options': ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday']},
          {'label': 'From (12-hour)', 'name': 'start', 'widget': 'string'}, {'label': 'To (12-hour)', 'name': 'end', 'widget': 'string'},
          {'label': 'What these are', 'name': 'what', 'widget': 'string', 'default': 'Oppizi app chat hours'}]},
      {'label': 'Pay rule (for the pay-day calculator)', 'name': 'pay', 'widget': 'object', 'required': False, 'fields': [
          {'label': 'Mission week', 'name': 'week', 'widget': 'string', 'default': 'Monday to Sunday'},
          {'label': 'Pay day', 'name': 'pay_day', 'widget': 'select', 'options': ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday']},
          {'label': 'Paid on the Nth pay day after the week', 'name': 'paid_after_weeks', 'widget': 'number', 'value_type': 'int'},
          {'label': 'Invoice day (before the pay day)', 'name': 'invoice_day', 'widget': 'string', 'required': False},
          {'label': 'How to say it', 'name': 'how_to_say', 'widget': 'text'}]},
      {'label': 'Channels', 'name': 'channels', 'widget': 'object', 'required': False, 'fields': [
          {'label': 'g', 'name': 'g', 'widget': 'string', 'default': 'city group chat'}, {'label': 'tl', 'name': 'tl', 'widget': 'string', 'default': 'team leader'},
          {'label': 'app', 'name': 'app', 'widget': 'string', 'default': 'Oppizi app chat'}]},
      {'label': 'Who to message', 'name': 'contacts', 'widget': 'list', 'required': False, 'summary': '{{fields.group}}: {{fields.label}}', 'fields': [
          {'label': 'Group', 'name': 'group', 'widget': 'string'}, {'label': 'Situation', 'name': 'label', 'widget': 'string'},
          {'label': 'Key', 'name': 'key', 'widget': 'string'},
          {'label': 'First', 'name': 'first', 'widget': 'select', 'multiple': True, 'options': ['g', 'tl', 'app']},
          {'label': 'Also', 'name': 'also', 'widget': 'select', 'multiple': True, 'options': ['g', 'tl', 'app'], 'required': False},
          {'label': 'Open point', 'name': 'note', 'widget': 'string', 'required': False}]}],
      '{{code}}', '{{name}}', identifier_field='name', delete=False),
  folder('cities', '8. Cities and pickups', 'city', 'cities', [
      COUNTRY, {'label': 'City link name', 'name': 'code', 'widget': 'string', 'pattern': ['^[a-z0-9]+(-[a-z0-9]+)*$', 'small letters and dashes']},
      {'label': 'Name', 'name': 'name', 'widget': 'string'},
      {'label': 'Other names (for the agent and search)', 'name': 'aliases', 'widget': 'list', 'required': False},
      {'label': 'Owner', 'name': 'owner', 'widget': 'string', 'required': False}, {'label': 'Backup', 'name': 'backup', 'widget': 'string', 'required': False},
      rel('Campaign', 'campaign', 'campaigns', ['name'], 'code', ['name'], required=False),
      {'label': 'How pickups work', 'name': 'pickup_method', 'widget': 'select', 'options': [
          {'label': 'Team leaders post times in their sheet', 'value': 'team-leader'}, {'label': 'Fixed weekly times (below)', 'value': 'fixed'},
          {'label': 'To confirm', 'value': 'to-confirm'}]},
      {'label': 'Team leader pickup sheet (link)', 'name': 'pickup_sheet', 'widget': 'string', 'required': False,
       'hint': "The guide reads it on the server; the link isn't shown to BAs. The sheet must be viewable by anyone with the link."},
      {'label': 'Fixed pickup times', 'name': 'pickups', 'widget': 'list', 'required': False, 'summary': '{{fields.day}}, {{fields.time}}', 'fields': [
          {'label': 'Day', 'name': 'day', 'widget': 'select', 'options': ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday']},
          {'label': 'Time (12-hour, for example 3:00 to 4:00 PM)', 'name': 'time', 'widget': 'string'},
          {'label': 'Place', 'name': 'address', 'widget': 'string', 'required': False}, {'label': 'Note', 'name': 'note', 'widget': 'string', 'required': False}]}],
      '{{country}}-{{code}}', '{{name}}', identifier_field='name', view_groups=[{'label': 'Country', 'field': 'country'}]),
  folder('outgoing', '9. Outgoing messages (Notify)', 'outgoing message', 'outgoing', [
      COUNTRY, {'label': 'Type', 'name': 'type', 'widget': 'string', 'hint': 'O1 to O14, doc 09'},
      {'label': 'Alert', 'name': 'alert', 'widget': 'string'}, {'label': 'Message', 'name': 'text', 'widget': 'text'},
      {'label': 'Opens in the guide', 'name': 'opens', 'widget': 'string', 'required': False},
      {'label': 'Who sends it', 'name': 'sent_by', 'widget': 'select', 'options': [{'label': 'The agent', 'value': 'agent'}, {'label': 'A person', 'value': 'person'}]},
      STATUS, {'label': 'Open point', 'name': 'note', 'widget': 'string', 'required': False}],
      '{{country}}-{{type}}', '{{country}} {{type}} · {{alert}} ({{status}})', identifier_field='type',
      description='Never shown on the website. The agent only sends approved messages marked "the agent".'),
  folder('questions', '10. Questions to answer', 'question', 'questions', [
      COUNTRY, {'label': 'What BAs asked (cleaned of names and numbers)', 'name': 'examples', 'widget': 'list'},
      {'label': 'Times asked', 'name': 'count', 'widget': 'number', 'value_type': 'int'},
      {'label': 'Nearest answer', 'name': 'nearest', 'widget': 'string', 'required': False},
      {'label': 'What to do', 'name': 'action', 'widget': 'select', 'options': ['new answer', 'add words to an answer', 'improve an answer', 'not for the guide'], 'required': False},
      {'label': 'Done', 'name': 'done', 'widget': 'boolean', 'default': False}],
      '{{country}}-{{slug}}', '{{country}} · {{count}} · {{nearest}}', identifier_field='nearest', create=False,
      description="From the agent's hand-offs and searches with no answer, grouped weekly."),
  {'name': 'settings', 'label': '11. Settings', 'files': [
      {'name': 'site', 'label': 'Website text and topics', 'file': 'editor/content/site.json', 'format': 'json', 'fields': [
          {'label': 'Website text', 'name': 'text', 'widget': 'object', 'fields': [
              {'label': k.replace('_', ' ').capitalize(), 'name': k, 'widget': 'string'} for k in site['text']]},
          {'label': 'Topics', 'name': 'topics', 'widget': 'list', 'summary': '{{fields.no}} {{fields.name}}', 'fields': [
              {'label': 'Number', 'name': 'no', 'widget': 'string'}, {'label': 'Name', 'name': 'name', 'widget': 'string'},
              {'label': 'Under the name', 'name': 'sub', 'widget': 'string'}, {'label': 'Link name', 'name': 'link', 'widget': 'string'}]}]},
      {'name': 'amounts', 'label': 'Amount names (the {curly} names)', 'file': 'editor/content/amounts.json', 'format': 'json', 'fields': [
          {'label': 'Amounts', 'name': 'amounts', 'widget': 'list', 'summary': '{{fields.no}} {{fields.name}}', 'fields': [
              {'label': 'Number', 'name': 'no', 'widget': 'string'}, {'label': 'What it is', 'name': 'label', 'widget': 'string'},
              {'label': 'Name in curly brackets', 'name': 'name', 'widget': 'string', 'pattern': ['^[a-z_0-9]+$', 'small letters and underscores']},
              {'label': 'Example', 'name': 'example', 'widget': 'string'}]}]},
      {'name': 'wording', 'label': 'Wording rules', 'file': 'editor/content/wording-rules.json', 'format': 'json', 'fields': [
          {'label': 'Note', 'name': 'note', 'widget': 'text'},
          {'label': 'Rules', 'name': 'rules', 'widget': 'list', 'summary': '{{fields.find}} ({{fields.level}})', 'fields': [
              {'label': 'Words to catch (separate with |)', 'name': 'find', 'widget': 'string'},
              {'label': 'Level', 'name': 'level', 'widget': 'select', 'options': ['error', 'warning']},
              {'label': 'Why', 'name': 'why', 'widget': 'string'}]}]}]}]

cfg = {'backend': {'name': 'github', 'repo': 'opj-opj/ba-field-guide', 'branch': 'main'},
       'local_backend': True, 'publish_mode': 'editorial_workflow',
       'media_folder': 'editor/content/media', 'public_folder': '/media',
       'slug': {'encoding': 'ascii', 'clean_accents': True, 'sanitize_replacement': '-'}, 'collections': collections}
head = ('# The BA Field Guide editor (Decap CMS). Written by editor/tools/make_config.py: change that, not this file.\n'
        '# Every save is a proposed change (a pull request): Draft > In review > Ready. Publishing a Ready change runs the checks.\n'
        '# Sign-in: for GitHub sign-in through Cloudflare, add base_url under backend (docs/15). For Decap Turbo, use name: turbo-github.\n')
open(os.path.join(ROOT, 'admin', 'config.yml'), 'w').write(head + yaml.safe_dump(cfg, sort_keys=False, allow_unicode=True, width=200))
print(f'{len(collections)} sections written to editor/admin/config.yml')
