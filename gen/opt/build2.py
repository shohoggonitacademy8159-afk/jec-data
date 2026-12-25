import re,json,random,hashlib,collections,sys
sys.path[:0]=['.','/tmp/w']
from scan import load
QX='/home/claude/jec-data/qx/';A=load();N={(r[1],r[2]) for r in json.load(open('/tmp/w/new.json'))}
ad={};ew={}
for l in open('anto2.txt',encoding='utf-8'):
    a,r=l.rstrip('\n').split('|');ad[a]=re.split(r',(?! )',r)
for l in open('engword.txt',encoding='utf-8'):
    a,r=l.rstrip('\n').split('|');ew[tuple(a.split(' ',1))]=r.split(';')
new={}
def put(r,w,head):
    q=r[5];o=[q[1][q[2]]]+[a for a,_ in w];assert len(set(o))==4,(q[0],o);c=o[0]
    random.Random(hashlib.md5((q[0]+c).encode()).hexdigest()).shuffle(o)
    x=list(q);x[1]=o;x[2]=o.index(c);x[3]=head+''.join(f'\n❌ {a}: {b}' for a,b in w);new[(r[0],r[1],r[2])]=(q,x)
un=set(ad),set(ew);ua=set();ue=set()
for r in A:
    q=r[5];m=re.match(r"'(.*)' শব্দের বিপরীত শব্দ কোনটি\?",q[0])
    if m and r[0].startswith('nq') and m.group(1) in ad:
        k=m.group(1);ua.add(k);put(r,[(w[:-1],f"'{k}' শব্দের সমার্থক বা কাছাকাছি অর্থের; বিপরীত নয়।") if w.endswith('=') else (w.split(':')[0],w.split(':',1)[1]+'।') for w in ad[k]],q[3].split('\n❌')[0])
    m=re.match(r"Choose the word (opposite|nearest) in meaning to ‘(.*?)’",q[0])
    if m and r[0]=='app' and (r[1],r[2]) not in N:
        t=('A' if m.group(1)=='opposite' else 'S',m.group(2))
        if t not in ew:print('নেই',t);continue
        ue.add(t);put(r,[(w[:-1],f"'{t[1]}' শব্দের "+('সমার্থক; বিপরীত নয়।' if w[-1]=='=' else 'বিপরীত; সমার্থক নয়।')) if w[-1] in '=!' else (w.split(':')[0],w.split(':')[1]+'।') for w in ew[t]],q[3])
print(len(new),'অব্যবহৃত',set(ad)-ua,set(ew)-ue)
if len(sys.argv)>1:
    by=collections.defaultdict(list);p=json.load(open(QX+'xp/opt-1.json'))
    for (f,i,n),(a,b) in new.items():
        if f=='app':
            if i.startswith('pk-'):p['p'].setdefault(i,{'k':{}})['k']['¦'.join([a[0]]+a[1])]={'q':b[:4]}
            else:p['p'][i]={'q':b[:4]}
        else:by[f].append((i,n,b))
    json.dump(p,open(QX+'xp/opt-1.json','w'),ensure_ascii=False,separators=(',',':'))
    for f,L in by.items():
        d=json.load(open(QX+f));ix={x['id']:x for x in d['docs']}
        for i,n,b in L:
            x=ix[i]
            if x.get('pk'):
                x['pk'][n]=b
                if n==0 and 'q' in x:x['q']=b
            else:x['q']=b
        json.dump(d,open(QX+f,'w'),ensure_ascii=False,separators=(',',':'))
    o=json.load(open('/tmp/w/new.json'));o=[r for r in o if (r[0],r[1],r[2]) not in new]+[[*k,a,b] for k,(a,b) in new.items()]
    json.dump(o,open('/tmp/w/new.json','w'),ensure_ascii=False)
