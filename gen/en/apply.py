# ইংরেজি ব্যাকরণ ও শব্দভান্ডার: gen/en/list<k>.txt + a<k>.txt; usage: python3 gen/en/apply.py 1 [2 ...]
import json,re,glob,sys,collections
R='/home/claude/jec-data/';G=R+'gen/en/'
B={};k=0
for p in sorted(glob.glob(G+'b*.txt')):
    for l in open(p,encoding='utf8'):
        l=l.strip()
        if l[:2]=='%%':k=l[2:];assert k not in B,k;B[k]=[]
        elif l:B[k].append(l)
P=dict(l.strip().split('|') for l in open(G+'d.txt',encoding='utf8') if '|' in l)
n1=lambda t:re.sub(r'\s+',' ',t).strip()
def key(q):return(n1(q[0]),tuple(sorted(map(n1,q[1]))),n1(q[1][q[2]]))
T={};ub=set()
for a in sys.argv[1:]:
    A={}
    for b in re.split(r'^#(?=\d+$)',open(f'{G}a{a}.txt',encoding='utf8').read(),flags=re.M)[1:]:
        L=[x.strip() for x in b.strip().split('\n') if x.strip()];assert L[2][0]=='@',L
        ph=[x[1:] for x in L[3:] if x[0]=='~'];A[int(L[0])]=(L[1],L[2][1:].split(),ph[0] if ph else None,dict(x.split('=',1) for x in L[3:] if x[0]!='~'))
    for l in open(f'{G}list{a}.txt',encoding='utf8'):
        n,t,q=json.loads(l)
        if n not in A:print('নেই',a,n);continue
        f,bs,ph,o=A[n];O={n1(k):v for k,v in o.items()};assert set(O)<={n1(x) for i,x in enumerate(q[1]) if i!=q[2]},(a,n,set(O)-{n1(x) for x in q[1]})
        W={}
        for i,x in enumerate(q[1]):
            if i==q[2]:continue
            x=n1(x)
            if x in O:W[x]=O[x]
            else:
                assert ph and x in P,(a,n,x);W[x]=f"{ph.replace('_',x)} হয় না; {x} বসে {P[x]}-এ।"
        ub|=set(bs);T[key(q)]=(f,'\n\n'.join('\n'.join(B[b]) for b in bs),W)
c=collections.Counter()
for p in glob.glob(R+'qx/*.json'):
    if 'manifest' in p:continue
    d=json.load(open(p,encoding='utf8'));ch=0
    for x in d.get('docs',[]):
        for q in x.get('pk',[]):
            v=T.get(key(q)) if len(q)>3 and 0<=q[2]<len(q[1]) else None
            if not v:continue
            e=f"✅ {q[1][q[2]]}: {v[0]}\n\n{v[1]}\n\n"+'\n'.join(f'❌ {o}: {v[2][n1(o)]}' for i,o in enumerate(q[1]) if i!=q[2])
            c['jsol' if '/jsol' in p else 'bank']+=1
            if q[3]!=e:q[3]=e;ch=1
    if ch:json.dump(d,open(p,'w',encoding='utf8'),ensure_ascii=False,separators=(',',':'))
print(len(T),dict(c),'unused',set(B)-ub)
