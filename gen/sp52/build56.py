#!/usr/bin/env python3
"""৫৬টি পরীক্ষার সংস্করণ → qx/sp52b/. আগের ২৮টি (qx/sp52) + নতুন ২৮টি 'পাঁচ বিষয় মিশ্র' (৫০ প্রশ্ন, সব বিষয় মেশানো)। প্রতি পরীক্ষার দিনে (d=0…27) ২টি।
build.py-এর বাছাইয়ের ফাংশনগুলো ব্যবহার করে। প্রকাশের পর আবার চালাবেন না।"""
import os
H=os.path.dirname(os.path.abspath(__file__));s=open(H+'/build.py').read();s=s[:s.index("# মডেল টেস্টের জন্য আগে")].replace("os.path.dirname(os.path.abspath(__file__))+'/../..'","H+'/../..'")
exec(s)
R=random.Random(5202)
def pack(L):
    o=[]
    for q in L:
        op=list(q[3]);ans=op[q[4]];R.shuffle(op);o.append([q[2],op,op.index(ans),q[5]])
    return o
bn=lambda n:str(n).translate(str.maketrans('0123456789','০১২৩৪৫৬৭৮৯'))
for z in B:R.shuffle(B[z])
OLD28=json.load(open('qx/sp52/idx.json'))['x'];KEY={N(q[2])+'|'+N(q[3][q[4]]):(z,q) for z in B for q in B[z]};data=[];hit=0
for x in OLD28:
    D=json.load(open(f"qx/sp52/{x['f']}.json"));data.append(D);EX[0]+=1
    for q in D:
        r=KEY.get(N(q[0])+'|'+N(q[1][q[2]]))
        if r:hit+=1;used.add(id(r[1]));ulist[r[0]].append((tok(q[0]),N(q[1][q[2]]),EX[0]));TP[tpl(q[0])]+=1 if r[0]=='math' else 0
assert hit==2400,hit
NOE=lambda q:q[0]!='নৈতিকতা, মূল্যবোধ ও সুশাসন';HARD=lambda q:NOE(q) and q[1]>=4
mix=[]
for i in range(28):
    EX[0]+=1;TE.clear();qs=[]
    for z,n,hd in(('bl',5,3),('bs',5,3),('eng',7,0),('engl',3,0),('gkbd',10,5),('gkint',10,5),('math',10,0)):
        p=take(z,HARD,hd,1,1) if hd else [];p+=take(z,NOE,n-len(p),0);assert len(p)==n,(i,z,len(p));qs+=p
    R.shuffle(qs);mix.append(pack(qs))
os.makedirs('qx/sp52b',exist_ok=True);idx=[];n=0
def put(e,D,d):
    global n
    n+=1;assert len(D)==e['m'];t=json.dumps(D,ensure_ascii=False,separators=(',',':'));open(f'qx/sp52b/e{n:02d}.json','w').write(t);e.update(f=f'e{n:02d}',h=hashlib.md5(t.encode()).hexdigest()[:8],d=d);idx.append(e)
for d in range(28):
    put(dict(OLD28[d]),data[d],d)
    put({'t':'পাঁচ বিষয় মিশ্র '+bn(d+1),'k':4,'m':50,'min':30,'syll':[{'s':z,'ch':'পুরো সিলেবাস'} for z in('bl','bs','eng','engl','gkbd','gkint','math')]},mix[d],d)
al=[N(q[0])+'|'+N(q[1][q[2]]) for D in data+mix for q in D];assert len(al)==len(set(al))
json.dump({'x':idx},open('qx/sp52b/idx.json','w'),ensure_ascii=False,separators=(',',':'));print(len(idx),len(al))
