#!/usr/bin/env python3
"""৫২তম বিশেষ বিসিএস কোর্স: ব্যাংকের পূর্ণ ব্যাখ্যাসহ প্রশ্ন থেকে ২৮টি পরীক্ষা → qx/sp52/e01…e28.json ও qx/sp52/idx.json
ধাপ ১: ১৮টি (৫টি মিশ্র ৩×২০=৬০, প্রতি ষষ্ঠটি রিভিশন ৫×১৫=৭৫); ধাপ ২: ১০টি ফুল মডেল ৫×৩০=১৫০। কোনো প্রশ্ন দুবার আসে না।
চালান: python3 gen/sp52/build.py  (একবার প্রকাশের পর আবার চালালে চলমান পরীক্ষার প্রশ্ন বদলে যাবে — চালাবেন না)"""
import json,re,random,os,collections,hashlib,sys,unicodedata
os.chdir(os.path.dirname(os.path.abspath(__file__))+'/../..');R=random.Random(5201)
m=json.load(open('qx/manifest.json'));B=collections.defaultdict(list)
def N(s):return re.sub(r'[\W_]+','',unicodedata.normalize('NFC',s).lower())
BAD=re.compile(r'বর্তমান|সর্বশেষ|এ পর্যন্ত|নিচের চিত্র|চিত্রে|\[২০|\[20|এই মুহূর্তে|None of|উপরের কোনোটি|recently|current')
seen={}
for f in m['files']+m['files5']:
    for x in json.load(open('qx/'+f))['docs']:
        s=x['s']
        if s not in('bl','bs','eng','engl','gkbd','gkint','math'):continue
        for q in x['pk']:
            if len(q)<4:continue
            t,o,a,e=q[:4]
            if not(('❌' in e)or('📝' in e))or len(o)!=4 or len({N(z) or z for z in o})!=4 or not 0<=a<4:continue
            cur='সাম্প্রতিক' in x['ch'] or 'নোবেল' in x['ch']
            if BAD.search(t) and not cur:continue
            if any(re.search(r'কোনোটি|কোনটিই|none|সবগুলো|all of',z,re.I) for z in o):continue
            k=N(t)+'|'+N(o[a])
            if k in seen:continue
            seen[k]=1;B[s].append((x['ch'],(4 if f.startswith('qbj') else 3) if s in('math','eng') else int(x.get('lv') or 3),t,o,a,e))
def has(p):
    p=re.compile(p);return lambda q:p.search(q[2]+' '+q[3][q[4]])
def ch(*c):return lambda q:any(q[0]==z or q[0].startswith(z) for z in c)
NAT=ch('বাংলাদেশের জাতীয় বিষয়াবলি');W71=r'১৯৭১|মুক্তিযু|বীরশ্রেষ্ঠ|বীরপ্রতীক|বীরত্ব|সেক্টর|মুজিবনগর|স্বাধীনতার ঘোষণা|আত্মসমর্পণ|গণহত্যা|৭ মার্চ|৭ই মার্চ|অপারেশন|শহীদ|1971'
P47=r'১৯৪[789]|১৯৫\d|১৯৬\d|১৯৭০|ভাষা আন্দোলন|যুক্তফ্রন্ট|ছয় দফা|৬ দফা|আগরতলা|গণঅভ্যুত্থান|পাকিস্তান'
OLD=r'প্রাচীন|পাল |পাল বংশ|সেন |মুঘল|মোগল|সুলতান|সুবাদার|নবাব|ব্রিটিশ|ইংরেজ|বঙ্গভঙ্গ|১[2-8২-৮]\d\d|১৯[০-৩]\d|১৯৪[০-৬]|জনপদ|পুণ্ড্র|সমতট|বখতিয়ার|লর্ড|বিদ্রোহ|আন্দোলন|বিহার|পলাশী|ইবনে বতুতা|মসজিদ|শায়েস্তা'
GEO=r'নদী|দ্বীপ|জেলা|সীমান্ত|পাহাড়|বিল|হাওর|আয়তন|পূর্বনাম|উপজেলা|ছিটমহল|সেতু|বনভূমি|সুন্দরবন|ভূমি|সমুদ্র|অবস্থিত|কর্কটক্রান্তি|দ্রাঘিমা|জলপ্রপাত|বিভাগ|ঋতু|বৃষ্টি'
def nat(p,*no):
    a=has(p);b=[has(z) for z in no];return lambda q:NAT(q) and a(q) and not any(z(q) for z in b)
UN=r'জাতিসংঘ|UN|নিরাপত্তা পরিষদ|ভেটো|মহাসচিব|ইউনিসেফ|ইউনেস্কো|WHO|ILO|FAO|UNESCO|UNICEF|শান্তিরক্ষা|আদালত|বিশ্ব স্বাস্থ্য|আন্তর্জাতিক শ্রম|সাধারণ পরিষদ'
GP=r'প্রণালি|খাল|সাগর|নদী|দ্বীপ|মরুভূমি|পর্বত|হ্রদ|মহাদেশ|জলপ্রপাত|মহাসাগর|উপসাগর|আয়তন|রেখা|strait|river|sea|ocean|island|desert|canal'
# বিষয় → ৯ ভাগ; প্রতি ভাগ [(ভাগের বিষয়, বাছাই, সংখ্যা, সিলেবাসে দেখানো নাম)]
T={'b':[
 [('bl',ch('ধ্বনি','বর্ণ ও যুক্তবর্ণ','ভাষা'),10,['ধ্বনি ও বর্ণ','ভাষা']),('bs',ch('প্রাচীন'),10,['প্রাচীন যুগ: চর্যাপদ'])],
 [('bl',ch('সন্ধি'),10,['সন্ধি']),('bs',ch('মধ্যযুগ: শ্রীকৃষ্ণ','মধ্যযুগ: বৈষ্ণব'),10,['শ্রীকৃষ্ণকীর্তন','বৈষ্ণব পদাবলি'])],
 [('bl',ch('সমাস'),10,['সমাস']),('bs',ch('মধ্যযুগ: মঙ্গল','মধ্যযুগ: আরাকান','মধ্যযুগ: পুঁথি'),10,['মঙ্গলকাব্য','আরাকান রাজসভা ও প্রণয়কাব্য','পুঁথি ও লোকসাহিত্য'])],
 [('bl',ch('উপসর্গ','প্রত্যয়'),10,['উপসর্গ','প্রত্যয়']),('bs',ch('ঈশ্বরচন্দ্র','মাইকেল','দীনবন্ধু'),10,['ঈশ্বরচন্দ্র বিদ্যাসাগর','মাইকেল মধুসূদন দত্ত','দীনবন্ধু মিত্র'])],
 [('bl',ch('শব্দ','শব্দজোড়','শব্দদ্বিত্ব','সংখ্যাবাচক','অভিধান'),10,['শব্দ ও শব্দের উৎস','শব্দজোড় ও শব্দদ্বিত্ব']),('bs',ch('বঙ্কিম','মীর মশাররফ'),10,['বঙ্কিমচন্দ্র চট্টোপাধ্যায়','মীর মশাররফ হোসেন'])],
 [('bl',ch('পদ','কারক','বচন','লিঙ্গ','নরবাচক'),10,['পদ','কারক ও বিভক্তি','বচন, পুরুষ ও লিঙ্গ']),('bs',ch('রবীন্দ্রনাথ','শরৎচন্দ্র'),10,['রবীন্দ্রনাথ ঠাকুর','শরৎচন্দ্র চট্টোপাধ্যায়'])],
 [('bl',ch('বাক্য','বাচ্য','বিরামচিহ্ন','বাগর্থ'),10,['বাক্য ও বাচ্য','বিরামচিহ্ন','বাগর্থ']),('bs',ch('কাজী নজরুল','জসীম','বেগম রোকেয়া','প্রমথ'),10,['কাজী নজরুল ইসলাম','বেগম রোকেয়া','জসীমউদ্‌দীন','প্রমথ চৌধুরী'])],
 [('bl',ch('বাগধারা','এক কথায়','সমার্থক'),10,['বাগধারা','এক কথায় প্রকাশ','সমার্থক ও বিপরীত শব্দ']),('bs',ch('জীবনানন্দ','বিভূতিভূষণ','তারাশঙ্কর','মানিক','বুদ্ধদেব'),10,['জীবনানন্দ দাশ','বিভূতিভূষণ, তারাশঙ্কর ও মানিক'])],
 [('bl',ch('বানান','পরিভাষা','প্রতিশব্দ','প্রয়োগ'),10,['বানান ও প্রয়োগ','পরিভাষা','প্রতিশব্দ']),('bs',ch('ফররুখ','শামসুর','মুনীর','জহির','সুফিয়া','সৈয়দ','আল মাহমুদ','বিখ্যাত'),10,['বাংলাদেশের সাহিত্য','বিখ্যাত উক্তি ও পঙ্‌ক্তি'])]],
'e':[
 [('eng',ch('Parts of speech','Noun'),14,['Parts of speech','Noun']),('engl',ch('যুগ বিভাজন: Old','যুগ বিভাজন: Middle','Geoffrey'),6,['Old ও Middle English'])],
 [('eng',ch('Adjective','Article'),14,['Adjective','Article']),('engl',ch('যুগ বিভাজন: Renaissance','William Shakes'),6,['Renaissance ও Elizabethan'])],
 [('eng',ch('Preposition'),14,['Preposition']),('engl',ch('যুগ বিভাজন: Jacobean','John Donne','Francis'),6,['Jacobean, Caroline ও Commonwealth'])],
 [('eng',ch('Right Form','Subject-Verb'),14,['Right form of verb','Subject-Verb Agreement']),('engl',ch('যুগ বিভাজন: Restoration','John Milton'),6,['Restoration'])],
 [('eng',ch('Tense','Conditionals','Modals'),14,['Tense','Conditionals','Modals']),('engl',ch('যুগ বিভাজন: Augustan'),6,['Augustan ও Johnson-এর যুগ'])],
 [('eng',ch('Voice','Infinitive'),14,['Voice','Infinitive, Gerund ও Participle']),('engl',ch('যুগ বিভাজন: Romantic','John Keats','William Words','P. B.','S. T.','Lord','Jane'),6,['Romantic period'])],
 [('eng',ch('Narration','Sentence'),14,['Narration','Sentence']),('engl',ch('যুগ বিভাজন: Victorian','Alfred','Charles','Thomas','Oscar','Charlotte'),6,['Victorian period'])],
 [('eng',ch('Vocabulary'),14,['Synonym ও Antonym','One word substitution']),('engl',ch('যুগ বিভাজন: Modern','G. B.','T. S.','George','Virginia'),6,['Modern period'])],
 [('eng',ch('Vocabulary','জব সলিউশন'),14,['Idioms and phrases','Spelling ও Vocabulary']),('engl',ch('যুগ বিভাজন: Postmodern','যুগ বিভাজন: সব'),6,['Postmodern period','সব যুগের সময় ও ক্রম'])]],
'd':[
 [('gkbd',nat(OLD,W71,P47),20,['প্রাচীন যুগ থেকে ব্রিটিশ আমল'])],
 [('gkbd',nat(P47+r'|একুশে|২১ ফেব্রুয়ারি|মাতৃভাষা|শহীদ মিনার|শহিদ মিনার|মুসলিম লীগ|আওয়ামী লীগ|ভাসানী|সোহরাওয়ার্দী|শেরেবাংলা|আইয়ুব',r'মুক্তিযু|বীরশ্রেষ্ঠ|বীরপ্রতীক|সেক্টর|মুজিবনগর|আত্মসমর্পণ|১৯৭১'),20,['ভাষা আন্দোলন থেকে ১৯৭০'])],
 [('gkbd',nat(W71),20,['মুক্তিযুদ্ধ'])],
 [('gkbd',ch('বাংলাদেশের সংবিধান'),20,['সংবিধান'])],
 [('gkbd',ch('বাংলাদেশের সরকার'),20,['সরকার ব্যবস্থা ও প্রশাসন'])],
 [('gkbd',nat(GEO,W71,P47,OLD),20,['ভূগোল, নদী ও সীমান্ত'])],
 [('gkbd',ch('বাংলাদেশের অর্থনীতি','বাংলাদেশের শিল্প'),20,['অর্থনীতি','শিল্প ও বাণিজ্য'])],
 [('gkbd',ch('বাংলাদেশের কৃষিজ','বাংলাদেশের রাজনৈতিক'),20,['কৃষিজ সম্পদ','রাজনৈতিক ব্যবস্থা'])],
 [('gkbd',ch('বাংলাদেশের জাতীয় অর্জন','সাম্প্রতিক'),20,['জাতীয় অর্জন, পুরস্কার ও স্থাপনা','সাম্প্রতিক তথ্য'])]],
'i':[
 [('gkint',lambda q:q[0]=='বিশ্ব ভূগোল' and not has(GP)(q),20,['বিশ্ব ভূগোল: দেশ, রাজধানী ও উপনাম'])],
 [('gkint',ch('বিশ্ব ইতিহাস'),20,['বিশ্ব ইতিহাস ও সভ্যতা'])],
 [('gkint',lambda q:q[0]=='আন্তর্জাতিক সংস্থা' and has(UN)(q),20,['জাতিসংঘ ও অঙ্গসংস্থা'])],
 [('gkint',lambda q:q[0]=='আন্তর্জাতিক সংস্থা' and not has(UN)(q),20,['আঞ্চলিক ও অর্থনৈতিক সংস্থা'])],
 [('gkint',ch('চুক্তি'),20,['চুক্তি, সম্মেলন ও জলবায়ু'])],
 [('gkint',lambda q:q[0]=='বিশ্ব ভূগোল' and has(GP)(q),20,['বিশ্ব ভূগোল: প্রণালি, সাগর ও নদী'])],
 [('gkint',ch('সংঘাত'),20,['সংঘাত ও চলমান বিশ্ব'])],
 [('gkint',ch('বাংলাদেশ ও আন্তর্জাতিক'),20,['বাংলাদেশ ও আন্তর্জাতিক সম্পর্ক'])],
 [('gkint',ch('দিবস','সাম্প্রতিক','নোবেল'),20,['দিবস ও সূচক','সাম্প্রতিক তথ্য ও নোবেল'])]],
'm':[
 [('math',ch('ল.সা.গু','বর্গ ও ঘন'),20,['ল.সা.গু ও গ.সা.গু','বর্গ ও ঘন'])],
 [('math',ch('শতকরা','লাভ-ক্ষতি'),20,['শতকরা','লাভ-ক্ষতি'])],
 [('math',ch('সুদ','অনুপাত'),20,['সুদ','অনুপাত'])],
 [('math',ch('গড়','কাজ','গতি'),20,['গড়','কাজ ও সময়','গতি ও দূরত্ব'])],
 [('math',ch('বীজগণিত'),20,['বীজগণিত'])],
 [('math',ch('সূচক','ধারা'),20,['সূচক ও ঘাত','ধারা'])],
 [('math',ch('জ্যামিতি'),20,['জ্যামিতি'])],
 [('math',ch('পরিমিতি'),20,['পরিমিতি'])],
 [('math',ch('সেট','বিন্যাস','সম্ভাব্যতা'),20,['সেট','বিন্যাস ও সমাবেশ','সম্ভাব্যতা'])]]}
for s in B:R.shuffle(B[s])
used=set();ulist=collections.defaultdict(list)
def tok(t):return set(w for w in re.findall(r'[\w\u0980-\u09ff]+',t) if len(w)>1)
def tpl(t):return re.sub(r'\d+','#',re.sub(r'[০-৯0-9₀-₉⁰¹²³⁴-⁹./,\s]+','#',t))
TP=collections.Counter();TE=set()
def near(s,q):
    a=N(q[3][q[4]]);w=tok(q[2])
    if s=='math':
        z=tpl(q[2]);return z in TE or TP[z]>=3
    if s in('gkbd','gkint'):
        for w2,a2,o2 in ulist[s]:
            j=len(w&w2)/max(1,len(w|w2))
            if j>=.55 or(o2==EX[0] and(j>=.4 or(a==a2 and j>=.1))):return 1
    for w2,a2,o2 in ulist[s]:
        j=len(w&w2)/max(1,len(w|w2))
        if j>=.72 or(a==a2 and j>=.34)or(len(a)>3 and a==a2 and s not in('math','eng') and j>=.2):return 1
    return 0
def take(s,fn,n,lvs,soft=0,spread=1):
    P=[q for q in B[s] if id(q) not in used and fn(q)]
    P.sort(key=lambda q:-(q[1]>=4) if lvs or s in('math','eng') else 0)
    out=[];c=collections.Counter();ok=lambda q,cap:(not cap or c[q[0]]<cap)
    K=len({q[0] for q in P}) or 1
    for cap in(-(-n//K)+(1 if K>1 else 0),0):
        for q in P:
            if len(out)>=n:break
            if id(q) in used or not ok(q,cap if spread else 0) or near(s,q):continue
            used.add(id(q));ulist[s].append((tok(q[2]),N(q[3][q[4]]),EX[0]));z=tpl(q[2]);TP[z]+=1;TE.add(z);c[q[0]]+=1;out.append(q)
    if len(out)<n and not soft:print('কম',s,n,len(out));SHORT.append(1)
    return out
SHORT=[];EX=[1]
def nxt():EX[0]+=1;TE.clear()
# মডেল টেস্টের জন্য আগে প্রতি ভাগ থেকে জায়গা রাখা হয়: আগে টপিক, পরে রিভিশন, শেষে মডেল
CYC=['bed','imb','edi','mbe','dim'];BNM={'b':'বাংলা','e':'ইংরেজি','d':'বাংলাদেশ','i':'আন্তর্জাতিক','m':'গণিত'};bn=lambda n:str(n).translate(str.maketrans('0123456789','০১২৩৪৫৬৭৮৯'))
cnt=collections.Counter();ex=[]
def pack(L):
    o=[]
    for q in L:
        op=list(q[3]);ans=op[q[4]];R.shuffle(op);o.append([q[2],op,op.index(ans),q[5]])
    return o
for cy in range(3):
    done=[]
    for c in CYC:
        qs=[];sy=[]
        for k in c:
            for s,fn,n,lab in T[k][cnt[k]]:
                p=take(s,fn,n,cy>0);R.shuffle(p);qs+=p;sy+=[{'s':s,'ch':z} for z in lab];done.append((k,s,fn))
            cnt[k]+=1
        ex.append({'t':'মিশ্র পরীক্ষা '+bn(len([e for e in ex if e['k']==1])+1)+': '+' + '.join(BNM[k] for k in c),'k':1,'m':60,'min':36,'syll':sy,'q':pack(qs)});nxt()
    qs=[]
    for k in 'bedim':
        D=[(s,fn) for kk,s,fn in done if kk==k];g=collections.OrderedDict()
        for s,fn in D:g.setdefault(s,[]).append(fn)
        need={'b':{'bl':8,'bs':7},'e':{'eng':11,'engl':4}}.get(k)
        for s,F in g.items():
            n=need[s] if need else 15;p=[]
            for i,fn in enumerate(F):p+=take(s,fn,n//len(F)+(i<n%len(F)),1,1)
            for fn in F[::-1]:
                if len(p)<n:p+=take(s,fn,n-len(p),1,1)
            if len(p)<n:SHORT.append(1);print('রিভিশন কম',s)
            R.shuffle(p);qs+=p
    ex.append({'t':'রিভিশন টেস্ট '+bn(cy+1)+': পাঁচ বিষয়','k':2,'m':75,'min':45,'syll':[{'s':s,'ch':'আগের দুই সপ্তাহের সিলেবাস'} for s in('bl','eng','gkbd','gkint','math')],'q':pack(qs)});nxt()
NOE=lambda q:q[0]!='নৈতিকতা, মূল্যবোধ ও সুশাসন'
for i in range(10):
    qs=[]
    for s,n in(('bl',15),('bs',15),('eng',20),('engl',10),('gkbd',30),('gkint',30),('math',30)):
        p=take(s,NOE,n,1);R.shuffle(p);qs+=p
    ex.append({'t':'ফুল মডেল টেস্ট '+bn(i+1),'k':3,'m':150,'min':90,'syll':[{'s':s,'ch':'পুরো সিলেবাস'} for s in('bl','bs','eng','engl','gkbd','gkint','math')],'q':pack(qs)});nxt()
if SHORT and '-f' not in sys.argv:sys.exit('প্রশ্ন কম পড়েছে')
os.makedirs('qx/sp52',exist_ok=True);idx=[]
for i,e in enumerate(ex,1):
    assert len(e['q'])==e['m'],(i,len(e['q']))
    t=json.dumps(e.pop('q'),ensure_ascii=False,separators=(',',':'));open(f'qx/sp52/e{i:02d}.json','w').write(t)
    e['f']=f'e{i:02d}';e['h']=hashlib.md5(t.encode()).hexdigest()[:8];idx.append(e)
json.dump({'x':idx},open('qx/sp52/idx.json','w'),ensure_ascii=False,separators=(',',':'))
print(len(ex),sum(e['m'] for e in idx),{s:(len(B[s]),len(ulist[s])) for s in B})
