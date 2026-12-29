#!/usr/bin/env python3
"""৫২তম বিশেষ বিসিএস: ৫৬টি পরীক্ষা, কঠিন প্রশ্ন আগে (build56.py-এর বদলে) → qx/sp52b/. প্রকাশের পর আবার চালাবেন না।
প্রতি বিষয়ে কঠিনতার নম্বর (score) দিয়ে সাজিয়ে উপরের অংশ থেকে বাছাই; সহজগুলো শেষ উপায়।"""
import os,sys
H=os.path.dirname(os.path.abspath(__file__));s=open(H+'/build.py').read();s=s[:s.index("# মডেল টেস্টের জন্য আগে")].replace("os.path.dirname(os.path.abspath(__file__))+'/../..'","H+'/../..'").replace("B[s].append((","LVL[k]=(x.get('lv') or 3,f);B[s].append((").replace("seen={}","seen={};LVL={}",1)
s=s.replace("P.sort(key=lambda q:-(q[1]>=4) if lvs or s in('math','eng') else 0)","P.sort(key=lambda q:0 if id(q) in TOP else 100-SC[id(q)])")
def rr(x,y):
    global s
    assert s.count(x)==1,x;s=s.replace(x,y)
# ব্যাকরণ ও ইংরেজিতে প্রশ্নের লেখা এক হলেও অপশন আলাদা হলে আলাদা প্রশ্ন; এক পরীক্ষায় একই ধাঁচ সর্বোচ্চ ২টি
rr("    a=N(q[3][q[4]]);w=tok(q[2])\n","    a=N(q[3][q[4]]);w=TK(s,q)\n    if s in('bl','eng') and TC[tpl(q[2])]>=2:return 1\n")
rr("ulist[s].append((tok(q[2]),","TC[tpl(q[2])]+=1;ulist[s].append((TK(s,q),")
rr("def nxt():EX[0]+=1;TE.clear()","def nxt():EX[0]+=1;TE.clear();TC.clear()")
TC=__import__('collections').Counter()
def TK(z,q):return tok(q[2]+(' '+' '.join(q[3]) if z in('bl','eng') else ''))
exec(s)
R.seed(5203);bn=lambda n:str(n).translate(str.maketrans('0123456789','০১২৩৪৫৬৭৮৯'))
X=lambda p,t:1 if re.search(p,t,re.I) else 0
def score(z,q):
    c,_,t,o,a,e=q;lv,f=LVL[N(t)+'|'+N(o[a])];L=len(t);ol=sum(map(len,o))/4;v=0
    neg=X(r'নয়|ভুল|অশুদ্ধ|নেই|ব্যতিক্রম|\bNOT\b|incorrect|except|odd',t);v+=1.2*neg
    v+=1.0*X(r'ক্রম|জোড়|কোন তিন|কোন দুটি|কোন দুই|বিবৃতি|যথাক্রমে|sequence|pair|chronolog|matched|কোন কোন',t)
    if z=='math':
        nums=len(re.findall(r'[০-৯0-9]+(?:[./][০-৯0-9]+)?',t));v+=min(nums,6)*.35+min(L,220)/70
        v+=(lv>=4)*1.5+1.3*X(r'চক্রবৃদ্ধি|compound|উভয়|ছক্কা|বিন্যাস|সম্ভাবনা|probab|একত্রে|একসঙ্গে|together|আসল|log|√|sin|cos|tan|স্পর্শক|বৃত্তস্থ|সমাবেশ|কত উপায়ে|মিশ্রণ|স্রোত|ট্রেন|train|pipe|নল|অবশিষ্ট|remainder|বৃদ্ধি.*হ্রাস|কমা.*বাড়|ধারা|নলচোঙ|কোণক|গোলক|বর্গমূল|x\s*[+−-]\s*1/x|a\s*\+\s*b',t)
        v-=1.5*(L<32)+1.2*X(r'কাকে বলে|কত ডিগ্রি\?|সমষ্টি কত ডিগ্রি|মৌলিক সংখ্যা কোনটি|বাহু কয়টি|কর্ণ কয়টি',t)
    elif z=='eng':
        v+=min(ol,60)/16+min(L,160)/90+1.2*X(r'correct sentence|correctly|which sentence|error|Choose the correct sen|passive|indirect|narration|transform|synonym|antonym|means|idiom|phrase|substitut',t)
        v+=.8*X(r'had |were to|lest|hardly|scarcely|no sooner|would have|as if|neither|unless|averse|conform|abstain|desist|acquit',t)
        w=re.findall(r"[A-Za-z]{4,}",' '.join(o));v+=min(max(map(len,w),default=0),14)/8
        v-=1.6*X(r'gender|plural|masculine|feminine|stands for|kind of noun|is an? \.*-*$|which is a noun|full meaning|abbreviat|vowel',t)
    elif z=='engl':v+={1:0,2:1.2,3:1.4,4:3}[lv]+.6*X(r'published in|appeared|coined|satire|first|dedicated|character',t)-.8*X(r'who wrote|written by|author of|was born',t)+min(L,120)/120
    elif z in('bl','bs'):
        v+=(lv>=4)*3+min(L,130)/90+min(ol,40)/40-1.0*X(r'রচয়িতা কে|লেখক কে|কার রচনা|কার লেখা|রচনা কার|কবি কে|উপাধি কী|সমার্থক শব্দ কোনটি|বিপরীত শব্দ কোনটি',t)
        v-=.6*('qbj' in f and lv<4)
    else:
        v+=(lv>=4)*1.8+min(L,140)/80+min(ol,45)/45+.8*X(r'অনুচ্ছেদ|কত সালে|কত তারিখে|কোন আইন|কোন চুক্তি|প্রথম কোন|কততম|সংশোধনী|প্রতিবেদন|সনদ|ধারা|তফসিল|প্রটোকল|কনভেনশন|সেক্টর|কার আমলে|কোন কমিশন|লক্ষ্য|সূচক',t)
        v-=1.5*X(r'রাজধানী কোনটি|রাজধানীর নাম|মুদ্রার নাম|মুদ্রা কী|জাতীয় (ফুল|ফল|পাখি|পশু|কবি|সংগীত)|দীর্ঘতম নদী|বৃহত্তম (জেলা|মহাদেশ|মহাসাগর)|ক্ষুদ্রতম (জেলা|দেশ)|সদর দপ্তর কোথায়|সংক্ষিপ্ত নাম|কোথায় অবস্থিত',t)
        v-=.7*(L<34)
    return v
SC={};TOP=set();NEED={'bl':383,'bs':377,'eng':522,'engl':240,'gkbd':760,'gkint':760,'math':760};MOR=lambda q:q[0]!='নৈতিকতা, মূল্যবোধ ও সুশাসন'
for z in B:
    for q in B[z]:SC[id(q)]=score(z,q)
    P=sorted([q for q in B[z] if MOR(q)],key=lambda q:-SC[id(q)]);TOP|={id(q) for q in P[:int(NEED[z]*(1.12 if z in('gkbd','gkint') else 1.25))]};R.shuffle(B[z])
def pack(L):
    o=[]
    for q in L:
        op=list(q[3]);ans=op[q[4]];R.shuffle(op);o.append([q[2],op,op.index(ans),q[5]])
    return o
CYC=['bed','imb','edi','mbe','dim'];BNM={'b':'বাংলা','e':'ইংরেজি','d':'বাংলাদেশ','i':'আন্তর্জাতিক','m':'গণিত'}
KEEP={('b',17):(9,8),('b',16):(8,8),('e',17):(12,5),('e',16):(11,5)}
cnt=collections.Counter();A=[];ALL=[];na=0
def rec(L,z):ALL.extend((z,id(q)) for q in L);return L
for cy in range(3):
    done=[]
    for c in CYC:
        qs=[];sy=[]
        for i,k in enumerate(c):
            w=16 if i==2-na%3 else 17;pt=T[k][cnt[k]];ns=KEEP.get((k,w),(w,))
            for (z,fn,_,lab),n in zip(pt,ns):
                p=rec(take(z,fn,n,1),z);R.shuffle(p);qs+=p;sy+=[{'s':z,'ch':y} for y in lab];done.append((k,z,fn))
            cnt[k]+=1
        na+=1;A.append(({'t':'মিশ্র পরীক্ষা '+bn(na)+': '+' + '.join(BNM[k] for k in c),'k':1,'m':50,'min':30,'syll':sy},pack(qs)));nxt()
    qs=[]
    for k in 'bedim':
        g=collections.OrderedDict()
        for kk,z,fn in done:
            if kk==k:g.setdefault(z,[]).append(fn)
        need={'b':{'bl':5,'bs':5},'e':{'eng':7,'engl':3}}.get(k)
        for z,F in g.items():
            n=need[z] if need else 10;p=[]
            for i,fn in enumerate(F):p+=take(z,fn,n//len(F)+(i<n%len(F)),1,1)
            for fn in F[::-1]:
                if len(p)<n:p+=take(z,fn,n-len(p),1,1)
            if len(p)<n:SHORT.append(1);print('রিভিশন কম',z)
            rec(p,z);R.shuffle(p);qs+=p
    A.append(({'t':'রিভিশন টেস্ট '+bn(cy+1)+': পাঁচ বিষয়','k':2,'m':50,'min':30,'syll':[{'s':z,'ch':'আগের দুই সপ্তাহের সিলেবাস'} for z in('bl','eng','gkbd','gkint','math')]},pack(qs)));nxt()
SU=[{'s':z,'ch':'পুরো সিলেবাস'} for z in('bl','bs','eng','engl','gkbd','gkint','math')]
for i in range(10):
    qs=[]
    for z,n in(('bl',15),('bs',15),('eng',20),('engl',10),('gkbd',30),('gkint',30),('math',30)):
        p=rec(take(z,MOR,n,1),z);R.shuffle(p);qs+=p
    A.append(({'t':'ফুল মডেল টেস্ট '+bn(i+1),'k':3,'m':150,'min':90,'syll':SU},pack(qs)));nxt()
M=[]
for i in range(28):
    qs=[]
    for z,n in(('bl',5),('bs',5),('eng',7),('engl',3),('gkbd',10),('gkint',10),('math',10)):qs+=rec(take(z,MOR,n,1),z)
    R.shuffle(qs);M.append(({'t':'পাঁচ বিষয় মিশ্র '+bn(i+1),'k':4,'m':50,'min':30,'syll':SU},pack(qs)));nxt()
for z in NEED:
    U=[i for y,i in ALL if y==z];print(z,'ব্যবহৃত',len(U),'উপরের দলের',sum(i in TOP for i in U),'গড় কঠিনতা %.2f; ব্যাংকের গড় %.2f'%(sum(SC[i] for i in U)/len(U),sum(SC[id(q)] for q in B[z])/len(B[z])))
if SHORT:sys.exit('প্রশ্ন কম পড়েছে')
al=[N(q[0])+'|'+N(q[1][q[2]]) for _,D in A+M for q in D];assert len(al)==len(set(al))==3800
idx=[]
for d in range(28):
    for e,D in(A[d],M[d]):
        assert len(D)==e['m'];t=json.dumps(D,ensure_ascii=False,separators=(',',':'));f=f'e{len(idx)+1:02d}'
        if '-n' not in sys.argv:open(f'qx/sp52b/{f}.json','w').write(t)
        idx.append(dict(e,f=f,h=hashlib.md5(t.encode()).hexdigest()[:8],d=d))
if '-n' not in sys.argv:json.dump({'x':idx},open('qx/sp52b/idx.json','w'),ensure_ascii=False,separators=(',',':'))
print(len(idx),len(al))
import pickle;pickle.dump([[z,q[2],q[3][q[4]],SC[id(q)],id(q) in used] for z in B for q in B[z]],open('/tmp/sc.pkl','wb'))
