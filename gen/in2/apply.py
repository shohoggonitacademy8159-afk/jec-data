# আমাদের বানানো ৬০২টি আন্তর্জাতিক প্রশ্ন। usage: python3 gen/in2/apply.py  (@n = এই ফোল্ডারের n-এর মূল অংশ, @in = gen/in1-এর n)
import json,glob,re
def parse(g,D):
    for p in sorted(glob.glob(g)):
        for b in re.split(r'^#(?=\d+$)',open(p,encoding='utf8').read(),flags=re.M)[1:]:
            L=[x.strip() for x in b.strip().split('\n') if x.strip()];o={};t=[]
            for x in L[1:]:
                m=re.match(r'([1-5])=(.+)',x)
                if m:o[int(m[1])]=m[2].strip()
                else:
                    assert not o and (not t or x[:2]=='• ' or x[0]=='@' or (x[-1]==':' and len(x)<80)),(p,L[0],x);t.append(x)
            assert int(L[0]) not in D,(p,L[0]);D[int(L[0])]=(t,o)
A={};B={};parse('gen/in1/[a-z].txt',A);parse('gen/in2/[a-z].txt',B)
def body(t,own):
    s=''
    for x in t[1:]:
        if x[0]=='@': s+=body(A[int(x[2:])][0],0) if x[1]=='i' else body((B if own else A)[int(x[1:])][0],own)
        else: s+=('\n\n' if x[:2]!='• ' else '\n')+x
    return s
F={};c=0
for l in open('gen/in2/list.txt',encoding='utf8'):
    n,f,i,k,q0=json.loads(l)
    if n not in B: continue
    if f not in F:F[f]=json.load(open(f,encoding='utf8'))
    q=[d for d in F[f]['docs'] if d['id']==i][0]['pk'][k];assert q[:3]==q0[:3],n
    t,o=B[n];assert set(o)==set(range(1,len(q[1])+1))-{q[2]+1},(n,q[2]+1,sorted(o))
    q[3]=f"✅ {q[1][q[2]]}: {t[0]}{body(t,1)}\n\n"+'\n'.join(f"❌ {q[1][a-1]}: {o[a]}" for a in sorted(o));c+=1
for f in F: json.dump(F[f],open(f,'w',encoding='utf8'),ensure_ascii=False,separators=(',',':'))
print('done',c,'left',sum(1 for _ in open('gen/in2/list.txt'))-c)
