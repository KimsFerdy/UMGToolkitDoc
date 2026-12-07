import re, json, importlib.util, os, sys
os.chdir(os.path.dirname(os.path.abspath(__file__)))
sys.argv=['x','..','../../UMGToolkit/GIF_LIST.md']
HERE=os.path.dirname(os.path.abspath(__file__))
spec=importlib.util.spec_from_file_location('gen',os.path.join(HERE,'gen.py')); g=importlib.util.module_from_spec(spec); spec.loader.exec_module(g)
T=g.T
alln=set()
for t in T.values():
    for k in ('props','funcs','events'):
        for x in t.get(k,[]): alln.add(g.disp(x['name']))
    for v in t.get('values',[]): alln.add(v['display'] or v['name'])
titles={p['title'] for p in g.PAGES.values()}
for slug,p in g.PAGES.items():
    names=set()
    cls=p.get('cls',[])+p.get('shared',[])+([p['slot']] if p.get('slot') else [])
    for c in cls:
        for cc in g.chain(c):
            for k in ('props','funcs','events'):
                for x in T[cc].get(k,[]): names.add(g.disp(x['name']))
    for n in g.used_types(cls):
        for x in T[n].get('props',[]): names.add(g.disp(x['name']))
    text=json.dumps({k:v for k,v in p.items() if k in('intro','setup','tips','sections','good')})
    bad=[]
    for b in re.findall(r'\*\*([^*]+)\*\*',text):
        b=b.strip()
        if b in names or b in titles: continue
        bad.append(b + (' [elsewhere]' if b in alln else ''))
    if bad: print(slug, '|', '; '.join(sorted(set(bad))))
