#!/usr/bin/env python3
"""সমার্থক শব্দ ও বাগধারার কাছাকাছি অপশন: near.txt, nid.txt, more.txt → qx/nq-bl9.json, nq-bl9h.json, xp/opt-1.json, xp/pk-1.json (একবার চালানোর)"""
import json,re,random,hashlib,subprocess,collections
B='../../qx/';L=lambda f:json.load(open(B+f,encoding='utf-8'))
NE={l.split('|')[0]:[tuple(x.split('=',1)) for x in l.rstrip('\n').split('|')[1].split(';')] for l in open('near.txt',encoding='utf-8')}
ND={a:(b,c.split(',')) for a,b,c in (l.rstrip('\n').split('|') for l in open('nid.txt',encoding='utf-8'))}
MO=dict(l.rstrip('\n').split('=',1) for l in open('more.txt',encoding='utf-8'))
AL={'জল':'পানি','সোনা':'স্বর্ণ','ঘোড়া':'অশ্ব','ছেলে':'পুত্র','মেয়ে':'কন্যা','সাগর':'সমুদ্র','অগ্নি/আগুন':'আগুন'}
IA={a:b for a,b,*_ in (l.split('|') for l in open('../pk/idiom.txt',encoding='utf-8'))}
S9=L('nq-bl9.json');P={x['id']:x for x in S9['docs']};H9=L('nq-bl9h.json');PH={x['id']:x for x in H9['docs']}
IO={}
SY=collections.defaultdict(set)
for l in open('../pk/syn.txt',encoding='utf-8'):
    a,b,_=l.split('|');SY[AL.get(a,a)]|=set(re.sub(r' \(.*?\)','',b).split(', '))
for q in P['nq-bl9-4']['pk']:
    m=re.match(r"নিচের কোনটি '(.*?)' শব্দের প্রতিশব্দ( নয়)?\?",q[0])
    if m:
        k=AL.get(m[1],m[1]);SY[k]|={o for j,o in enumerate(q[1]) if (j!=q[2])==bool(m[2])}
        r=q[3].split('📖')[1].split('\n')[0];SY[k]|={w.split(':')[0].strip(' ।') for w in re.split(r"[;,]|আরও:|প্রতিশব্দ:",r)}
for q in P['nq-bl9-7']['pk']:
    m=re.match(r"'(.*)' বাগ্‌ধারার অর্থ কী\?",q[0]);n=re.match(r"'(.*)' অর্থে কোন বাগ্‌ধারাটি",q[0])
    if m:IO[m[1]]=q[1][q[2]]
    elif n:IO[q[1][q[2]]]=n[1]
bad=[(k,w) for k,v in NE.items() for w,_ in v if w in SY[k]];print('সমার্থকের সঙ্গে সংঘর্ষ',bad)
no=[(k,i) for k,(_,n) in ND.items() for i in n if i not in IA and i not in IO and i not in MO];print('অর্থ নেই',no)
rg=lambda t:random.Random(hashlib.md5(t.encode()).hexdigest())
use=collections.Counter()
def pick(k,pool,n,key):
    r=rg(key);p=list(pool);r.shuffle(p);p.sort(key=lambda x:use[(k,x[0] if isinstance(x,tuple) else x)]);o=p[:n]
    for x in o:use[(k,x[0] if isinstance(x,tuple) else x)]+=1
    return o
def mk(q,c,w,head,con):
    """c=সঠিক অপশন, w=[(অপশন,ব্যাখ্যা)]"""
    o=[c]+[a for a,_ in w];assert len(set(o))==4,(q,o);rg(q+c).shuffle(o)
    return [q,o,o.index(c),head+'\n'+con+''.join(f'\n❌ {a}: {b}' for a,b in w)]
def con(e):return next(l for l in e.split('\n') if l.startswith('📖'))
def syn(q,neg,h):
    k=AL.get(h,h);c=q[1][q[2]];e=q[3]
    if not neg:return mk(q[0],c,[(a,f'অর্থ {b}।') for a,b in pick(k,NE[k],3,q[0]+c)],e.split('\n')[0],con(e))
    a,b=pick(k,NE[k],1,'নয়'+q[0])[0];ws=[l[2:].split(': ',1) for l in e.split('\n') if l.startswith('❌ ')];assert len(ws)==3
    return mk(q[0],a,[tuple(x) for x in ws],f"✅ {a}: অর্থ {b}। '{h}' শব্দের সমার্থক নয়।",con(e))
def idm(q,h,mean,M,bg):
    lit,n=ND[h];e=q[3];c=q[1][q[2]];G=lambda i:M.get(i) or IO.get(i) or IA.get(i) or MO[i]
    if mean:w=[(lit,f'আক্ষরিক অর্থ ধরে করা ভুল; {bg}য় এ অর্থ হয় না।')]+[(G(i),f"'{i}' {bg}র অর্থ।") for i in pick(h+'m',n,2,q[0])]
    else:w=[(i,f'অর্থ {G(i)}।') for i in pick(h,n,3,q[0]+'i')]
    assert G(h) not in [G(i) for i in n],(h,n)
    return mk(q[0],c,w,e.split('\n')[0],con(e))
if bad or no:raise SystemExit
ct=collections.Counter()
for i,q in enumerate(P['nq-bl9-4']['pk']):
    m=re.match(r"নিচের কোনটি '(.*?)' শব্দের প্রতিশব্দ( নয়)?\?",q[0])
    if m:P['nq-bl9-4']['pk'][i]=syn(q,m[2],m[1]);ct['অনলাইন সমার্থক']+=1
for i,q in enumerate(P['nq-bl9-7']['pk']):
    m=re.match(r"'(.*)' বাগ্‌ধারার অর্থ কী\?",q[0]);n=re.match(r"'(.*)' অর্থে কোন বাগ্‌ধারাটি",q[0])
    if m or n:P['nq-bl9-7']['pk'][i]=idm(q,m[1] if m else q[1][q[2]],bool(m),IO,'বাগ্‌ধারা');ct['অনলাইন বাগধারা']+=1
for i,q in enumerate(PH['nq-bl9h-2']['pk']):
    m=re.match(r"কোন গুচ্ছের সবগুলো শব্দ '(.*?)'-এর প্রতিশব্দ\?",q[0])
    if not m:print('গুচ্ছ নয়',q[0]);continue
    k=AL.get(m[1],m[1]);S=SY[k];al=[o.split(', ') for o in q[1]]
    pl=pick(k,NE[k],3,q[0]);w=[];ok=1
    for j,o in enumerate(al):
        if j==q[2]:continue
        f=[x for x in o if x not in S]
        if len(f)!=1:ok=0;print('গুচ্ছ',q[0],o,f);break
        a,b=pl.pop();o2=[a if x==f[0] else x for x in o];w.append((', '.join(o2),f"'{a}' অর্থ {b}। বাকি দুটি '{m[1]}' শব্দের প্রতিশব্দ।"))
    if ok:PH['nq-bl9h-2']['pk'][i]=mk(q[0],q[1][q[2]],w,q[3].split('\n')[0],con(q[3]));ct['অনলাইন গুচ্ছ']+=1
QA=[r for r in json.load(open('../pk/q.json',encoding='utf-8')) if r[0] in('pk-bl-04','pk-bl-05')]
X={'pk-bl-04':L('xp/opt-1.json'),'pk-bl-05':L('xp/pk-1.json')}
for pid,ch,q0,o,a,_ in QA:
    K=X[pid]['p'][pid]['k'];key=q0+'¦'+'¦'.join(o);t=K[key];e=t.get('e') or t['q'][3];q=[q0,o,a,e];h=q0.split('‘')[1].split('’')[0]
    if pid=='pk-bl-04':K[key]={'q':syn(q,'নয়' in q0,h)};ct['অ্যাপ সমার্থক']+=1
    else:
        mean='বাগধারাটির' in q0;K[key]={'q':idm(q,h if mean else o[a],mean,IA,'বাগধারা')};ct['অ্যাপ বাগধারা']+=1
W=lambda f,d:json.dump(d,open(B+f,'w',encoding='utf-8'),ensure_ascii=False,separators=(',',':'))
W('nq-bl9.json',S9);W('nq-bl9h.json',H9);W('xp/opt-1.json',X['pk-bl-04']);W('xp/pk-1.json',X['pk-bl-05']);print(dict(ct))
