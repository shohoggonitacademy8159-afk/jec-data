#!/usr/bin/env python3
"""প্রত্যয়ের ব্যাখ্যা: w5.txt (শব্দ|অর্থ) + পুরোনো ব্যাখ্যার প্রকৃতি-প্রত্যয় → e5auto.txt; বাকি e5man.txt।"""
import json,re,os
D=os.path.dirname(os.path.abspath(__file__))
L=json.load(open(D+'/q5.json',encoding='utf-8'));M=dict(l.rstrip('\n').split('|') for l in open(D+'/w5.txt',encoding='utf-8') if '|' in l)
W={}
for z in L:
    s=z[1]+' '+(z[4] or '')
    for w,b,f in re.findall(r"([^\s=;:'(]+)'? \(?= ([^\s+=]+)\+([^\s;,।]+?)(?:\)\)|\) |[;।]| \(|$)",s+' '):
        if 'ইন্' in f: f='ঈ (ইন্)'
        f=f.rstrip(')') if 'ইন্' not in f else f
        if w in M: W.setdefault(w,set()).add((b,f))
for i,z in enumerate(L):
    for y in z[2]: pass
bad={w:v for w,v in W.items() if len(v)!=1}
if bad: print('দ্বিমত',bad)
KR={}
for z in L:
    e=z[4] or ''
    for w,t in re.findall(r"([^\s=;:]+) = [^\s=]+?(?:\(ইন্\))? \((কৃৎ|তদ্ধিত)",e): KR.setdefault(w,set()).add(t)
    m=re.match(r"([^\s=]+) = .*এটি (কৃৎ|তদ্ধিত)",e.replace('ব্যাখ্যা: ',''))
    if m: KR.setdefault(m[1],set()).add(m[2])
    m=re.match(r"'([^']+)' \(=",z[1])
    if m: KR.setdefault(m[1],set()).add('কৃৎ' if z[2][z[3]].startswith('কৃৎ') else 'তদ্ধিত')
X={}
for w in M:
    if w not in W or w not in KR or len(KR[w])!=1: print('নেই/দ্বিমত',w,W.get(w),KR.get(w));continue
    b,f=next(iter(W[w]));X[w]=dict(w=w,b=b,f=f,k=next(iter(KR[w])),m=M[w])
W=X
sp=lambda x:f"{'√' if x['k']=='কৃৎ' else ''}{x['b']} + {x['f']}"
def why(x): return f"'{x['b']}' ধাতু, তাই '{x['f']}' কৃৎ প্রত্যয় এবং শব্দটি কৃদন্ত" if x['k']=='কৃৎ' else f"'{x['b']}' শব্দ, ধাতু নয়, তাই '{x['f']}' তদ্ধিত প্রত্যয় এবং শব্দটি তদ্ধিতান্ত"
def same(x):
    o=[y['w']+('' if y['k']==x['k'] else f" ({y['k']})") for y in W.values() if y['f']==x['f'] and y is not x][:3]
    return f" একই প্রত্যয়: {', '.join(o)}।" if o else ''
full=lambda x:f"{x['w']} = {sp(x)}; {why(x)}। অর্থ: {x['m']}।{same(x)}"
brief=lambda x:f"{sp(x)}; {x['k']} প্রত্যয়। অর্থ: {x['m'].split(';')[0]}।"
def suf(f):
    e=[y for y in W.values() if y['f']==f]
    if not e: raise KeyError('প্রত্যয় '+f)
    k={y['k'] for y in e};e=sorted(e,key=lambda y:y['k'])
    e=[next(y for y in e if y['k']==t) for t in sorted(k)] if len(k)>1 else e[:2]
    return ('কৃৎ ও তদ্ধিত দুই রকমেই আছে' if len(k)>1 else f"{next(iter(k))} প্রত্যয়")+'; যেমন '+', '.join(f"{y['w']} ({sp(y)})" for y in e)+'।'
AR={}
for l in """জাত|ঢাকাই|ঢাকা + আই|ঢাকায় জাত বা তৈরি
সংশ্লিষ্ট|গেঁয়ো|গাঁ + উয়া|গাঁয়ের সঙ্গে সম্পর্কিত
আগত|দখিনা|দখিন + আ|দক্ষিণ দিক থেকে আসা (বাতাস)
মালিক|জমিদারি|জমিদার + ই|জমিদারের মালিকানা
উপকরণ|মেটে|মাটি + ইয়া|মাটি দিয়ে তৈরি
বৃহৎ|ডিঙা|ডিঙি + আ|বড় নৌকা; ডিঙি ছোট নৌকা
নিন্দা|জেঠামি|জেঠা + আমি|বয়সের চেয়ে বেশি পাকামি
পেশা|ডাক্তারি|ডাক্তার + ই|ডাক্তারের পেশা
আদর|কানাই|কানু + আই|কানু নামের আদরের রূপ
রোগগ্রস্ত|বেতো|বাত + উয়া|বাত রোগে আক্রান্ত
নৈপুণ্য|নেয়ে|না + ইয়া|নৌকা চালাতে দক্ষ; না অর্থ নৌকা
সদৃশ|বাঘা|বাঘ + আ|বাঘের মতো
অবজ্ঞা|চোরা|চোর + আ|চোরকে তুচ্ছ করে বলা
যুক্ত|টেকো|টাক + উয়া|টাক আছে যার
ভাব|ইতরামি|ইতর + আমি|ইতরের ভাব বা আচরণ""".split('\n'):
    p=l.split('|');AR[p[0]]=p[1:]
O=[];left=[]
def emit(i,t,e,w): O.append(f'@{i} {t}');O.append('='+e);O.extend(f'-{k} => {v}' for k,v in w.items())
for i,(ch,q,o,a,old) in enumerate(L):
    ok=o[a];wr=[y for j,y in enumerate(o) if j!=a];m=re.match(r"'([^']+)'",q);x=W.get(m[1]) if m else None
    try:
        if x and 'কোন প্রত্যয় যুক্ত' in q: assert ok=='-'+x['f'];emit(i,x['k'],full(x),{y:suf(y[1:]) for y in wr})
        elif 'কোন অর্থ প্রকাশ করে' in q:
            g=lambda y:y.replace(' অর্থে','');A=AR[g(ok)];assert f"'{A[0]}'" in q
            emit(i,'তদ্ধিত',f"{A[0]} = {A[1]}; তদ্ধিত প্রত্যয়যোগে '{g(ok)}' অর্থ এসেছে। শব্দের অর্থ: {A[2]}।",{y:f"এই অর্থ পাওয়া যায় {AR[g(y)][0]} ({AR[g(y)][1]}) শব্দে: {AR[g(y)][2].split(';')[0]}।" for y in wr})
        elif x and 'কোন ধরনের প্রত্যয়' in q:
            assert ok==x['k']+' প্রত্যয়';w={}
            for y in wr: w[y]={'উপসর্গ':f"বসে শব্দের আগে, যেমন প্র + গতি = প্রগতি; '{x['f']}' বসেছে পরে।",'শব্দবিভক্তি':'বাক্যে পদের সম্পর্ক বোঝায়, নতুন শব্দ গড়ে না; যেমন কে, র, এ, তে।','কৃৎ প্রত্যয়':f"বসে ধাতুর পরে, যেমন √পঠ্ + অক = পাঠক; '{x['b']}' ধাতু নয়, শব্দ।",'তদ্ধিত প্রত্যয়':f"বসে শব্দের পরে, যেমন ঢাকা + আই = ঢাকাই; '{x['b']}' শব্দ নয়, ধাতু।"}[y]
            emit(i,x['k'],full(x),w)
        elif re.match('কোনটি (কৃদন্ত|তদ্ধিতান্ত) শব্দ',q):
            k='কৃৎ' if 'কোনটি কৃদন্ত' in q else 'তদ্ধিত';assert W[ok]['k']==k and all(W[y]['k']!=k for y in wr)
            emit(i,k,full(W[ok]),{y:brief(W[y]) for y in wr})
        elif 'প্রকৃতি-প্রত্যয়টি সঠিক' in q:
            P={}
            for y in o:
                w,r=y.split(' = ');b,f=r.split('+',1);P[y]=(W[w],b,'ঈ (ইন্)' if 'ইন্' in f else f)
            Z,b,f=P[ok];assert (Z['b'],Z['f'])==(b,f);w={}
            for y in wr:
                Y,b,f=P[y];assert f!=Y['f'] and b==Y['b'];w[y]=f"প্রত্যয়টি '{f}' নয়, '{Y['f']}'। সঠিক: {Y['w']} = {sp(Y)}; {Y['k']} প্রত্যয়।"
            emit(i,Z['k'],full(Z),w)
        elif 'কোন জোড়ার শব্দ দুটি' in q:
            P={y:[W[s.strip()] for s in y.split(',')] for y in o};A,B=P[ok];assert A['f']==B['f'] and all(P[y][0]['f']!=P[y][1]['f'] for y in wr)
            emit(i,A['k'] if A['k']==B['k'] else 'প্রত্যয়',f"{A['w']} = {sp(A)}, {B['w']} = {sp(B)}। দুটিতেই প্রত্যয় '{A['f']}'"+(f"; দুটিই {A['k']} প্রত্যয়।" if A['k']==B['k'] else f"; '{A['w']}' শব্দে তা {A['k']}, '{B['w']}' শব্দে {B['k']} প্রত্যয়।"),{y:f"{P[y][0]['w']} = {sp(P[y][0])}, {P[y][1]['w']} = {sp(P[y][1])}; প্রত্যয় দুটি আলাদা।" for y in wr})
        elif q.startswith('কোন শব্দগুলো কৃৎ'):
            I=dict(re.findall(r'(i{1,3})\. (\S+)',q));T={z for z in I if W[I[z]]['k']=='কৃৎ'};S=lambda y:set(re.findall('i+',y));assert S(ok)==T
            def d(y):
                e=S(y)-T;f=T-S(y);r=[]
                if e: r.append(', '.join(f"{z} নম্বর {I[z]} তদ্ধিতান্ত" for z in sorted(e))+', তাই এখানে থাকবে না')
                if f: r.append(', '.join(f"{z} নম্বর {I[z]}" for z in sorted(f))+' বাদ পড়েছে')
                return '; '.join(r)+'।'
            emit(i,'কৃৎ',' '.join(f"{z}. {I[z]} = {sp(W[I[z]])}; {W[I[z]]['k']} প্রত্যয়।" for z in I),{y:d(y) for y in wr})
        else: left.append(i)
    except (KeyError,AssertionError) as e: left.append(i);print('!!',i,q,o,a,repr(e))
open(D+'/e5auto.txt','w',encoding='utf-8').write('\n'.join(O)+'\n')
print('auto',len(L)-len(left),'left',left)
