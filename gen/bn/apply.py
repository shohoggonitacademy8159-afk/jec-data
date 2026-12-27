# জব সলিউশনের বাংলা: gen/bn/list<k>.txt + a<k>.txt; python3 gen/bn/apply.py 1 [2 …]
import json,re,glob,sys,collections
R='/home/claude/jec-data/';G=R+'gen/bn/'
B={};k=0
for p in sorted(glob.glob(G+'b*.txt')):
    for l in open(p,encoding='utf8'):
        l=l.strip()
        if l[:2]=='%%':k=l[2:];assert k not in B,k;B[k]=[]
        elif l:B[k].append(l)
def intro():
    D={}
    for h,t in json.load(open(G+'intro.json',encoding='utf8')).items():
        if ' — পরিচিতি' not in h:continue
        nm=h.replace(' — পরিচিতি','').strip();P=[x.strip(' ।') for x in re.split(r'।\s*',t) if x.strip(' ।')];O=[]
        for x in P:
            if O and len(O[-1])+len(x)<70:O[-1]+='; '+x
            else:O.append(x)
        D[nm.replace(' ','_')]=[nm+':']+['• '+x for x in O]
    return D
I=intro()
n1=lambda t:re.sub(r'\s+',' ',t).strip()
nn=lambda t:re.sub(r'[\s‌‍]+','',t)
W={}
for p in glob.glob(G+'w*.txt'):
    for l in open(p,encoding='utf8'):
        if '|' in l:a,b=l.strip().split('|',1);W[nn(a)]=b
key=lambda q:(n1(q[0]),tuple(sorted(map(n1,q[1]))),n1(q[1][q[2]]))
T={};ub=set();miss=[]
for a in sys.argv[1:]:
    A={}
    for b in re.split(r'^#(?=\d+$)',open(f'{G}a{a}.txt',encoding='utf8').read(),flags=re.M)[1:]:
        L=[x.strip() for x in b.strip().split('\n') if x.strip()];assert L[2][0]=='@',L
        A[int(L[0])]=(L[1],L[2][1:].split(),dict(x.split('=',1) for x in L[3:]))
    for l in open(f'{G}list{a}.txt',encoding='utf8'):
        n,t,q=json.loads(l)
        if n not in A:miss.append((a,n));continue
        f,bs,o=A[n];ks={int(k)-1 for k in o};assert q[2] not in ks and all(k<len(q[1]) for k in ks),(a,n,q[1],ks)
        w={}
        for i,x in enumerate(q[1]):
            if i==q[2]:continue
            if str(i+1) in o:w[n1(x)]=o[str(i+1)]
            elif nn(x) in W:w[n1(x)]=W[nn(x)]+'।'
            else:miss.append((a,n,i+1,x));w[n1(x)]=''
        ub|=set(bs);T[key(q)]=(f,'\n\n'.join('\n'.join(I[b[2:]] if b[:2]=='I:' else B[b]) for b in bs),w)
if miss:raise SystemExit('বাকি: '+'\n'.join(map(str,miss)))
c=collections.Counter()
for p in glob.glob(R+'qx/*.json'):
    if 'manifest' in p:continue
    d=json.load(open(p,encoding='utf8'));ch=0
    for x in d.get('docs',[]):
        for q in x.get('pk',[]):
            v=T.get(key(q)) if len(q)>3 and 0<=q[2]<len(q[1]) else None
            if not v:continue
            e=f"✅ {n1(q[1][q[2]])}: {v[0]}\n\n{v[1]}\n\n"+'\n'.join(f'❌ {n1(o)}: {v[2][n1(o)]}' for i,o in enumerate(q[1]) if i!=q[2])
            if '❌' in q[3] and '📖' in q[3]:continue   # আগের পূর্ণ ব্যাখ্যা থাকলে তা-ই থাকে
            c['jsol' if '/jsol' in p else 'bank']+=1
            if q[3]!=e:q[3]=e;ch=1
    if ch:json.dump(d,open(p,'w',encoding='utf8'),ensure_ascii=False,separators=(',',':'))
print(len(T),dict(c),'unused',set(B)-ub)
