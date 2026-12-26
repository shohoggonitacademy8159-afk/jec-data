# জব সলিউশনের আলাদা ৫১টি আন্তর্জাতিক প্রশ্ন। usage: python3 gen/in1/apply_left.py
import json,glob,re
def parse(p):
    D={}
    for b in re.split(r'^#(?=\d+$)',open(p,encoding='utf8').read(),flags=re.M)[1:]:
        L=[x.strip() for x in b.strip().split('\n') if x.strip()];o={};t=[]
        for x in L[1:]:
            m=re.match(r'([1-5])=(.+)',x)
            if m:o[int(m[1])]=m[2].strip()
            else:
                assert not o and (not t or x[:2]=='• ' or x[0] in '@=' or (x[-1]==':' and len(x)<80)),(L[0],x);t.append(x)
        D[int(L[0])]=(t,o)
    return D
D={}
for p in sorted(glob.glob('gen/in1/[a-z].txt')): D.update(parse(p))
def body(t):
    s=''
    for x in t[1:]: s+=body(D[int(x[1:])][0]) if x[0]=='@' else ('\n\n' if x[:2]!='• ' else '\n')+x
    return s
Q={}
for l in open('gen/in1/list.txt',encoding='utf8'):
    n,f,i,k,q=json.loads(l);Q[n]=q
J=json.load(open('gen/in1/left.json',encoding='utf8'));L=parse('gen/in1/left.txt');F={}
assert sorted(L)==list(range(len(J)))
for n,(f,i,k,q0) in enumerate(J):
    if f not in F:F[f]=json.load(open(f,encoding='utf8'))
    q=[d for d in F[f]['docs'] if d['id']==i][0]['pk'][k];assert q[:3]==q0[:3],n
    t,o=L[n];o=dict(o)
    if t[0][0]=='=':
        r=int(t[0][1:]);t,ro=D[r]
        for a,v in ro.items():
            x=Q[r][1][a-1]
            if x in q[1] and q[1].index(x)+1 not in o:o[q[1].index(x)+1]=v
    assert set(o)==set(range(1,len(q[1])+1))-{q[2]+1},(n,q[2]+1,sorted(o))
    q[3]=f"✅ {q[1][q[2]]}: {t[0]}{body(t)}\n\n"+'\n'.join(f"❌ {q[1][a-1]}: {o[a]}" for a in sorted(o))
for f in F: json.dump(F[f],open(f,'w',encoding='utf8'),ensure_ascii=False,separators=(',',':'))
print('left done',len(J))
