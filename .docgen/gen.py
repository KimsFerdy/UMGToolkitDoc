import json, os, re, sys, importlib.util

HERE = os.path.dirname(os.path.abspath(__file__))
API = json.load(open(os.path.join(HERE, 'api.json'), encoding='utf-8'))
T = API['types']
OUT = sys.argv[1]
GIF_OUT = sys.argv[2]


def load(name):
    spec = importlib.util.spec_from_file_location(name, os.path.join(HERE, name + '.py'))
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


C = load('content')
PAGES = {}
for mod in C.MODULES:
    for p in load(mod).PAGES:
        PAGES[p['slug']] = p

TITLE_OF = {}
for p in PAGES.values():
    for c in p.get('cls', []):
        TITLE_OF.setdefault(c, p['title'])
TITLE_OF.update(C.EXTRA_NAMES)

ENGINE_BASES = {'UWidget', 'UPanelWidget', 'UContentWidget', 'UPanelSlot', 'UObject', 'UDataAsset', 'UBlueprintFunctionLibrary'}


def friendly(name):
    if name in TITLE_OF:
        return TITLE_OF[name]
    return re.sub(r'^[UFE](UMGGrouper)', r'\1', name)


def disp(n):
    n = re.sub(r'^b(?=[A-Z])', '', n)
    n = re.sub(r'(?<=[a-z0-9])(?=[A-Z])', ' ', n)
    n = re.sub(r'(?<=[A-Z])(?=[A-Z][a-z]{2,})', ' ', n)
    return n.replace('_', ' ')


BP_TYPES = {'FVector2D': 'Vector 2D', 'FVector': 'Vector', 'FLinearColor': 'Linear Color', 'FSlateBrush': 'Slate Brush',
            'FText': 'Text', 'FName': 'Name', 'FString': 'String', 'int32': 'Integer', 'float': 'Float', 'bool': 'Boolean',
            'FSlateFontInfo': 'Slate Font Info', 'FMargin': 'Margin', 'FIntPoint': 'Int Point', 'uint8': 'Byte',
            'FHitResult': 'Hit Result', 'FKey': 'Key', 'double': 'Float', 'ECollisionChannel': 'Collision Channel'}


def clean_doc(s):
    s = s.strip().rstrip('/').strip()
    s = re.sub(r'\b[UFE]UMGGrouper\w+::(\w+)', r'\1', s)
    s = re.sub(r'\s*\([^()]*\.h\b[^()]*\)', '', s)
    sentences = re.split(r'(?<=[.!?])\s+', s)
    sentences = [x for x in sentences if 'header comment' not in x and not re.search(r'\w+\.h\b', x)]
    s = ' '.join(sentences)
    s = re.sub(r'\b[UFE]UMGGrouper\w+', lambda m: friendly(m.group(0)), s)
    s = re.sub(r'\b(\w+)::(\w+)', lambda m: m.group(2) if m.group(1).startswith(('UMGGrouper', 'EUMG')) else m.group(0), s)
    s = re.sub(r'\s*@param\s+(\w+)\s*', lambda m: '<br>`' + disp(m.group(1)) + '`: ', s)
    s = re.sub(r'\s*@return\s*', '<br>Returns: ', s)
    s = re.sub(r'^(<br>)+', '', s)
    return s.replace('|', '\\|').replace('\n', ' ').strip()


def ptype(t):
    t = t.replace('const ', '').replace('&', '').strip()
    t = re.sub(r'TEnumAsByte<(\w+)>', r'\1', t)
    t = re.sub(r'TObjectPtr<(\w+)>', r'\1', t)
    t = re.sub(r'\b[UFE](UMGGrouper\w+)', r'\1', t)
    t = re.sub(r'\bU(Widget|PanelWidget|TreePanel|Texture2D|Material\w*)\b', r'\1', t)
    t = re.sub(r'\bA(Actor)\b', r'\1', t)
    t = t.replace('*', '').strip()
    t = re.sub(r'\b(\w+)\b', lambda m: BP_TYPES.get(m.group(1), m.group(1)), t)
    t = re.sub(r'TArray<(.*)>', r'Array of \1', t)
    t = re.sub(r'TSubclassOf<(.*)>', r'Class of \1', t)
    return t


def pdefault(d):
    if not d:
        return ''
    d = re.sub(r'(\d)\.?f\b', r'\1', d)
    d = re.sub(r'^\w+::(\w+)$', r'\1', d)
    d = re.sub(r'\bUMGGrouperRowCardStyle::\w+(\(\))?', 'style default', d)
    d = re.sub(r'^F(Vector2D|LinearColor|Margin|IntPoint)\((.*)\)$', r'\2', d)
    if len(d) > 40:
        return ''
    return '`' + d.replace('|', '\\|') + '`'


def visible_prop(p):
    return 'Edit' in p['spec'] or 'Blueprint' in p['spec'] or 'Visible' in p['spec']


STOP = set()


def chain(cls):
    out = []
    while cls and cls in T and cls not in ENGINE_BASES and (not out or cls not in STOP):
        out.append(cls)
        cls = T[cls].get('base')
    return out


def prop_table(classes, owner_title):
    rows = []
    for c in classes:
        for p in T[c]['props']:
            if not visible_prop(p):
                continue
            src = '' if c == classes[0] else ' *(from {})*'.format(friendly(c))
            ro = ' *(read only)*' if 'BlueprintReadOnly' in p['spec'] and 'Edit' not in p['spec'] else ''
            rows.append('| `{}` | {} | {} | {}{}{} |'.format(disp(p['name']), ptype(p['type']), pdefault(p['default']), clean_doc(p['doc']), src, ro))
    if not rows:
        return ''
    return '| Property | Type | Default | What it does |\n| --- | --- | --- | --- |\n' + '\n'.join(rows) + '\n'


def sig(f):
    args = []
    for a in [x.strip() for x in f['args'].split(',') if x.strip()]:
        m = re.match(r'(.*?)\s*\b(\w+)\s*(=\s*(.*))?$', a)
        if m:
            s = '{} {}'.format(ptype(m.group(1)), disp(m.group(2)))
            if m.group(4):
                s += ' = ' + re.sub(r'(\d)\.?f\b', r'\1', m.group(4).strip())
            args.append(s)
    return '{}({})'.format(disp(f['name']), ', '.join(args))


def func_table(classes):
    rows = []
    for c in classes:
        for f in T[c]['funcs']:
            if 'Blueprint' not in f['spec']:
                continue
            ret = ptype(f['ret'])
            ret = '' if ret == 'void' else ret
            tag = ' *(pure)*' if f['pure'] else ''
            if f['static']:
                tag += ' *(static)*'
            src = '' if c == classes[0] else ' *(from {})*'.format(friendly(c))
            rows.append('| `{}` | {} | {}{}{} |'.format(sig(f).replace('|', '\\|'), ret, clean_doc(f['doc']), tag, src))
    if not rows:
        return ''
    return '| Function | Returns | What it does |\n| --- | --- | --- |\n' + '\n'.join(rows) + '\n'


def event_table(classes):
    rows = []
    for c in classes:
        for e in T[c]['events']:
            params = ', '.join('`{}` ({})'.format(disp(x['name']), ptype(x['type'])) for x in e['params']) or '-'
            src = '' if c == classes[0] else ' *(from {})*'.format(friendly(c))
            rows.append('| `{}` | {} | {}{} |'.format(disp(e['name']), params, clean_doc(e['doc']), src))
    if not rows:
        return ''
    return '| Event | Params | Fires when |\n| --- | --- | --- |\n' + '\n'.join(rows) + '\n'


def used_types(classes):
    found = []
    def scan(text):
        for m in re.findall(r'\b([FE]UMGGrouper\w+)', text):
            if m in T and m not in found and T[m]['kind'] in ('struct', 'enum'):
                found.append(m)
    for c in classes:
        for p in T[c]['props']:
            if visible_prop(p):
                scan(p['type'])
        for f in T[c]['funcs']:
            if 'Blueprint' in f['spec']:
                scan(f['args'] + ' ' + f['ret'])
        for e in T[c]['events']:
            for x in e['params']:
                scan(x['type'])
    i = 0
    while i < len(found):
        t = T[found[i]]
        if t['kind'] == 'struct':
            for p in t['props']:
                scan(p['type'])
        i += 1
    return found


def type_section(names):
    out = []
    for n in names:
        t = T[n]
        out.append('#### {}\n'.format(friendly(n)))
        if t['doc']:
            out.append(clean_doc(t['doc']) + '\n')
        if t['kind'] == 'struct':
            out.append('| Field | Type | Default | What it does |\n| --- | --- | --- | --- |')
            for p in t['props']:
                out.append('| `{}` | {} | {} | {} |'.format(disp(p['name']), ptype(p['type']), pdefault(p['default']), clean_doc(p['doc'])))
        else:
            out.append('| Value | What it means |\n| --- | --- |')
            for v in t['values']:
                out.append('| `{}` | {} |'.format(v['display'] or v['name'], clean_doc(v['doc'])))
        out.append('')
    return '\n'.join(out)


def rel(slug, target):
    depth = slug.count('/')
    return '../' * depth + target


def bullet(items):
    return '\n'.join('* ' + x for x in items) + '\n'


def steps(items):
    return '\n'.join('{}. {}'.format(i + 1, x) for i, x in enumerate(items)) + '\n'


def render(p):
    slug = p['slug']
    o = ['# ' + p['title'], '']
    if p.get('tagline'):
        o += ['**' + p['tagline'] + '**', '']
    for g in p.get('gifs', [])[:1]:
        o += ['![{}]({})'.format(p['title'], rel(slug, 'docs-assets/' + g[0])), '']
    if p.get('intro'):
        o += [p['intro'].strip(), '']
    if p.get('good'):
        o += ['**Good for:**', '', bullet(p['good'])]
    if p.get('setup'):
        o += ['## Set It Up', '', steps(p['setup'])]
    for g in p.get('gifs', [])[1:]:
        o += ['![{}]({})'.format(g[1], rel(slug, 'docs-assets/' + g[0])), '']
    for title, body in p.get('sections', []):
        o += ['## ' + title, '', body.strip(), '']
    if p.get('tips'):
        o += ['## Tips & Gotchas', '', bullet(p['tips'])]
    classes = p.get('cls', [])
    shared = p.get('shared', [])
    STOP.clear()
    STOP.update(shared)
    if classes and not p.get('no_reference'):
        o += ['## Reference', '']
        for c in shared:
            o += ['### ' + friendly(c) + ' (shared)', '']
            for title, fn in (('Properties', lambda: prop_table([c], '')), ('Functions', lambda: func_table([c])), ('Events', lambda: event_table([c]))):
                t = fn()
                if t:
                    o += ['#### ' + title, '', t]
        for i, c in enumerate(classes):
            ch = chain(c)
            if len(classes) > 1:
                o += ['### ' + friendly(c), '']
                hp = '####'
            else:
                hp = '###'
            pt = prop_table(ch, p['title'])
            if pt:
                o += [hp + ' Properties', '', pt]
            if p.get('slot') and i == 0:
                st = prop_table(chain(p['slot']), '')
                if st:
                    o += [hp + ' Child Slot Properties', '', 'Select a child in the hierarchy to see these in its Details panel, under **Slot**.', '', st]
            ft = func_table(ch)
            if ft:
                o += [hp + ' Functions', '', ft]
            et = event_table(ch)
            if et:
                o += [hp + ' Events', '', et]
        names = used_types(shared + classes + ([p['slot']] if p.get('slot') else []))
        names = [n for n in names if n not in C.SKIP_TYPES]
        if names:
            o += ['### Data Types', '', type_section(names)]
    if p.get('see'):
        o += ['## See Also', '']
        for s in p['see']:
            o.append('* [{}]({})'.format(PAGES[s]['title'], rel(slug, s + '.md')))
        o.append('')
    text = '\n'.join(o).rstrip() + '\n'
    text = text.replace('{ROOT}', rel(slug, ''))
    return text


written = 0
for slug, p in PAGES.items():
    path = os.path.join(OUT, slug + '.md')
    os.makedirs(os.path.dirname(path), exist_ok=True)
    open(path, 'w', encoding='utf-8', newline='\n').write(render(p))
    written += 1

summary = ['# Table of Contents', '', '* [Introduction](README.md)', '']
for section, slugs in C.SUMMARY:
    summary += ['## ' + section, '']
    for s in slugs:
        summary.append('* [{}]({}.md)'.format(PAGES[s]['title'], s))
    summary.append('')
open(os.path.join(OUT, 'SUMMARY.md'), 'w', encoding='utf-8', newline='\n').write('\n'.join(summary))

listed = {s for _, sl in C.SUMMARY for s in sl}
missing = set(PAGES) - listed - {'README'}
if missing:
    print('NOT IN SUMMARY', missing)

idx = ['# All Widgets', '', 'Every widget in the plugin, with what it\'s for. They all show up in the Widget Designer palette under **UMG ToolKit**.', '']
for section, slugs in C.SUMMARY:
    rows = [s for s in slugs if PAGES[s].get('cls') and PAGES[s].get('index', True)]
    if not rows:
        continue
    idx += ['## ' + section, '', '| Widget | What it is |', '| --- | --- |']
    for s in rows:
        idx.append('| [{}](../{}.md) | {} |'.format(PAGES[s]['title'], s, PAGES[s].get('tagline', '')))
    idx.append('')
open(os.path.join(OUT, 'reference', 'all-widgets.md'), 'w', encoding='utf-8', newline='\n').write('\n'.join(idx))

gif = ['# Media the doc pages expect', '',
       'Capture these and drop them in `UMGToolkitDoc/docs-assets/` with these exact names. GIFs: 800-1000 px wide, under 8 MB, 10-15 s loops. Dark neutral background, same art style on every capture.', '',
       '| File | Used on | What to capture |', '|---|---|---|']
seen = set()
order = ['README'] + [s for _, sl in C.SUMMARY for s in sl]
for s in order:
    for g in PAGES[s].get('gifs', []):
        if g[0] in seen:
            continue
        seen.add(g[0])
        gif.append('| {} | {} | {} |'.format(g[0], PAGES[s]['title'], g[1]))
open(GIF_OUT, 'w', encoding='utf-8', newline='\n').write('\n'.join(gif) + '\n')
print('pages', written, 'gifs', len(seen))
