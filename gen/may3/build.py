#!/usr/bin/env python3
"""মে ২০২৬ ধাপ ৩ জব সলিউশন: n*.txt → qx/jsol-may3-4.json, jsol-may3-5.json (৫ অপশন), qbj-may3-4.json (মূল ব্যাংক)।
সারি: বিষয়|টপিক|প্রশ্ন|অপশন…|সঠিক নম্বর|ব্যাখ্যা; শুরুতে ! থাকলে উত্তর নিশ্চিত নয়, শুধু জব সলিউশনে থাকে।
build_qbj.py চালাবেন না: সেটি qbj-4.json-এর ব্যাখ্যা মুছে দেয়।"""
import json,re,glob,collections,difflib,ast,sys
B='../../qx/';SJ={'I':'ইংরেজি','B':'বাংলা','M':'গণিত','BD':'বাংলাদেশ বিষয়াবলি','IN':'আন্তর্জাতিক বিষয়াবলি','S':'সাধারণ বিজ্ঞান','IT':'কম্পিউটার ও তথ্যপ্রযুক্তি','MS':'মানসিক দক্ষতা','E':'নৈতিকতা, মূল্যবোধ ও সুশাসন'}
src=open('../../build_qbj.py',encoding='utf-8').read();ns={'re':re};exec(src[src.index('def has('):src.index('def guess(')],ns);mp0=ns['mp']
def mp(s,t):
    if s.startswith('নৈতিকতা'):return('gkbd','নৈতিকতা, মূল্যবোধ ও সুশাসন')
    m=mp0(s,t)
    if s=='মানসিক দক্ষতা':
        if 'কোডিং' in t:return('men','কোডিং-ডিকোডিং')
        if 'র‍্যাংক' in t:return('men','বয়স ও র‍্যাংক')
    if s=='গণিত':
        if 'সেট' in t:return('math','সেট')
        if any(k in t for k in('সূচক','লগারিদম')):return('math','বীজগণিত')
    if s=='বাংলা':
        for k,c in(('প্রত্যয়','প্রত্যয়'),('বাচ্য','বাচ্য'),('বিরামচিহ্ন','বিরামচিহ্ন'),('শব্দদ্বিত্ব','শব্দদ্বিত্ব'),('সংখ্যাবাচক','সংখ্যাবাচক শব্দ'),('নারীবাচক','নরবাচক ও নারীবাচক শব্দ'),('বাগর্থ','বাগর্থ')):
            if t.startswith(k) or k in t.split(':')[0]:return('bl',c)
    if s=='ইংরেজি':
        for k,c in(('Conditional','Conditionals'),('Gerund','Infinitive and Gerund'),('Infinitive','Infinitive and Gerund'),('Modal','Modals'),('Degree','Adjective'),('Sentence','Sentence'),('Clause','Sentence')):
            if t.startswith(k):return('eng',c)
    return m
docs=[];bad=[]
# এই ৩টি পরীক্ষা আগে থেকেই ছিল: পুরোনো নামে শুধু বাদ পড়া প্রশ্ন যোগ হয়
OLD={'bank9-so':'সমন্বিত ৯টি ব্যাংক'}
oldj=[x for f in glob.glob(B+'jsol*.json') if 'jsol-may3' not in f for x in json.load(open(f,encoding='utf-8'))['docs']]
def rows(f,stop=False):
    o=[]
    for n,l in enumerate(open(f,encoding='utf-8'),1):
        l=l.rstrip('\n')
        if l.startswith('#TECH') and stop:break
        if not l.strip() or l[0] in'@#':continue
        if l.startswith('=include '):o+=rows(l.split()[1],True);continue
        fl=l[0]=='!';a=[x.strip() for x in l.lstrip('!').split('|')]
        # P(B|A)-এর মতো ভেতরের দাগ
        if 'P(B|A)' in l:a=[x.strip().replace('¤','|') for x in l.replace('P(B|A)','P(B¤A)').split('|')]
        try:
            ans=int(a[-2])-1;op=a[3:-2];assert len(op) in(4,5) and 0<=ans<len(op) and len(set(op))==len(op) and a[-1] and a[2]
        except Exception as e:bad.append((f,n,l[:120]));continue
        s=SJ.get(a[0],a[0]);o.append((fl,s,a[1],[a[2],op,ans,a[-1],"",s,a[1]]))
    return o
bank={}
N=lambda t:re.sub(r"[\s'\"‘’“”.,;:?!()।\-–—]+",'',t).lower()
def seen_load():
    for f in glob.glob(B+'*.json'):
        if any(k in f for k in('manifest','jsol','qbj-may3')):continue
        for x in json.load(open(f,encoding='utf-8'))['docs']:
            for q in x.get('pk',[]):bank.setdefault((x['s'],N(q[1][q[2]])),[]).append(N(q[0]))
    try:
        for d in json.load(open('/tmp/live.json')):
            for q in d['pk']:
                if d['s']!='jsol':bank.setdefault((d['s'],N(q[1][q[2]])),[]).append(N(q[0]))
    except OSError:print('live.json নেই')
DG=lambda t:re.findall(r'\d+',t.translate(str.maketrans('০১২৩৪৫৬৭৮৯','0123456789')))
R_=lambda a,b:difflib.SequenceMatcher(None,a,b).ratio()
def isdup(sj,n,an):
    for b in bank.get((sj,an),()):
        if n==b or (DG(n)==DG(b) and R_(n,b)>=.86):return True
    for b,ba in list(byq.get(sj,{}).get(n[:6],[]))+list(byq.get(sj,{}).get('~'+n[-6:],[])):
        if DG(n)==DG(b) and R_(n,b)>=.93 and (an in ba or ba in an or R_(an,ba)>=.6):return True
    return False
byq={}
def addq(sj,n,an):
    x=byq.setdefault(sj,{});x.setdefault(n[:6],[]).append((n,an));x.setdefault('~'+n[-6:],[]).append((n,an))
seen_load()
for (sj,an),v in bank.items():
    for n in v:addq(sj,n,an)
out=collections.defaultdict(list);dup=0;fl=0;tot=0;allt={};noq=collections.Counter()
for f in sorted(glob.glob('n[0-9]*.txt')):
    h=open(f,encoding='utf-8').readline().strip()[1:].split('|');R=rows(f);name=f"{h[1]} – {h[2]} ({'২০২৬' if h[3].startswith('2026') else '২০২৫'})";org=h[1];post=h[2];J=R
    if h[0] in OLD:
        od=[x for x in oldj if x['ch'].startswith(OLD[h[0]])];assert len({x['ch'] for x in od})==1,h[0]
        assert od[0]['date']==h[3],(od[0]['date'],h[3]);name=od[0]['ch'];org=od[0].get('org',org);post=od[0].get('post',post)
        K=lambda q:N(q[0])+N(''.join(sorted(q[1])));ok=[K(q) for x in od for q in x['pk']]
        for r in R:
            if max(difflib.SequenceMatcher(None,K(r[3]),o).ratio() for o in ok)>=.68:print('   বাদ:',r[3][0][:70])
        J=[r for r in R if max(difflib.SequenceMatcher(None,K(r[3]),o).ratio() for o in ok)<.68];print('   আগের',len(ok),'+ নতুন',len(J))
    k4=[r[3] for r in J if len(r[3][1])==4];k5=[r[3] for r in J if len(r[3][1])==5]
    for pk,t in((k4,'a'),(k5,'b')):
        for i in range(0,len(pk),200):docs.append((t,{"id":f"jsol-may3-{h[0]}-{i//200+1}-{t}","s":"jsol","ch":name,"lv":3,"packer":0,"date":h[3],"org":org,"post":post,"pk":pk[i:i+200]}))
    print(h[0],len(R),'অনিশ্চিত',sum(r[0] for r in R));tot+=len(J)
    for x,s,t,q in R:
        if x:fl+=1;continue
        m=mp(s,t)
        if not m:noq[s]+=1;continue
        k=(m[0],N(q[1][q[2]]));n=N(q[0])
        if isdup(k[0],n,k[1]):dup+=1;continue
        bank.setdefault(k,[]).append(n);addq(k[0],n,k[1]);op,a=q[1],q[2]
        if len(op)==5:
            j=max(i for i in range(5) if i!=a);op=op[:j]+op[j+1:];a-=j<a
        out[m].append([q[0],op,a,q[3]])
if bad:print('ভুল সারি',bad);sys.exit(1)
W=lambda f,d:json.dump({"docs":d},open(B+f,'w',encoding='utf-8'),ensure_ascii=False,separators=(',',':'))
W('jsol-may3-4.json',[d for t,d in docs if t=='a']);W('jsol-may3-5.json',[d for t,d in docs if t=='b'])
bd=[];n=0
for(s,c),L in sorted(out.items()):
    for i in range(0,len(L),200):n+=1;bd.append({"id":f"qbj-may3-{s}-{n}","s":s,"ch":c,"lv":3,"packer":0,"pk":L[i:i+200]})
W('qbj-may3-4.json',bd);print('জব সলিউশন',tot,'ব্যাংক',sum(len(d['pk']) for d in bd),'আগেই ছিল',dup,'অনিশ্চিত',fl,'কারিগরি',dict(noq));print({k:len(v) for k,v in out.items()})
