import json, urllib.request, datetime, time, sys
start=datetime.date(2026,9,1); end=datetime.date(2026,11,30)
out={}
d=start
while d<=end:
    url=f"https://huggingface.co/api/daily_papers?date={d.isoformat()}&limit=100"
    try:
        data=json.load(urllib.request.urlopen(url,timeout=60))
    except Exception as e:
        print(d,e,file=sys.stderr); data=[]
    for x in data:
        p=x.get('paper',{})
        if p.get('githubRepo'):
            out[p['id']]={'id':p['id'],'title':p.get('title'),'repo':p['githubRepo'],'date':d.isoformat(),'upvotes':p.get('upvotes'),'summary':(p.get('summary') or '')[:1500]}
    d+=datetime.timedelta(days=1); time.sleep(0.5)
json.dump(list(out.values()),open('data/pool.json','w'),indent=0)
print(len(out))
