# গণিত: gen/ma/list<k>.txt + a<k>.txt + fam.py; python3 gen/ma/apply.py [--write] 1 [2 …]
import json,re,glob,sys,collections
R='/home/claude/jec-data/';G=R+'gen/ma/';sys.path.insert(0,G);import fam2 as fam
W='--write' in sys.argv;K=[a for a in sys.argv[1:] if a!='--write']
n1=lambda t:re.sub(r'\s+',' ',t).strip()
key=lambda q:(n1(q[0]),tuple(sorted(map(n1,q[1]))),n1(q[1][q[2]]))
BL={};k=0
for p in sorted(glob.glob(G+'b*.txt')):
    for l in open(p,encoding='utf8'):
        l=l.strip()
        if l[:2]=='%%':k=l[2:];assert k not in BL,k;BL[k]=[]
        elif l:BL[k].append(l)
BN='০১২৩৪৫৬৭৮৯';bn=lambda n:''.join(BN[int(c)] for c in str(n))
lab=lambda t:re.sub(r'\s*:\s*',':',n1(t))
def make(q,idea,S,P,X,b):
    out=[f'✅ {lab(q[1][q[2]])}: {idea}','','⚡ শর্টকাট ট্রিক:']+['• '+x for x in S]+['','📝 পূর্ণ সমাধান:']
    n=0
    for x in P:
        if x[:1]=='=':out[-1]+=' '+x;continue
        if x.startswith('যাচাই'):out.append('• '+x);continue
        n+=1;out.append(f'• ধাপ {bn(n)}: {x}')
    if X:out+=['','⚠️ যেখানে ভুল হয়:']+[f'❌ {lab(q[1][i])}: {X[i]}' for i in sorted(X)]
    return '\n'.join(out+['','📌 মনে রাখুন:']+[x if x[0]=='•' else x for x in b])
ALLA={};ALLQ={};T={};miss=[];used=collections.Counter()
for a in K:
    A={}
    for b in re.split(r'^#(?=\d+$)',open(f'{G}a{a}.txt',encoding='utf8').read(),flags=re.M)[1:]:
        L=[x.strip() for x in b.strip().split('\n') if x.strip()];S=[];P=[];X={};bk=None
        if len(L)==2 and re.fullmatch(r'=\d+/\d+',L[1]):A[int(L[0])]=L[1];continue
        for l in L[2:]:
            c=l[0]
            if c=='>':S.append(l[1:].strip())
            elif c=='-':P.append(l[1:].strip())
            elif c=='=':P[-1]+=' '+l
            elif c=='@':bk=l[1:]
            elif c=='x':i,r=l[1:].split('=',1);X[int(i)-1]=r
            else:raise SystemExit(('লাইন',a,L[0],l))
        assert S and P and bk in BL,(a,L[0],bk);assert int(L[0]) not in A,L[0]
        A[int(L[0])]=(L[1],S,P,X,bk)
    LQ=[json.loads(l) for l in open(f'{G}list{a}.txt',encoding='utf8')]
    for n,c,q in LQ:
        ALLQ[a,str(n)]=q
        if isinstance(A.get(n),tuple):ALLA[a,str(n)]=A[n]
        elif n not in A:
            z=fam.solve(q)
            if z:ALLA[a,str(n)]=z
    for n,c,q in LQ:
        v=A.get(n) or fam.solve(q)
        if isinstance(v,str):
            r=tuple(v[1:].split('/'));o=ALLA[r];oq=ALLQ[r];X={}
            for i,t in o[3].items():
                for j,z in enumerate(q[1]):
                    if n1(z)==n1(oq[1][i]) and j!=q[2]:X[j]=t
            v=(o[0],o[1],o[2],X,o[4])
        if not v:miss.append((a,n,q[0][:60]));continue
        assert q[2] not in v[3] and all(i<len(q[1]) for i in v[3]),(a,n)
        used['fam' if n not in A else 'hand']+=1;T[key(q)]=make(q,*v[:4],BL[v[4]])
if miss:print('বাকি',len(miss),miss[:20])
c=collections.Counter()
for p in glob.glob(R+'qx/*.json'):
    if 'manifest' in p:continue
    d=json.load(open(p,encoding='utf8'));ch=0
    for x in d.get('docs',[]):
        for q in x.get('pk',[]):
            v=T.get(key(q)) if len(q)>3 and 0<=q[2]<len(q[1]) else None
            if v and q[3]!=v:c['jsol' if '/jsol' in p else 'bank']+=1;q[3]=v;ch=1
    if ch and W:json.dump(d,open(p,'w',encoding='utf8'),ensure_ascii=False,separators=(',',':'))
json.dump({k[0]:v for k,v in T.items()},open('/tmp/maT.json','w'),ensure_ascii=False)
print(len(T),dict(used),dict(c))
