# ব্যাখ্যা বসায়: ব্যাংকে (docid+index), পরে হুবহু একই প্রশ্ন জব সলিউশনে। usage: apply.py a.txt b.txt …
import json,glob,re,sys
sys.path.insert(0,'/tmp')
from par import parse,R
D={}
for p in sys.argv[1:]: D.update(parse(p))
norm=lambda s:re.sub(r"[\s।?,;:'‘’\"“”()\-–—]+",'',s)
bank={f:json.load(open(f,encoding='utf8')) for f in glob.glob('qx/qbj-*.json')}
idx={d['id']:(f,d) for f,j in bank.items() for d in j['docs']}
ch=set();n=0;new=set()
for k,(ok,bad) in D.items():
    r=R[k];f,d=idx[r[1]];q=d['pk'][int(r[2])]
    assert q[0].replace('|','/')[:40]==r[3].replace('|','/')[:40],(k,q[0],r[3])
    assert set(bad)==set(range(1,len(q[1])+1))-{q[2]+1},k
    q[3]=f"✅ {q[1][q[2]]}: {ok}\n\n"+'\n'.join(f"❌ {q[1][i-1]}: {bad[i]}" for i in sorted(bad))
    ch.add(f);n+=1;new.add((norm(q[0]),frozenset(q[1]),q[1][q[2]]))
B={}
for f,j in bank.items():
    for d in j['docs']:
        if 'gkbd' in d['id']:
            for q in d['pk']:
                if '❌' in q[3]: B[(norm(q[0]),frozenset(q[1]),q[1][q[2]])]=q[3]
c=0;left=0
for f in glob.glob('qx/jsol-*.json'):
    j=json.load(open(f,encoding='utf8'));t=0
    for d in j['docs']:
        for q in d['pk']:
            if len(q)>5 and q[5]=='বাংলাদেশ বিষয়াবলি' and isinstance(q[2],int) and 0<=q[2]<len(q[1]) and ('❌' not in (q[3] or '') or (norm(q[0]),frozenset(q[1]),q[1][q[2]]) in new):
                e=B.get((norm(q[0]),frozenset(q[1]),q[1][q[2]]) if isinstance(q[2],int) and 0<=q[2]<len(q[1]) else None)
                if e:
                    if q[3]!=e: q[3]=e;t=1;c+=1
                else: left+=1
    if t: json.dump(j,open(f,'w',encoding='utf8'),ensure_ascii=False,separators=(',',':'))
for f in ch: json.dump(bank[f],open(f,'w',encoding='utf8'),ensure_ascii=False,separators=(',',':'))
rem=sum('❌' not in q[3] for j in bank.values() for d in j['docs'] if 'gkbd' in d['id'] for q in d['pk'])
print('bank',n,'jsol copied',c,'jsol left',left,'bank left',rem)
