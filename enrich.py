import json, subprocess, re, sys
pool=json.load(open('data/pool.json'))
def parse(u):
    m=re.match(r'https?://github\.com/([^/\s]+)/([^/\s#?]+)',u or '')
    return (m.group(1), m.group(2).removesuffix('.git')) if m else None
items=[(p,parse(p['repo'])) for p in pool]
items=[(p,r) for p,r in items if r]
for i in range(0,len(items),40):
    chunk=items[i:i+40]
    q='query{'+' '.join(f'r{j}: repository(owner:{json.dumps(o)}, name:{json.dumps(n)}){{diskUsage primaryLanguage{{name}} isEmpty stargazerCount pushedAt isArchived defaultBranchRef{{name}} }}' for j,(p,(o,n)) in enumerate(chunk))+'}'
    res=subprocess.run(['gh','api','graphql','-f',f'query={q}'],capture_output=True,text=True)
    try: data=json.loads(res.stdout).get('data') or {}
    except Exception: data={}
    for j,(p,(o,n)) in enumerate(chunk):
        p['gh']=data.get(f'r{j}')
json.dump([p for p,_ in items],open('data/pool_enriched.json','w'),indent=0)
ok=[p for p,_ in items if p.get('gh')]
import collections
print(len(items), 'resolved:',len(ok))
print(collections.Counter((p['gh']['primaryLanguage'] or {}).get('name') for p in ok).most_common(8))
print('empty:',sum(p['gh']['isEmpty'] for p in ok))
