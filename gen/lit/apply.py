# ইংরেজি সাহিত্যের আগের ১৪০টি (ব্যাংক) + জব সলিউশনের একই প্রশ্ন ও আলাদা ৪টি
import json,re,glob
R='/home/claude/jec-data/';G=R+'gen/lit/'
def bl(p,pre=''):
    D={};k=0
    for l in open(p,encoding='utf8'):
        l=l.strip()
        if l[:2]=='%%':k=pre+l[2:];assert k not in D;D[k]=[]
        elif l:D[k].append(l)
    return D
AG=bl(R+'gen/age/b.txt');B={**bl(G+'b.txt'),**{'+'+k:v for k,v in AG.items()}};B.setdefault('MET',AG['MET'])
n1=lambda t:re.sub(r'\s+','',t.replace('.','')).lower()
W={}
for l in open(G+'w.txt',encoding='utf8'):
    if '|' in l:a,b=l.strip().split('|',1);W[n1(a)]=b
A={}
for b in re.split(r'^#(?=\d+$)',open(G+'a.txt',encoding='utf8').read(),flags=re.M)[1:]:
    L=[x.strip() for x in b.strip().split('\n') if x.strip()];assert L[2][0]=='@',L
    A[int(L[0])]=(L[1],L[2][1:].split(),dict(x.split('=',1) for x in L[3:]))
def full(n,q):
    f,bs,o=A[n];used=set();s=[]
    for i,a in enumerate(q[1]):
        if i==q[2]:continue
        if a in o:t=o[a];used.add(a)
        else:
            assert n1(a) in W,(n,a);t=W[n1(a)]
        s.append(f'❌ {a}: {t}')
    assert used==set(o),(n,set(o)-used)
    return f"✅ {q[1][q[2]]}: {f}\n\n"+'\n\n'.join('\n'.join(B[b]) for b in bs)+'\n\n'+'\n'.join(s)
L=[json.loads(l) for l in open(G+'list.txt',encoding='utf8')]
X=[(140,'jsol-jan3-4','jsol-jan3-bank6-cash-1-a',32),(141,'jsol-jan4-4','jsol-jan4-bcs50-1-a',62),(142,'jsol-jan4-4','jsol-jan4-rail-te-1-a',42),(143,'jsol-may2-4','jsol-may2-rail-guard2-1-a',47)]
F={f:json.load(open(f,encoding='utf8')) for f in glob.glob(R+'qx/*.json') if 'manifest' not in f}
bank=sol=0;T={};ch=set()
def doc(f,i):return [d for d in F[R+'qx/'+f+'.json' if '/' not in f else R+f]['docs'] if d['id']==i][0]
for n,f,i,k,q0 in L:
    q=doc(f,i)['pk'][k];assert q[:3]==q0[:3];q[3]=full(n,q);bank+=1;ch.add(R+f);T[re.sub(r'\s+',' ',q[0]).strip()]=n
for n,f,i,k in X:
    q=doc(f,i)['pk'][k];q[3]=full(n,q);sol+=1;ch.add(R+'qx/'+f+'.json')
for f,d in F.items():
    if '/jsol' not in f:continue
    for x in d['docs']:
        for q in x.get('pk',[]):
            n=T.get(re.sub(r'\s+',' ',q[0]).strip())
            if n is not None:
                q0=L[n][4]
                if {n1(a) for a in q[1]}=={n1(a) for a in q0[1]} and n1(q[1][q[2]])==n1(q0[1][q0[2]]):q[3]=full(n,q);sol+=1;ch.add(f)
                else:print('আলাদা অপশন',n,q[0][:50],q[1])
for f in ch:json.dump(F[f],open(f,'w',encoding='utf8'),ensure_ascii=False,separators=(',',':'))
print('bank',bank,'jsol',sol,'unused',set(bl(G+'b.txt'))-{b for a in A.values() for b in a[1]})
