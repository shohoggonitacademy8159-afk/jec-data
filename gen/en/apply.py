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
def ld(f,n):
    D={}
    for l in open(G+f,encoding='utf8'):
        if '|' in l:x=l.strip().split('|');assert len(x)==n,x;D.setdefault(x[0].lower(),x[1:])
    return D
H=ld('h.txt',6);M=ld('m.txt',2);cap=lambda w:w[0].upper()+w[1:]
def wbody(w):
    m,s,a,x,o=H[w];L=[cap(w)+':','• অর্থ: '+m,'• সমার্থক: '+s]
    if a!='–':L.append('• বিপরীত: '+a)
    return L+['• বাক্য: '+x,'• '+o]
def sp(t):return [n1(x).lower() for x in t.split(',')]
def auto(n,t,q,w):
    m,s,a,x,o=H[w];an=t=='Antonym' or bool(re.search(r'antonym|opposite',q[0],re.I));r=n1(q[1][q[2]]).lower()
    if an:
        assert r in M,(n,r);f=f"{M[r][0]}; {cap(w)} ({m})-এর বিপরীত।"
    else:f=f"{cap(w)} শব্দের সমার্থক; অর্থ {m}।"
    W={}
    for i,y in enumerate(q[1]):
        if i==q[2]:continue
        y=n1(y).lower();assert y in M,(n,y);e=M[y][0]
        if an and y in sp(s):e+='; এটি সমার্থক শব্দ'
        if not an and y in sp(a):e+='; এটি বিপরীত শব্দ'
        W[n1(q[1][i])]=e+'।'
    return f,'\n'.join(wbody(w)),W
S=ld('s.txt',4);CC=ld('c.txt',2)
import difflib
def dif(w,c):
    w=w.lower().rstrip('.');c=c.lower();L=[]
    for op,i,j,k,l in difflib.SequenceMatcher(None,c,w,autojunk=False).get_opcodes():
        if op=='replace':L.append(f'{c[i:j]}-এর জায়গায় {w[k:l]}')
        elif op=='delete':L.append((f'একটি {c[i:j]} কম' if j-i==1 and (c[i-1:i]==c[i:j] or c[j:j+1]==c[i:j]) else f'{c[i:j]} বাদ গেছে'))
        elif op=='insert':L.append(f'বাড়তি {w[k:l]}')
    return ', '.join(L) if len(L)<3 else 'শুদ্ধ বানানের সঙ্গে '+str(len(L)).translate(str.maketrans('0123456789','০১২৩৪৫৬৭৮৯'))+' জায়গায় অমিল'
def spell(n,q):
    r=n1(q[1][q[2]]).lower().rstrip('.');assert r in S,(n,r);m,tr,b=S[r];W={}
    for i,y in enumerate(q[1]):
        if i==q[2]:continue
        z=n1(y).lower().rstrip('.')
        if z in CC:W[n1(y)]=f'শুদ্ধ {CC[z][0]}; {dif(z,CC[z][0])}।'
        elif z==r:W[n1(y)]='শেষে বাড়তি ফুলস্টপ; বানান একই।'
        else:W[n1(y)]=f'ভুল বানান; {dif(z,r)}।'
    global ub;ub|=set(b.split())
    return f'{m}; মনে রাখুন {tr}।','\n\n'.join('\n'.join(B[k]) for k in b.split()),W
T={};ub=set()
for a in sys.argv[1:]:
    A={}
    for b in re.split(r'^#(?=\d+$)',open(f'{G}a{a}.txt',encoding='utf8').read(),flags=re.M)[1:]:
        L=[x.strip() for x in b.strip().split('\n') if x.strip()];
        if L[1][0]=='=':A[int(L[0])]=L[1][1:];continue
        assert L[2][0]=='@',L
        ph=[x[1:] for x in L[3:] if x[0]=='~'];A[int(L[0])]=(L[1],L[2][1:].split(),ph[0] if ph else None,dict(x.split('=',1) for x in L[3:] if x[0]!='~'))
    for l in open(f'{G}list{a}.txt',encoding='utf8'):
        n,t,q=json.loads(l)
        if n not in A and t=='Spelling':T[key(q)]=spell(n,q);continue
        if n not in A:
            c=[w for w in H if re.search(r'\b'+w+r'\b',n1(q[0]).lower())]
            if n==47:c=['tedious']
            if t not in('Synonym','Antonym') or len(c)!=1:print('নেই',a,n,c);continue
            A[n]=c[0]
        if isinstance(A[n],str):T[key(q)]=auto(n,t,q,A[n]);continue
        f,bs,ph,o=A[n];tx={n1(x) for x in q[1]};o={(n1(q[1][int(k)-1]) if re.fullmatch('[1-5]',k) and k not in tx else k):v for k,v in o.items()};O={n1(k):v for k,v in o.items()};assert set(O)<={n1(x) for i,x in enumerate(q[1]) if i!=q[2]},(a,n,set(O)-{n1(x) for x in q[1]})
        W={}
        for i,x in enumerate(q[1]):
            if i==q[2]:continue
            x=n1(x)
            if x in O:W[x]=O[x]
            elif not ph and x.lower() in M:W[x]=M[x.lower()][0]+'।'
            else:
                assert ph and x in P,(a,n,x);W[x]=f"{ph.replace('_',x)} হয় না; {x} বসে {P[x]}-এ।"
        ub|=set(bs);T[key(q)]=(f,'\n\n'.join('\n'.join(wbody(b[2:]) if b[:2]=='W:' else B[b]) for b in bs),W)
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
