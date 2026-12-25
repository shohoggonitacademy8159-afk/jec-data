import json,re,collections,sys,random
sys.path.insert(0,'/tmp/w')
Q='/home/claude/jec-data/qx/'
def load():
    out=[]
    m=json.load(open(Q+'manifest.json'))
    xp={}
    for f in m.get('xpf',[]):xp.update(json.load(open(Q+f))['p'])
    s=open('/home/claude/job-exam-coach/www/snap.js',encoding='utf-8').read();o,_=json.JSONDecoder().raw_decode(s[s.index('{'):])
    ids=set()
    for x in o['questions']:
        ids.add(x['id'])
        for i,q in enumerate(x.get('pk') or [x['q']]):out.append(('app',x['id'],i,x.get('s'),x.get('ch') or x.get('c') or x.get('t') or '',q))
    for f in m['files']+m.get('files5',[]):
        for x in json.load(open(Q+f))['docs']:
            if x['id'] in ids:continue
            for i,q in enumerate(x.get('pk') or [x['q']]):out.append((f,x['id'],i,x.get('s'),x.get('ch') or x.get('c') or x.get('t') or '',q))
    return out
STOP=set('কোনটি কোন শব্দ শব্দের শব্দটি সঠিক এর হলো অর্থ কী কি কে সন্ধি বিচ্ছেদ সমাস ব্যাসবাক্য নিচের থেকে এবং the of is a an in to'.split())
def bg(t):
    t=re.sub(r'[^\w\u0980-\u09ff]+',' ',str(t)).lower();r=set()
    for w in t.split():
        if w in STOP:continue
        r|={w[i:i+2] for i in range(len(w)-1)}
    return r
def cov(o,qb):
    b=bg(o);return len(b&qb)/len(b) if b else 0
def sim(a,b):
    a,b=bg(a),bg(b);return len(a&b)/max(1,min(len(a),len(b)))
if __name__=='__main__':
    A=load();print('মোট',len(A));bad=[]
    for r in A:
        q=r[5]
        try:o=q[1];a=q[2];c=o[a]
        except Exception:continue
        if len(o)<3 or not re.search(r'[^\d\W]',str(c)) :continue
        qb=bg(q[0]);cc=cov(c,qb);w=[cov(x,qb) for i,x in enumerate(o) if i!=a];s=max(sim(x,c) for i,x in enumerate(o) if i!=a)
        if cc>=.6 and max(w)<=.34 and s<=.4:bad.append(r)
    print('সন্দেহজনক',len(bad));print(collections.Counter(r[3] for r in bad))
    k=collections.Counter((r[3],'app' if r[0]=='app' else 'online',r[4]) for r in bad)
    for x,n in k.most_common(70):print(n,x)
    json.dump(bad,open('/tmp/w/bad.json','w'),ensure_ascii=False)
