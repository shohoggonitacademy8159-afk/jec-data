import json,re,glob,collections
SRC=['qx/jsol-oct-4.json','qx/jsol-oct-5.json','qx/jsol-sep-6.json','qx/jsol-2.json','qx/jsol-3.json']+sorted(glob.glob('qx/jsol-jan-*.json'))+sorted(glob.glob('qx/jsol-nov-*.json'))+sorted(glob.glob('qx/jsol-bcs*.json'))+sorted(glob.glob('qx/jsol-pri*.json'))+sorted(glob.glob('qx/jsol-bank*.json'))+sorted(glob.glob('qx/jsol-ntrca*.json'))
def has(t,*ks):return any(k in t for k in ks)
def mp(sj,t):
    # returns (s,ch) or None
    if sj=='বাংলা':
        if has(t,'সাহিত্য','কবি','লেখক','নাটক','মঙ্গল','কবিতা','মধ্যযুগ','ছদ্মনাম','গীতিকার','পত্রিকা','পত্রপত্রিকা','গদ্য','মধুসূদন','মুক্তিযুদ্ধ','প্রাচীন'):return('bs','জব সলিউশন: সাহিত্য')
        for k,c in [('সন্ধি','সন্ধি'),('সমাস','সমাস'),('বানান','বানান'),('ণত্ব','বানান'),('ষত্ব','বানান'),('বাগধারা','বাগধারা'),('এক কথায়','এক কথায় প্রকাশ'),('একক কথায়','এক কথায় প্রকাশ'),('বাক্য সংকোচন','এক কথায় প্রকাশ'),('প্রতিশব্দ','সমার্থক ও বিপরীত শব্দ'),('বিপরীত','সমার্থক ও বিপরীত শব্দ'),('সমার্থক','সমার্থক ও বিপরীত শব্দ'),('উপসর্গ','উপসর্গ'),('কারক','কারক ও বিভক্তি'),('বিভক্তি','কারক ও বিভক্তি'),('ধ্বনি','ধ্বনি'),('বর্ণ','ধ্বনি'),('উচ্চারণ','ধ্বনি'),('পরিভাষা','পরিভাষা'),('লিঙ্গ','লিঙ্গ'),('পদ','পদ'),('শব্দ','শব্দ')]:
            if k in t:return('bl',c)
        return('bl','পূর্ববর্তী প্রশ্ন (ভাষা)')
    if sj=='ইংরেজি':
        if has(t,'Literature'):return('engl','জব সলিউশন: ইংরেজি সাহিত্য')
        for k,c in [('Tense','Tense'),('Article','Article'),('Determiner','Article'),('Preposition','Preposition'),('Subject-verb','Subject-Verb Agreement'),('Subject-Verb','Subject-Verb Agreement'),('Voice','Voice'),('Narration','Narration'),('Word form','Right Form of Verb'),('Right form','Right Form of Verb'),('Verb forms','Right Form of Verb')]:
            if k in t:return('eng',c)
        if has(t,'Synonym','Antonym','Vocabulary','Idiom','One word','Phrasal','Spelling','Proverb','Word pairs','Confusing','Analogy','Prefix','Suffix','Latin','Foreign','Legal','Word choice','Abbreviation'):return('eng','Vocabulary')
        if has(t,'Noun','Gender','Pronoun','Adverb','Conjunction','Number','Plural','Quantifier','Degree','Gerund','Verbals','Participle','Auxiliary','Modal','Verb','Correlatives','Parts'):return('eng','Parts of speech')
        return('eng','জব সলিউশন (বিবিধ)')
    if sj=='গণিত':
        for ks,c in [(('শতকরা',),'শতকরা'),(('লাভ','মুনাফা'),'লাভ-ক্ষতি'),(('সুদ',),'সুদ'),(('অনুপাত','আনুপাতিক'),'অনুপাত'),(('কাজ ও সময়',),'কাজ ও সময়'),(('গতি','ট্রেন','নৌকা','স্রোত'),'গতি ও দূরত্ব'),(('গড়',),'গড়'),(('বীজগণিত','সমীকরণ','উৎপাদক','করণী','ফাংশন','পূর্ণবর্গ'),'বীজগণিত'),(('জ্যামিতি','ত্রিভুজ','বৃত্ত','কোণ','সরলরেখা','রম্বস','পিথাগোরাস'),'জ্যামিতি'),(('পরিমিতি','পরিমাপ','আয়তন','ঘনক'),'পরিমিতি'),(('ত্রিকোণমিতি',),'ত্রিকোণমিতি'),(('সেট',),'সেট'),(('ধারা','অনুক্রম'),'ধারা'),(('সম্ভাব',),'সম্ভাব্যতা'),(('বর্গমূল',),'বর্গ ও ঘন'),(('বিন্যাস',),'বিন্যাস ও সমাবেশ'),(('সূচক','লগারিদম'),'সূচক ও ঘাত'),(('ল.সা.গু','গ.সা.গু','ভাগশেষ','মৌলিক'),'ল.সা.গু ও গ.সা.গু')]:
            if has(t,*ks):return('math',c)
        return('math','জব সলিউশন (বিবিধ)')
    if sj=='মানসিক দক্ষতা':
        for ks,c in [(('দিক',),'দিক ও দূরত্ব'),(('ক্যালেন্ডার','ঘড়ি'),'ঘড়ি ও ক্যালেন্ডার'),(('সম্পর্ক',),'সম্পর্ক ও বেমানান'),(('সংখ্যা','ধারা','প্যাটার্ন'),'সংখ্যা সিরিজ')]:
            if has(t,*ks):return('men',c)
        return('men','যুক্তি')
    if sj=='সাধারণ বিজ্ঞান':
        for ks,c in [(('পদার্থ','আলো','চুম্বক','ইলেক','শব্দ'),'পদার্থবিজ্ঞান'),(('রসায়ন',),'রসায়ন'),(('জীব','ভিটামিন','স্বাস্থ্য','মানবদেহ','রেডিও'),'জীববিজ্ঞান'),(('পরিবেশ',),'পরিবেশ')]:
            if has(t,*ks):return('sci',c)
        return('sci','জব সলিউশন (বিবিধ)')
    if sj=='বাংলাদেশ বিষয়াবলি':
        for ks,c in [(('সংবিধান','সংসদ','আইন'),'বাংলাদেশের সংবিধান'),(('অর্থনীতি','ব্যাংক'),'বাংলাদেশের অর্থনীতি'),(('কৃষি',),'বাংলাদেশের কৃষিজ সম্পদ'),(('বিদ্যুৎ','জ্বালানি','শিল্প','বন্দর'),'বাংলাদেশের শিল্প ও বাণিজ্য'),(('সরকার','বিচার'),'বাংলাদেশের সরকার ব্যবস্থা'),(('রাজনৈতিক','নির্বাচন','জুলাই','সমকালীন'),'বাংলাদেশের রাজনৈতিক অবস্থা')]:
            if has(t,*ks):return('gkbd',c)
        return('gkbd','বাংলাদেশের জাতীয় বিষয়াবলি')
    if sj=='আন্তর্জাতিক বিষয়াবলি':
        for ks,c in [(('সংস্থা','সংগঠন','জাতিসংঘ','আদালত','সার্ক','গোয়েন্দা'),'আন্তর্জাতিক সংস্থা'),(('ভূগোল','রাজধানী','সমুদ্র','মুদ্রা'),'বিশ্ব ভূগোল'),(('সম্পর্ক','কূটনীতি'),'বাংলাদেশ ও আন্তর্জাতিক সম্পর্ক'),(('দিবস','সূচক','নোবেল'),'দিবস, সূচক ও বিবিধ'),(('চুক্তি','সম্মেলন','জলবায়ু','SDG','টেকসই','সনদ'),'চুক্তি, সম্মেলন ও জলবায়ু'),(('যুদ্ধ','সমসাময়িক','আন্দোলন'),'সংঘাত ও চলমান বিশ্ব'),(('ইতিহাস','সভ্যতা','যুক্তরাষ্ট্র','ব্যক্তিত্ব'),'বিশ্ব ইতিহাস ও সভ্যতা')]:
            if has(t,*ks):return('gkint',c)
        return('gkint','দিবস, সূচক ও বিবিধ')
    if sj=='কম্পিউটার ও তথ্যপ্রযুক্তি':
        for ks,c in [(('অপারেটিং','Windows'),'অপারেটিং সিস্টেম ও অ্যাবরেভিয়েশন'),(('Data Structure',),'ডেটা স্ট্রাকচার'),(('ডেটাবেজ',),'ডেটাবেজ'),(('নিরাপত্তা',),'তথ্য নিরাপত্তা'),(('Programming','কোডিং','প্রোগ্রামিং','Algorithm','মেশিন','কৃত্রিম'),'প্রোগ্রামিং'),(('নেটওয়ার্ক',),'নেটওয়ার্ক'),(('ইন্টারনেট','ওয়েব','ওয়্যারলেস'),'ইন্টারনেট ও নেটওয়ার্ক'),(('MS Office','কী','শর্টকাট'),'এমএস অফিস ও অন্যান্য'),(('হার্ডওয়্যার','মেমোরি','ইনপুট','বুটিং','সফটওয়্যার'),'হার্ডওয়্যার ও সফটওয়্যার')]:
            if has(t,*ks):return('it',c)
        return('it','কম্পিউটার মৌলিক')
    return None
def guess(q):
    t=q[0];a=len(re.findall('[A-Za-z]',t))/max(1,len(t))
    if a>0.3:return('ইংরেজি','Vocabulary')
    if re.search(r'[0-9০-৯]|সংখ্যা|ত্রিভুজ|গ\.সা\.গু|শতকরা|ক্ষেত্রফল|সমীকরণ|উৎপাদক|বহুভুজ|ক্ষতি|সুদ',t) and not re.search('সালে|সদস্য|ঋণ|প্রথম অংশ',t):return('গণিত','')
    if re.search('সন্ধি|সমাস|উপসর্গ|বানান|ধ্বনি|যতি|অনুবাদ|সমার্থক|শব্দ',t):return('বাংলা','ব্যাকরণ'+t[:0])
    if re.search('কবি|উপন্যাস|রচনা|রচিত|পত্রিকা|সম্পাদিত|ছন্দ|চরিত্র|কাব্য|পত্র|সাহিত্য|কলেজ|বঙ্কিম|কায়কোবাদ|রোকেয়া|গদ্য|কমলাকান্ত',t):return('বাংলা','সাহিত্য')
    if re.search('পানি|গ্যাস|রক্ত|প্রোটিন|চুম্বক|বিদ্যুৎ|আলো|মাটি|ফারেনহাইট|পরিবাহী|হিউমাস|সালো|ভূমি|ফসল',t):return('সাধারণ বিজ্ঞান','পদার্থবিজ্ঞান' if re.search('চুম্বক|আলো|বিদ্যুৎ|ফারেনহাইট|পরিবাহী',t) else 'জীববিজ্ঞান')
    if re.search('সাইবার',t):return('কম্পিউটার ও তথ্যপ্রযুক্তি','')
    if re.search('জাতিসংঘ|সার্ক|G-7|জাপান|IPCC|জলবায়ু',t):return('আন্তর্জাতিক বিষয়াবলি','')
    return('বাংলাদেশ বিষয়াবলি','')
seen=set();out=collections.defaultdict(list)
def add(sj,tp,q):
    m=mp(sj,tp)
    if not m:return
    k=re.sub(r'\s+','',q[0])
    if k in seen:return
    seen.add(k);out[m].append([q[0],q[1],q[2],q[3] if len(q)>3 else ""])
for f in SRC:
    for d in json.load(open(f))['docs']:
        for q in d['pk']:add(q[5],q[6],q)
for d in json.load(open('qx/jsol-1.json'))['docs']:
    for q in d['pk']:
        sj,tp=guess(q);add(sj,tp,q)
docs4=[];docs5=[];n=0
for (s,ch),L in sorted(out.items()):
    for i in range(0,len(L),200):
        part=L[i:i+200];n+=len(part)
        for sub,is5 in [([x for x in part if len(x[1])<=4],0),([x for x in part if len(x[1])>4],1)]:
            if not sub:continue
            (docs5 if is5 else docs4).append({"id":"qbj-%s-%d-%s"%(s,len(docs4)+len(docs5)+1,'5' if is5 else '4'),"s":s,"ch":ch,"lv":3,"packer":0,"pk":sub})
def dump(name,docs):
    json.dump({"docs":docs},open('qx/'+name,'w'),ensure_ascii=False,separators=(',',':'))
dump('qbj-4.json',docs4);dump('qx-placeholder.tmp',[]) if False else None
dump('qbj-5.json',docs5)
print(n,len(docs4),len(docs5),{k:len(v) for k,v in out.items()})
