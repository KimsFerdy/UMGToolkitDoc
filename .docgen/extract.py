import json, os, re, sys

ROOT = sys.argv[1]
OUT = sys.argv[2]

types = {}
delegates = {}
palette = {}


def clean_doc(lines):
    text = ' '.join(l.strip().lstrip('*').strip() for l in lines)
    text = text.replace('/**', '').replace('*/', '').strip()
    return re.sub(r'\s+', ' ', text)


def parse_specifiers(s):
    return s


def read_decl(lines, i):
    buf = ''
    while i < len(lines):
        buf += ' ' + lines[i].strip()
        if ';' in lines[i] or '{' in lines[i]:
            break
        i += 1
    return buf.strip(), i


for dp, dn, fn in os.walk(ROOT):
    for f in fn:
        p = os.path.join(dp, f)
        if f.endswith('.cpp'):
            src = open(p, encoding='utf-8', errors='ignore').read()
            for m in re.finditer(r'U(\w+)::GetPaletteCategory\(\)\s*\{[^}]*?(?:LOCTEXT|NSLOCTEXT)\(([^)]*)\)', src, re.S):
                parts = re.findall(r'"([^"]*)"', m.group(2))
                if parts:
                    palette['U' + m.group(1)] = parts[-1]
            continue
        if not f.endswith('.h'):
            continue
        rel = os.path.relpath(p, ROOT).replace('\\', '/')
        lines = open(p, encoding='utf-8', errors='ignore').read().split('\n')
        doc = []
        indoc = False
        cur = None
        i = 0
        while i < len(lines):
            line = lines[i]
            s = line.strip()
            if indoc:
                doc.append(s)
                if '*/' in s:
                    indoc = False
                i += 1
                continue
            if s.startswith('/**'):
                doc = [s]
                if '*/' not in s:
                    indoc = True
                i += 1
                continue
            m = re.match(r'DECLARE_DYNAMIC_MULTICAST_DELEGATE(?:_(\w+))?\((.*)', s)
            if m:
                decl, i = read_decl(lines, i)
                args = decl[decl.index('(') + 1:decl.rindex(')')]
                parts = [a.strip() for a in args.split(',')]
                name = parts[0]
                params = []
                for k in range(1, len(parts) - 1, 2):
                    params.append({'type': parts[k], 'name': parts[k + 1]})
                delegates[name] = params
                doc = []
                i += 1
                continue
            m = re.match(r'(UCLASS|USTRUCT|UENUM)\((.*)\)', s)
            if m:
                kind = m.group(1)
                spec = m.group(2)
                j = i + 1
                while j < len(lines) and not lines[j].strip():
                    j += 1
                d = lines[j].strip()
                if kind == 'UENUM':
                    mm = re.match(r'enum(?:\s+class)?\s+(\w+)', d)
                    name = mm.group(1)
                    vals = []
                    k = j + 1
                    vdoc = []
                    while k < len(lines) and '};' not in lines[k]:
                        t = lines[k].strip()
                        if t.startswith('/**'):
                            vdoc = [t]
                            while '*/' not in t:
                                k += 1
                                t = lines[k].strip()
                                vdoc.append(t)
                        else:
                            vm = re.match(r'(\w+)\s*(?:=\s*[^,U]*)?\s*(?:UMETA\((.*)\))?\s*,?', t)
                            if vm and vm.group(1) not in ('{',) and t and not t.startswith('//'):
                                disp = None
                                if vm.group(2):
                                    dm = re.search(r'DisplayName\s*=\s*"([^"]*)"', vm.group(2))
                                    disp = dm.group(1) if dm else None
                                    if 'Hidden' in vm.group(2):
                                        k += 1
                                        vdoc = []
                                        continue
                                vals.append({'name': vm.group(1), 'display': disp, 'doc': clean_doc(vdoc)})
                                vdoc = []
                        k += 1
                    types[name] = {'kind': 'enum', 'file': rel, 'doc': clean_doc(doc), 'values': vals, 'spec': spec}
                    doc = []
                    i = k
                    continue
                mm = re.match(r'(?:class|struct)\s+(?:\w+_API\s+)?(\w+)\s*(?::\s*public\s+(\w+))?', d)
                if mm:
                    cur = mm.group(1)
                    types[cur] = {'kind': 'class' if kind == 'UCLASS' else 'struct', 'file': rel, 'base': mm.group(2),
                                  'doc': clean_doc(doc), 'spec': spec, 'props': [], 'funcs': [], 'events': []}
                doc = []
                i = j + 1
                continue
            m = re.match(r'UPROPERTY\((.*)\)\s*$', s)
            if m and cur:
                spec = m.group(1)
                decl, i = read_decl(lines, i + 1)
                decl = decl.rstrip(';').strip()
                dm = re.match(r'(.*?)\s+(\w+)\s*(?:=\s*(.*)|\{(.*)\})?$', decl)
                if dm:
                    ptype, pname, default = dm.group(1), dm.group(2), (dm.group(3) or dm.group(4))
                    cat = re.search(r'Category\s*=\s*"([^"]*)"', spec)
                    entry = {'type': ptype.strip(), 'name': pname, 'default': (default or '').strip(), 'spec': spec,
                             'category': cat.group(1) if cat else '', 'doc': clean_doc(doc)}
                    if 'BlueprintAssignable' in spec:
                        entry['params'] = None
                        types[cur]['events'].append(entry)
                    else:
                        types[cur]['props'].append(entry)
                doc = []
                i += 1
                continue
            m = re.match(r'UFUNCTION\((.*)\)\s*$', s)
            if m and cur:
                spec = m.group(1)
                decl, i = read_decl(lines, i + 1)
                decl = re.sub(r'\s*(\{.*|;)$', '', decl).strip()
                fm = re.match(r'(?:static\s+|virtual\s+)*(.*?)\s*\b(\w+)\s*\((.*)\)\s*(const)?', decl)
                if fm:
                    cat = re.search(r'Category\s*=\s*"([^"]*)"', spec)
                    types[cur]['funcs'].append({'ret': fm.group(1).strip(), 'name': fm.group(2), 'args': fm.group(3).strip(),
                                                'pure': 'BlueprintPure' in spec, 'callable': 'Blueprint' in spec,
                                                'static': decl.startswith('static'), 'spec': spec,
                                                'category': cat.group(1) if cat else '', 'doc': clean_doc(doc)})
                doc = []
                i += 1
                continue
            if s and not s.startswith('//') and not s.startswith('UPROPERTY') and not s.startswith('UFUNCTION') and not s.startswith('GENERATED'):
                doc = []
            i += 1

for t in types.values():
    for e in t.get('events', []):
        e['params'] = delegates.get(e['type'], [])

json.dump({'types': types, 'palette': palette, 'delegates': delegates}, open(OUT, 'w', encoding='utf-8'), indent=1)
print(len(types), 'types', sum(1 for t in types.values() if t['kind'] == 'class'), 'classes', len(palette), 'palette')
