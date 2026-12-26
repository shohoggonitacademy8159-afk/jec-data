# আন্তর্জাতিক (gkint): ব্যাংকে বসায়, হুবহু একই প্রশ্ন জব সলিউশনেও। usage: python3 gen/in1/apply.py  (সব *.txt; @n = একই নম্বরের মূল অংশ)
import json,glob,re
D={}
for p in sorted(glob.glob('gen/in1/[a-z].txt')):
    for b in re.split(r'^#(?=\d+$)',open(p,encoding='utf8').read(),flags=re.M)[1:]:
        L=[x.strip() for x in b.strip().split('\n') if x.strip()];o={};t=[]
        for x in L[1:]:
            m=re.match(r'([1-5])=(.+)',x)
            if m:o[int(m[1])]=m[2].strip()
            else:
                assert not o and (not t or x[:2]=='• ' or x[0]=='@' or (x[-1]==':' and len(x)<70)),(L[0],x);t.append(x)
        assert int(L[0]) not in D; D[int(L[0])]=(t,o)
def body(t):
    s=''
    for x in t[1:]: s+=body(D[int(x[1:])][0]) if x[0]=='@' else ('\n\n' if x[:2]!='• ' else '\n')+x
    return s
norm=lambda s:re.sub(r"[\s।?,;:'‘’\"“”()\-–—]+",'',s)
F={f:json.load(open(f,encoding='utf8')) for f in glob.glob('qx/qbj-*.json')+glob.glob('qx/jsol-*.json')}
ch=set();E={}
for l in open('gen/in1/list.txt',encoding='utf8'):
    n,f,i,k,q0=json.loads(l)
    if n not in D: continue
    q=[d for d in F[f]['docs'] if d['id']==i][0]['pk'][k];assert q[:3]==q0[:3],n
    t,o=D[n];assert set(o)==set(range(1,len(q[1])+1))-{q[2]+1},(n,q[2]+1,sorted(o))
    e=f"✅ {q[1][q[2]]}: {t[0]}{body(t)}\n\n"+'\n'.join(f"❌ {q[1][a-1]}: {o[a]}" for a in sorted(o))
    if q[3]!=e:q[3]=e;ch.add(f)
    E[norm(q[0]),frozenset(q[1]),q[1][q[2]]]=(e,q[1])
c=left=0
for f,j in F.items():
    if '/jsol' not in f: continue
    for d in j['docs']:
        for q in d['pk']:
            if len(q)<6 or 'আন্তর্জাতিক' not in q[5] or not isinstance(q[2],int) or not 0<=q[2]<len(q[1]): continue
            e=E.get((norm(q[0]),frozenset(q[1]),q[1][q[2]]))
            if e and q[3]!=e[0]: q[3]=e[0];ch.add(f);c+=1
            left+='❌' not in q[3]
for f in ch: json.dump(F[f],open(f,'w',encoding='utf8'),ensure_ascii=False,separators=(',',':'))
print('bank',len(D),'jsol copied',c,'jsol left',left)
