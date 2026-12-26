# জব সলিউশনের একক প্রশ্নে ব্যাখ্যা; @n = আগের ব্যাখ্যার মূল অংশ, @sN = এই ফাইলের N নম্বর
import re,json,sys
sys.path.insert(0,'/tmp')
import par
old={}
for x in 'cdefgh': old.update(par.parse(f'gen/bd9/{x}.txt'))
T={}
for b in re.split(r'^#(?=\d+$)',open('gen/bd9/js.txt',encoding='utf8').read(),flags=re.M)[1:]:
    L=[x.strip() for x in b.strip().split('\n') if x.strip()];o={};t=[]
    for x in L[1:]:
        m=re.match(r'([1-5])=(.+)',x)
        if m:o[int(m[1])]=m[2]
        else:
            assert not o,(L[0],x);t.append(x)
    T[int(L[0])]=(t,o)
def body(t,d=0):
    out=[]
    for i,x in enumerate(t):
        if x[0]=='@':
            if x[1]=='s': out.append('\n'+body(T[int(x[2:])][0][1:],1).lstrip('\n'))
            else: out.append('\n'+old[int(x[1:])][0].split('\n',1)[1].lstrip('\n'))
        else:
            assert i==0 or d or x[:2]=='• ' or x[-1]==':',x
            out.append(('\n' if (i or d) and x[-1]==':' and x[:2]!='• ' else '')+x)
    return '\n'.join(out)
J=json.load(open('/tmp/js68.json'));F={}
assert set(T)==set(range(len(J)))
for n,f,i,k,q0 in J:
    F.setdefault(f,json.load(open(f,encoding='utf8')))
    q=[d for d in F[f]['docs'] if d['id']==i][0]['pk'][k];assert q[0]==q0
    t,o=T[n];assert set(o)==set(range(1,len(q[1])+1))-{q[2]+1},(n,q[1],q[2],o)
    q[3]=f"✅ {q[1][q[2]]}: {body(t)}\n\n"+'\n'.join(f"❌ {q[1][a-1]}: {o[a]}" for a in sorted(o))
    assert '\n\n\n' not in q[3],n
for f,j in F.items(): json.dump(j,open(f,'w',encoding='utf8'),ensure_ascii=False,separators=(',',':'))
print('ok',len(J),len(F))
