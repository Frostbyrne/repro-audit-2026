import json, subprocess, re, os, base64, concurrent.futures as cf
pool=json.load(open('data/pool_enriched.json'))
os.makedirs('data/meta',exist_ok=True)
def get(p):
    m=re.match(r'https?://github\.com/([^/\s]+)/([^/\s#?]+)',p['repo']); o,n=m.group(1),m.group(2).removesuffix('.git')
    f=f"data/meta/{p['id']}.json"
    if os.path.exists(f): return
    gh=p.get('gh') or {}; br=(gh.get('defaultBranchRef') or {}).get('name') or 'HEAD'
    t=subprocess.run(['gh','api',f'repos/{o}/{n}/git/trees/{br}?recursive=1','--jq','[.tree[]|select(.type=="blob")|.path]'],capture_output=True,text=True).stdout
    r=subprocess.run(['gh','api',f'repos/{o}/{n}/readme','--jq','.content'],capture_output=True,text=True).stdout
    api_error=None
    try: files=json.loads(t)
    except Exception: files=[]
    if not isinstance(files,list): api_error=str(files)[:200]; files=[]
    try: readme=base64.b64decode(r).decode('utf-8','ignore')[:12000]
    except Exception: readme=''
    json.dump({'id':p['id'],'owner':o,'name':n,'branch':br,'nfiles':len(files),'files':files[:400],'readme':readme,'api_error':api_error},open(f,'w'))
with cf.ThreadPoolExecutor(2) as ex: list(ex.map(get,pool))
print(len(os.listdir('data/meta')))
