# Class 9-10 English Grammar — অংশ ২: Tense, SVA, Article, Modals, Infinitive/Gerund, Preposition, Group verbs, Adverb
import random, sys
sys.path.insert(0, 'gen')
R = random.Random(911)
OUT = []
def add(ch, q, a, ds, e):
    ds = [d for d in dict.fromkeys(ds) if d != a][:3]
    assert len(ds) == 3, (q, a, ds)
    for x in [q, a, e] + ds: assert '|' not in x, x
    OUT.append('|'.join([ch, q, a] + ds + ['1', e]))
def pick(pool, n, bad=lambda x: False):
    p = [x for x in dict.fromkeys(pool) if not bad(x)]; R.shuffle(p); return p[:n]

# ---------- TENSE / RIGHT FORM ----------
# base, 3sg, past, pp, ing, object
V = [("write", "writes", "wrote", "written", "writing", "a letter"), ("eat", "eats", "ate", "eaten", "eating", "rice"), ("take", "takes", "took", "taken", "taking", "the medicine"),
     ("give", "gives", "gave", "given", "giving", "a gift"), ("sing", "sings", "sang", "sung", "singing", "a song"), ("draw", "draws", "drew", "drawn", "drawing", "a picture"),
     ("drive", "drives", "drove", "driven", "driving", "the car"), ("speak", "speaks", "spoke", "spoken", "speaking", "English"), ("do", "does", "did", "done", "doing", "the homework"),
     ("see", "sees", "saw", "seen", "seeing", "the doctor"), ("choose", "chooses", "chose", "chosen", "choosing", "a book"),
     ("drink", "drinks", "drank", "drunk", "drinking", "milk"), ("wash", "washes", "washed", "washed", "washing", "the clothes"), ("play", "plays", "played", "played", "playing", "football"),
     ("study", "studies", "studied", "studied", "studying", "English"), ("watch", "watches", "watched", "watched", "watching", "television"), ("clean", "cleans", "cleaned", "cleaned", "cleaning", "the room"),
     ("cook", "cooks", "cooked", "cooked", "cooking", "dinner"), ("visit", "visits", "visited", "visited", "visiting", "the museum"), ("plant", "plants", "planted", "planted", "planting", "trees"),
     ("help", "helps", "helped", "helped", "helping", "the poor"), ("finish", "finishes", "finished", "finished", "finishing", "the work"),
     ("buy", "buys", "bought", "bought", "buying", "vegetables"), ("make", "makes", "made", "made", "making", "a cake"), ("build", "builds", "built", "built", "building", "a house"), ("catch", "catches", "caught", "caught", "catching", "fish")]
S1 = ["Rahim", "My mother", "The boy", "She", "He", "Nila", "My father", "The girl"]
SP = ["They", "We", "The students", "My parents", "The boys"]
CH = 'Right Form of Verb'
def forms(v, sg):
    b, s3, p, pp, ing, o = v
    return dict(pres=s3 if sg else b, pres_w=b if sg else s3, cont=("is " if sg else "are ") + ing, cont_w=("are " if sg else "is ") + ing,
                perf=("has " if sg else "have ") + pp, perf_w=("have " if sg else "has ") + pp, past=p, pastc=("was " if sg else "were ") + ing,
                pastc_w=("were " if sg else "was ") + ing, pperf="had " + pp, fut="will " + b, futc="will be " + ing, futp="will have " + pp, ing=ing, base=b, pp=pp)
T = [
 ("{S} ___ {o} every day.", "pres", ["pres_w", "cont_w", "perf_w"], "every day (অভ্যাস) — present indefinite; কর্তা অনুযায়ী ক্রিয়া।"),
 ("{S} usually ___ {o} in the morning.", "pres", ["pres_w", "pastc_w", "perf_w"], "usually — present indefinite।"),
 ("Look! {S} ___ {o} now.", "cont", ["cont_w", "pres_w", "pastc_w"], "now / Look! — present continuous।"),
 ("{S} ___ {o} at the moment.", "cont", ["cont_w", "pres_w", "perf_w"], "at the moment — present continuous।"),
 ("{S} ___ already ___ {o}.", "perf2", ["perf_w2", "pastc2", "cont2"], "already — present perfect।"),
 ("{S} ___ just ___ {o}.", "perf2", ["perf_w2", "pastc2", "cont2"], "just — present perfect।"),
 ("{S} ___ {o} yesterday.", "past", ["perf", "cont", "pres_w"], "yesterday — past indefinite।"),
 ("{S} ___ {o} two days ago.", "past", ["perf", "cont", "futp"], "ago — past indefinite।"),
 ("{S} ___ {o} when the guest arrived.", "pastc", ["pastc_w", "pres", "futc"], "একটি অতীত কাজ চলার সময় আরেকটি ঘটলে চলমানটি past continuous।"),
 ("{S} ___ {o} before the teacher came.", "pperf", ["pres", "futp", "cont"], "before দিয়ে দুটি অতীত কাজের আগেরটি past perfect।"),
 ("{S} ___ {o} tomorrow.", "fut", ["past", "perf", "pastc"], "tomorrow — future indefinite।"),
 ("This time tomorrow {S} ___ {o}.", "futc", ["pastc", "perf", "pperf"], "this time tomorrow — future continuous।"),
 ("By next week {S} ___ {o}.", "futp", ["pperf", "pastc", "pres"], "by + ভবিষ্যৎ সময় — future perfect।"),
]
def low(S): return S if S in ('Rahim', 'Nila') else S[0].lower() + S[1:]
def fill(v, sg, key):
    f = forms(v, sg)
    if key == 'perf2': return (("has" if sg else "have"), v[3])
    if key == 'perf_w2': return (("have" if sg else "has"), v[3])
    if key == 'pastc2': return (("was" if sg else "were"), v[4])
    if key == 'cont2': return (("is" if sg else "are"), v[4])
    return f[key]
for tmpl, ok, wr, e in T:
    for _ in range(24):
        v = R.choice(V); sg = R.random() < 0.6; S = R.choice(S1 if sg else SP)
        if v[0] == 'eat' and 'tomorrow' in tmpl and False: pass
        if '___ already ___' in tmpl or '___ just ___' in tmpl:
            a = fill(v, sg, ok); ws = [fill(v, sg, w) for w in wr]
            q = tmpl.replace('{S}', S if tmpl.startswith('{S}') else low(S)).replace('{o}', v[5])
            add(CH, f"Choose the right form of verb: {q} ({v[0]})", f"{a[0]}, {a[1]}", [f"{w[0]}, {w[1]}" for w in ws], e)
        else:
            a = fill(v, sg, ok); ws = [fill(v, sg, w) for w in wr]
            q = tmpl.replace('{S}', S if tmpl.startswith('{S}') or tmpl.startswith('Look!') else low(S)).replace('{o}', v[5])
            if q.startswith('This time') or q.startswith('By next') or q.startswith('Look!'): pass
            add(CH, f"Choose the right form of verb: {q} ({v[0]})", a, ws, e)
OUT[:] = list(dict.fromkeys(OUT))
RF = [("It is high time we ___ the work. (start)", "started", ["start", "starting", "have started"], "It is high time + subject + past indefinite।"),
 ("He talks as if he ___ everything. (know)", "knew", ["knows", "know", "has known"], "as if / as though-এর পরে past indefinite (অবাস্তব কল্পনা)।"),
 ("I wish I ___ a bird. (be)", "were", ["was being", "am", "be"], "wish-এর পরে অবাস্তব ইচ্ছায় 'were'।"),
 ("I look forward to ___ you. (meet)", "meeting", ["meet", "met", "be met"], "look forward to-এর পরে verb+ing।"),
 ("Would you mind ___ the window? (open)", "opening", ["to open", "open", "opened"], "mind-এর পরে verb+ing।"),
 ("He is used to ___ hard. (work)", "working", ["work", "worked", "works"], "be used to + verb+ing।"),
 ("He used to ___ early in his childhood. (get)", "get", ["getting", "got", "gets"], "used to (অতীত অভ্যাস) + base form।"),
 ("Let him ___ the room. (leave)", "leave", ["to leave", "leaving", "left"], "Let + object + base form।"),
 ("The teacher made the students ___ the lesson. (repeat)", "repeat", ["to repeat", "repeating", "repeated"], "make + object + base form (active voice)।"),
 ("I had my shirt ___ . (wash)", "washed", ["wash", "washing", "to wash"], "have + object + past participle (causative)।"),
 ("If I ___ you, I would not do it. (be)", "were", ["am", "was being", "had be"], "অবাস্তব শর্তে If I were you।"),
 ("Two years ___ since his father died. (pass)", "have passed", ["has passed", "passed", "had passed"], "since-যুক্ত বাক্যে মূল অংশ present perfect; Two years বহুবচন।"),
 ("The sun ___ in the east. (rise)", "rises", ["rose", "is rising", "has risen"], "চিরন্তন সত্য — present indefinite।"),
 ("No sooner had he reached the station than the train ___ . (leave)", "left", ["had left", "leaves", "has left"], "No sooner had ... than + past indefinite।"),
 ("He ___ ill for three days. (be)", "has been", ["is", "was being", "be"], "for + সময়কাল (এখনও চলছে) — present perfect।"),
 ("I have been ___ for an hour. (wait)", "waiting", ["waited", "wait", "waits"], "have been + verb+ing (present perfect continuous)।"),
 ("He walked fast lest he ___ miss the train. (should)", "should", ["would", "will", "can"], "lest-এর পরে should।"),
 ("Each of the students ___ a prize. (get)", "gets", ["get", "are getting", "have got"], "Each of + plural noun — একবচন ক্রিয়া।"),
 ("The news ___ true. (be)", "is", ["are", "were", "have been"], "news শব্দটি একবচন।"),
 ("Mathematics ___ my favourite subject. (be)", "is", ["are", "were", "have"], "বিষয়ের নাম (Mathematics, Physics) একবচন।"),
 ("He has been ___ the work since morning. (do)", "doing", ["done", "did", "do"], "has been + -ing।"),
 ("The work ___ by tomorrow. (finish)", "will be finished", ["will finish", "finishes", "has finished"], "কাজটি কর্তা নয়, তাই passive: will be finished।"),
 ("A new bridge ___ over the river now. (build)", "is being built", ["is building", "builds", "has built"], "now + passive — is being built।"),
 ("While I ___ , the light went out. (read)", "was reading", ["read", "am reading", "had read"], "While + past continuous।"),
 ("Since he ___ the job, he has been happy. (get)", "got", ["gets", "has got", "had got"], "since-এর পরের clause সাধারণত past indefinite।"),
 ("He ran so that he ___ catch the bus. (can)", "could", ["can", "will", "shall"], "অতীতে so that ... could।"),
 ("I saw the boy ___ the road. (cross)", "cross", ["crossed", "to cross", "crosses"], "see + object + base form (বা -ing)। এখানে base form।"),
 ("It has been raining ___ morning.", "since", ["for", "from", "at"], "নির্দিষ্ট শুরুর সময় — since।"),
 ("He has lived here ___ ten years.", "for", ["since", "from", "at"], "সময়কাল — for।"),
 ("He ___ to school yesterday as he was ill. (not go)", "did not go", ["has not gone", "does not go", "had not go"], "yesterday — past indefinite negative।")]
for q, a, ds, e in RF: add(CH, f"Choose the right form: {q}", a, ds, e)
CH = 'Tense'
TN = [("He has written a letter.", "Present perfect"), ("They are playing football.", "Present continuous"), ("She sings well.", "Present indefinite"), ("We had finished the work before he came.", "Past perfect"), ("I was reading a book.", "Past continuous"), ("He will go home tomorrow.", "Future indefinite"), ("They will have left by then.", "Future perfect"), ("She has been working since morning.", "Present perfect continuous"), ("He went to Dhaka.", "Past indefinite"), ("I will be waiting for you.", "Future continuous"), ("He had been living there for years.", "Past perfect continuous"), ("The earth moves round the sun.", "Present indefinite"), ("We have just finished lunch.", "Present perfect"), ("They were singing when I came in.", "Past continuous"), ("By 2030 we will have built the bridge.", "Future perfect")]
TS = sorted({t for _, t in TN})
for sn, t in TN: add(CH, f"Identify the tense: '{sn}'", t, pick(TS, 3, lambda d: d == t), f"এটি {t} tense।")
for v in V[:20]:
    b, s3, p, pp, ing, o = v
    add(CH, f"Which sentence is in the present perfect tense?", f"He has {pp} {o}.", [f"He had {pp} {o}.", f"He {p} {o}.", f"He is {ing} {o}."], "has/have + past participle = present perfect।")
    add(CH, f"Which sentence is in the past continuous tense?", f"He was {ing} {o}.", [f"He is {ing} {o}.", f"He had {pp} {o}.", f"He {p} {o}."], "was/were + -ing = past continuous।")

# ---------- SUBJECT-VERB AGREEMENT ----------
CH = 'Subject-Verb Agreement'
PLN = ["students", "boys", "players", "teachers", "workers", "girls", "members", "children"]
COMP = ["present today", "ready for the exam", "absent from class", "busy now", "happy with the result"]
for _ in range(10):
    n = R.choice(PLN); c = R.choice(COMP)
    add(CH, f"Each of the {n} ___ {c}.", "is", ["are", "were", "have been"], "Each of + plural noun-এর পরে একবচন ক্রিয়া।")
    add(CH, f"One of the {n} ___ {c}.", "is", ["are", "were", "have been"], "One of + plural noun — একবচন ক্রিয়া।")
    add(CH, f"The number of {n} ___ increasing.", "is", ["are", "were", "have"], "The number of — একবচন ক্রিয়া।")
    add(CH, f"A number of {n} ___ {c}.", "are", ["is", "was", "has been"], "A number of (অনেক) — বহুবচন ক্রিয়া।")
    add(CH, f"Neither Rahim nor his {n} ___ {c}.", "are", ["is", "was", "has been"], "Neither ... nor-এ ক্রিয়া কাছের কর্তা (বহুবচন) অনুযায়ী।")
    add(CH, f"Neither the {n} nor their leader ___ {c}.", "is", ["are", "were", "have been"], "Neither ... nor-এ ক্রিয়া কাছের কর্তা (একবচন) অনুযায়ী।")
    add(CH, f"Rahim as well as his {n} ___ {c}.", "is", ["are", "were", "have been"], "as well as-এ ক্রিয়া প্রথম কর্তা অনুযায়ী।")
    add(CH, f"Every one of the {n} ___ {c}.", "is", ["are", "were", "have been"], "Every one of — একবচন।")
SVA = [("Bread and butter ___ my favourite breakfast.", "is", ["are", "were", "have"], "একসঙ্গে একটি জিনিস বোঝালে একবচন।"), ("Slow and steady ___ the race.", "wins", ["win", "are winning", "have won"], "একটি ধারণা — একবচন।"), ("The poor ___ always with us.", "are", ["is", "was", "has"], "The + adjective (শ্রেণি) — বহুবচন।"), ("Ten miles ___ a long distance.", "is", ["are", "were", "have"], "দূরত্বকে একক পরিমাণ ধরলে একবচন।"), ("The cattle ___ grazing in the field.", "are", ["is", "was", "has"], "cattle সবসময় বহুবচন।"), ("The police ___ arrested the thief.", "have", ["has", "is", "was"], "police বহুবচন ক্রিয়া নেয়।"), ("The scissors ___ sharp.", "are", ["is", "was", "has"], "scissors বহুবচন।"), ("Either you or I ___ to go.", "am", ["are", "is", "were"], "Either ... or — কাছের কর্তা 'I'।"), ("Physics ___ a difficult subject.", "is", ["are", "were", "have"], "বিষয়ের নাম একবচন।"), ("The furniture ___ new.", "is", ["are", "were", "have"], "furniture uncountable — একবচন।"), ("My spectacles ___ broken.", "are", ["is", "was", "has"], "spectacles বহুবচন।"), ("The Arabian Nights ___ an interesting book.", "is", ["are", "were", "have"], "বইয়ের নাম একবচন।"), ("Many a student ___ failed.", "has", ["have", "are", "were"], "Many a + singular noun — একবচন।"), ("Rice and curry ___ my favourite dish.", "is", ["are", "were", "have"], "একটি খাবার — একবচন।"), ("Not only the teacher but also the students ___ present.", "were", ["was", "is", "has been"], "Not only ... but also — দ্বিতীয় কর্তা অনুযায়ী।"), ("He and I ___ friends.", "are", ["is", "am", "was"], "and দিয়ে যুক্ত দুটি কর্তা — বহুবচন।"), ("Twenty thousand taka ___ a large amount.", "is", ["are", "were", "have"], "টাকার পরিমাণ একক ধরলে একবচন।"), ("The committee ___ given its decision.", "has", ["have", "are", "were"], "একক হিসেবে কাজ করলে collective noun একবচন।"), ("Everybody ___ the answer.", "knows", ["know", "are knowing", "have known"], "Everybody — একবচন।"), ("Nobody ___ the truth.", "knows", ["know", "are knowing", "have known"], "Nobody — একবচন।"), ("The Prime Minister and Minister of Finance ___ present. (one person)", "is", ["are", "were", "have"], "একই ব্যক্তি দুই পদে — একবচন।"), ("The Principal and the Headmaster ___ present. (two persons)", "are", ["is", "was", "has"], "দুইজন ব্যক্তি — বহুবচন।"), ("The jury ___ given the verdict.", "has", ["have", "are", "were"], "একক হিসেবে — একবচন।"), ("All that glitters ___ not gold.", "is", ["are", "were", "have"], "All that (সব কিছু যা) — একবচন।"), ("There ___ many books on the table.", "are", ["is", "was", "has"], "There-এর পরে আসল কর্তা books — বহুবচন।"), ("There ___ a pen on the table.", "is", ["are", "were", "have"], "আসল কর্তা a pen — একবচন।")]
for q, a, ds, e in SVA: add(CH, f"Fill in the blank: {q}", a, ds, e)

# ---------- ARTICLE ----------
CH = 'Article'
AN = ["honest man", "hour", "heir", "honour", "MA", "MBBS doctor", "umbrella", "egg", "apple", "orange", "elephant", "ink-pot", "owl", "SSC candidate", "FIR", "LLB degree", "X-ray", "NGO worker", "onion", "idea", "easy task", "ox", "hourly bus", "honorable person"]
A_ = ["university", "European", "one-eyed man", "useful book", "union", "horse", "hotel", "uniform", "unique idea", "UN officer", "eucalyptus tree", "one-rupee coin", "B.Sc student", "year", "ewe", "unit", "user", "U-turn", "habit", "house", "one-way road", "united family", "European country"]
for w in AN: add(CH, f"Which article fits before '{w}'? (indefinite)", "an", ["a", "the only", "no article"], f"'{w}' উচ্চারণ স্বরধ্বনি দিয়ে শুরু, তাই 'an'।")
for w in A_: add(CH, f"Which article fits before '{w}'? (indefinite)", "a", ["an", "the only", "no article"], f"'{w}' উচ্চারণ ব্যঞ্জনধ্বনি দিয়ে শুরু, তাই 'a'।")
ART = [("___ Padma is a big river.", "The", ["A", "An", "No article"], "নদীর নামের আগে the।"), ("___ sun rises in the east.", "The", ["A", "An", "No article"], "একক বস্তুর আগে the।"), ("___ Himalayas are the highest mountains.", "The", ["A", "An", "No article"], "পর্বতমালার নামের আগে the।"), ("He goes to ___ school every day (as a student).", "no article", ["a", "the", "an"], "মূল উদ্দেশ্যে প্রতিষ্ঠানে গেলে article বসে না।"), ("___ honesty is the best policy.", "No article", ["The", "An", "A"], "abstract noun সাধারণ অর্থে — article বসে না।"), ("He is ___ best boy in the class.", "the", ["a", "an", "no article"], "superlative-এর আগে the।"), ("___ Bay of Bengal is in the south.", "The", ["A", "An", "No article"], "উপসাগরের নামের আগে the।"), ("I read ___ Daily Star.", "the", ["a", "an", "no article"], "সংবাদপত্রের নামের আগে the।"), ("___ Gita is a holy book.", "The", ["A", "An", "No article"], "ধর্মগ্রন্থের নামের আগে the।"), ("He plays ___ cricket.", "no article", ["the", "a", "an"], "খেলার নামের আগে article বসে না।"), ("He plays ___ flute.", "the", ["a", "an", "no article"], "বাদ্যযন্ত্রের নামের আগে the।"), ("___ rich should help the poor.", "The", ["A", "An", "No article"], "The + adjective = শ্রেণি।"), ("He is ___ Shakespeare of our age.", "the", ["a", "an", "no article"], "proper noun common noun হিসেবে তুলনায় ব্যবহৃত হলে the।"), ("Dhaka is on ___ Buriganga.", "the", ["a", "an", "no article"], "নদীর নাম।"), ("Mr. Karim is ___ honest man.", "an", ["a", "the", "no article"], "honest — h উচ্চারিত হয় না।"), ("She is ___ European.", "a", ["an", "the", "no article"], "European — 'ইউ' ধ্বনি, তাই a।"), ("___ more you read, the more you learn.", "The", ["A", "An", "No article"], "The + comparative ..., the + comparative।"), ("He died ___ hero's death.", "a", ["the", "an", "no article"], "একটি সাধারণ বিশেষ্য — a।"), ("___ Bangladesh is a developing country.", "No article", ["The", "A", "An"], "দেশের (একক) নামের আগে article বসে না।"), ("___ United States of America is a big country.", "The", ["A", "An", "No article"], "States/Kingdom/Republic যুক্ত দেশের নামের আগে the।")]
for q, a, ds, e in ART: add(CH, f"Fill in the blank with a suitable article: {q}", a, ds, e)

# ---------- MODALS ----------
CH = 'Modals'
MD = [("You ___ obey your parents. (duty)", "should", ["can", "might", "would"], "উপদেশ/কর্তব্য — should।"), ("___ I come in, sir?", "May", ["Must", "Shall", "Should"], "ভদ্রভাবে অনুমতি চাওয়া — May।"), ("He ___ swim when he was five.", "could", ["can", "must", "should"], "অতীত সামর্থ্য — could।"), ("She ___ speak three languages now.", "can", ["could", "must", "may"], "বর্তমান সামর্থ্য — can।"), ("We ___ wear a seat belt. It is the law.", "must", ["may", "might", "could"], "বাধ্যবাধকতা — must।"), ("You ___ smoke here. It is forbidden.", "must not", ["need not", "may", "can"], "নিষেধ — must not।"), ("You ___ come tomorrow. It is a holiday.", "need not", ["must not", "must", "should"], "প্রয়োজন নেই — need not।"), ("It ___ rain today; the sky is cloudy.", "may", ["must not", "need not", "shall not"], "সম্ভাবনা — may।"), ("___ you help me, please?", "Could", ["Must", "Should", "Need"], "ভদ্র অনুরোধ — Could/Would।"), ("May you ___ happy!", "be", ["being", "are", "to be"], "May (প্রার্থনা) + base form।"), ("He ___ be at home; his car is here.", "must", ["need", "may not", "shall"], "দৃঢ় অনুমান — must।"), ("You ___ have told me earlier.", "should", ["can", "must", "will"], "অতীতে করা উচিত ছিল — should have + pp।"), ("___ we go for a walk?", "Shall", ["Must", "Can't", "Need"], "প্রস্তাব (we/I) — Shall।"), ("I ___ rather die than beg.", "would", ["should", "can", "must"], "would rather — পছন্দ।"), ("You had better ___ a doctor.", "see", ["to see", "seeing", "saw"], "had better + base form।"), ("He ___ to go to the office yesterday.", "had", ["must", "has", "should"], "অতীতের বাধ্যবাধকতা — had to।"), ("You ___ to respect your elders.", "ought", ["should", "must", "can"], "ought + to — নৈতিক কর্তব্য।"), ("When I was young, I ___ play football every afternoon.", "would", ["will", "shall", "must"], "অতীত অভ্যাস — would/used to।"), ("Work hard lest you ___ fail.", "should", ["will", "would", "can"], "lest-এর পরে should।"), ("He ___ not come yesterday because he was ill.", "could", ["can", "must", "need"], "অতীতে অক্ষমতা — could not।"), ("___ you like some tea?", "Would", ["Should", "Must", "Shall"], "ভদ্রভাবে প্রস্তাব — Would you like।"), ("You ___ not worry. Everything is fine.", "need", ["ought", "has", "is"], "need not — প্রয়োজন নেই।"), ("If I had wings, I ___ fly.", "could", ["can", "shall", "must"], "অবাস্তব শর্তে could।"), ("You ___ pay the bill now; you can pay later.", "need not", ["must", "must not", "should"], "এখন দেওয়ার প্রয়োজন নেই — need not।")]
for q, a, ds, e in MD: add(CH, f"Fill in the blank with a suitable modal: {q}", a, ds, e)
MF = [("can", "ability (সামর্থ্য)"), ("may", "permission/possibility (অনুমতি/সম্ভাবনা)"), ("must", "obligation (বাধ্যবাধকতা)"), ("should", "advice/duty (উপদেশ/কর্তব্য)"), ("would", "polite request/past habit"), ("need not", "absence of necessity (প্রয়োজন নেই)"), ("must not", "prohibition (নিষেধ)")]
for m, f in MF: add(CH, f"The modal '{m}' mainly expresses ___.", f, pick([x for _, x in MF], 3, lambda d: d == f), f"'{m}' — {f}।")

# ---------- INFINITIVE & GERUND ----------
CH = 'Infinitive and Gerund'
GV = ["avoid", "enjoy", "finish", "mind", "deny", "postpone", "practise", "admit", "consider", "keep", "risk", "miss", "suggest", "delay", "give up"]
IV = ["want", "decide", "hope", "plan", "agree", "refuse", "promise", "expect", "afford", "manage", "offer", "learn", "wish", "fail", "pretend"]
ACT = [("go", "going", "to go", "gone", "there"), ("help", "helping", "to help", "helped", "them"), ("buy", "buying", "to buy", "bought", "a new phone"), ("visit", "visiting", "to visit", "visited", "the village"), ("write", "writing", "to write", "written", "the report"), ("travel", "travelling", "to travel", "travelled", "abroad"), ("join", "joining", "to join", "joined", "the club"), ("learn", "learning", "to learn", "learnt", "French")]
SUBV = {"avoid": "avoids", "enjoy": "enjoys", "finish": "finished", "mind": "does not mind", "deny": "denied", "postpone": "postponed", "practise": "practises", "admit": "admitted", "consider": "is considering", "keep": "keeps", "risk": "risked", "miss": "misses", "suggest": "suggested", "delay": "delayed", "give up": "gave up",
        "want": "wants", "decide": "decided", "hope": "hopes", "plan": "plans", "agree": "agreed", "refuse": "refused", "promise": "promised", "expect": "expects", "afford": "cannot afford", "manage": "managed", "offer": "offered", "learn": "is learning", "wish": "wishes", "fail": "failed", "pretend": "pretended"}
for v in GV:
    for a in R.sample(ACT, 3):
        if v in ("suggest",) : sub = "He"
        add(CH, f"He {SUBV[v]} ___ {a[4]}. ({a[0]})", a[1], [a[2], a[0], a[3]], f"'{v}'-এর পরে gerund (verb+ing) বসে।")
for v in IV:
    for a in R.sample(ACT, 3):
        if v == 'learn' and a[0] == 'learn': continue
        add(CH, f"She {SUBV[v]} ___ {a[4]}. ({a[0]})", a[2], [a[1], a[0], a[3]], f"'{v}'-এর পরে to-infinitive বসে।")
GI = [("___ is a good exercise. (swim)", "Swimming", ["Swim", "Swam", "Swum"], "কর্তা হিসেবে gerund।"), ("I am fond of ___ books. (read)", "reading", ["read", "to read", "reads"], "preposition-এর পরে gerund।"), ("He is too weak ___ . (walk)", "to walk", ["walking", "walk", "walked"], "too ... to + base form।"), ("She came here ___ me. (see)", "to see", ["seeing", "see", "saw"], "উদ্দেশ্য বোঝাতে to-infinitive।"), ("He is busy ___ his lessons. (prepare)", "preparing", ["to prepare", "prepare", "prepared"], "busy + verb+ing।"), ("It is no use ___ over spilt milk. (cry)", "crying", ["to cry", "cry", "cried"], "It is no use + verb+ing।"), ("I could not help ___ . (laugh)", "laughing", ["to laugh", "laugh", "laughed"], "cannot help + verb+ing।"), ("He objected to ___ late. (come)", "coming", ["come", "came", "to come"], "object to + verb+ing।"), ("We heard her ___ . (sing)", "sing", ["to sing", "sang", "sung"], "hear + object + base form।"), ("He is said ___ rich. (be)", "to be", ["being", "be", "been"], "is said + to-infinitive।"), ("Stop ___ ; the teacher is coming. (talk)", "talking", ["to talk", "talk", "talked"], "কাজ বন্ধ করা অর্থে stop + -ing।"), ("He stopped ___ a cup of tea. (have)", "to have", ["having", "have", "had"], "অন্য কাজ করতে থামলে stop + to-infinitive।"), ("Remember ___ the door before you leave. (lock)", "to lock", ["locking", "lock", "locked"], "ভবিষ্যতে করণীয় মনে রাখা — remember + to-infinitive।"), ("I remember ___ him at the fair last year. (meet)", "meeting", ["to meet", "meet", "met"], "অতীতের ঘটনা মনে করা — remember + -ing।"), ("He went on ___ till evening. (work)", "working", ["to work", "work", "worked"], "go on + -ing।"), ("There is no point ___ about it. (argue)", "in arguing", ["to argue", "argue", "of argue"], "no point in + -ing।")]
for q, a, ds, e in GI: add(CH, f"Choose the correct form: {q}", a, ds, e)

# ---------- PREPOSITION ----------
CH = 'Preposition'
PP = """abide by;absent from;abstain from;accede to;accompanied by;accused of;accustomed to;acquainted with;addicted to;adhere to;afraid of;agree with (a person);agree to (a proposal);aim at;alien to;alive to;allergic to;amazed at;ambitious of;angry with (a person);angry at (a thing);anxious about;apologise for;appeal to;apply for (a job);apply to (an authority);approve of;ashamed of;aspire to;assure of;astonished at;attend to;averse to;aware of;
believe in;belong to;beneficial to;beware of;blind to;blind of (one eye);boast of;born of;busy with;capable of;careful about;careless of;cause of;certain of;charge with;cling to;comment on;compare with;compete with;complain of;comply with;composed of;concentrate on;confident of;confined to;congratulate on;conscious of;consist of;contrary to;cope with;cure of;deal in (goods);deal with (a problem);depend on;deprived of;desirous of;devoid of;devoted to;die of (a disease);die from (an injury);differ from;disgusted with;dispose of;distinguish between;divide into;doubtful of;dream of;dull of (hearing);eager for;eligible for;engaged in;enter into;envious of;equal to;escape from;essential for;exception to;excel in;exempt from;expert in;fail in;faithful to;familiar with;famous for;fed up with;fond of;full of;good at;grateful to (a person);grateful for (a thing);guard against;guilty of;habituated to;hope for;hopeful of;ignorant of;ill with;indifferent to;indulge in;inferior to;insist on;interested in;interfere with;jealous of;junior to;key to;kind to;known to;lacking in;laugh at;listen to;live on;long for;loyal to;married to;mindful of;need for;negligent of;obedient to;object to;obliged to;occur to;opposite to;part with;partial to;persist in;pity for;pleased with;polite to;popular with;prefer to;prepare for;preside over;prevent from;proficient in;protect from;proud of;provide for;quarrel with;quick at;rely on;remedy for;repent of;rich in;rid of;satisfied with;senior to;sensitive to;short of;sick of;similar to;slow at;sorry for;subject to;succeed in;suffer from;superior to;sure of;sympathy for;take after;thirst for;tired of;true to;useful to;vexed with;victim of;wait for;warn against;weak in;wish for;worthy of;yearn for;zeal for"""
PP = [x.strip() for x in PP.replace('\n', '').split(';') if x.strip()]
PREPS = ["of", "to", "with", "at", "in", "on", "for", "from", "by", "about", "into", "over", "against", "between", "after"]
ALT = {"angry": {"with", "at"}, "agree": {"with", "to", "on"}, "apply": {"for", "to"}, "die": {"of", "from"}, "deal": {"in", "with"}, "grateful": {"to", "for"}, "blind": {"to", "of"}, "anxious": {"about", "for"}, "careful": {"about", "of", "with"}, "careless": {"of", "about"}, "busy": {"with", "in"}, "compare": {"with", "to"}, "complain": {"of", "about"}, "concentrate": {"on", "upon"}, "depend": {"on", "upon"}, "rely": {"on", "upon"}, "insist": {"on", "upon"}, "live": {"on", "in", "at", "with"}, "pity": {"for", "on"}, "pleased": {"with", "at", "about"}, "prepare": {"for"}, "sorry": {"for", "about"}, "sure": {"of", "about"}, "certain": {"of", "about"}, "tired": {"of", "from"}, "known": {"to", "for", "as"}, "famous": {"for"}, "good": {"at", "for", "to"}, "kind": {"to"}, "cause": {"of", "for"}, "need": {"for", "of"}, "hope": {"for", "of"}, "laugh": {"at", "about"}, "dream": {"of", "about"}, "eager": {"for", "to", "about"}, "useful": {"to", "for"}, "beneficial": {"to", "for"}, "essential": {"for", "to"}, "weak": {"in", "at"}, "quick": {"at", "in"}, "slow": {"at", "in"}, "fail": {"in", "to"}, "expert": {"in", "at"}, "proficient": {"in", "at"}, "ill": {"with", "from"}, "suffer": {"from"}, "remedy": {"for", "against"}, "sympathy": {"for", "with"}, "satisfied": {"with", "by"}, "vexed": {"with", "at"}, "disgusted": {"with", "at", "by"}, "amazed": {"at", "by"}, "astonished": {"at", "by"}, "popular": {"with", "among"}, "protect": {"from", "against"}, "guard": {"against", "from"}, "warn": {"against", "of", "about"}, "accompanied": {"by", "with"}, "divide": {"into", "between", "among"}, "charge": {"with", "for"}, "comment": {"on", "upon"}, "congratulate": {"on", "upon"}, "enter": {"into"}, "ambitious": {"of", "for"}, "attend": {"to", "on"}, "boast": {"of", "about"}, "born": {"of", "to", "in"}, "confident": {"of", "in", "about"}, "differ": {"from", "with"}, "distinguish": {"between", "from"}, "doubtful": {"of", "about"}, "engaged": {"in", "to"}, "excel": {"in", "at"}, "familiar": {"with", "to"}, "hopeful": {"of", "about"}, "interfere": {"with", "in"}, "negligent": {"of", "in"}, "obliged": {"to", "for"}, "opposite": {"to", "of"}, "part": {"with", "from"}, "preside": {"over", "at"}, "provide": {"for", "with"}, "quarrel": {"with", "about", "over"}, "sensitive": {"to", "about"}, "thirst": {"for", "after"}, "wait": {"for", "on"}, "alien": {"to", "from"}, "appeal": {"to", "for"}, "aspire": {"to", "after"}, "averse": {"to", "from"}, "apologise": {"for", "to"}, "compete": {"with", "against", "for", "in"}, "consist": {"of", "in"}, "abstain": {"from"}, "full": {"of"}, "rich": {"in"}, "short": {"of"}, "pleased2": set()}
for ph in PP:
    m = ph.split(' (')
    head = m[0].split()
    word, prep = ' '.join(head[:-1]), head[-1]
    ctx = (' (' + m[1]) if len(m) > 1 else ''
    bad = ALT.get(head[0], set()) | {prep}
    ds = pick(PREPS, 3, lambda d: d in bad)
    add(CH, f"Choose the appropriate preposition: {word} ___{ctx}", prep, ds, f"সঠিক: {word} {prep}{ctx}।")
SPP = [("He is good ___ mathematics.", "at", ["in", "on", "with"]), ("I have been living here ___ 2015.", "since", ["for", "from", "at"]), ("He was born ___ 1971.", "in", ["on", "at", "by"]), ("He was born ___ 16 December.", "on", ["in", "at", "by"]), ("We will meet ___ 5 pm.", "at", ["in", "on", "by"]), ("He divided the mango ___ the two brothers.", "between", ["among", "with", "in"]), ("Divide the sweets ___ the children.", "among", ["between", "with", "in"]), ("The cat jumped ___ the river.", "into", ["in", "on", "at"]), ("He is ill ___ fever.", "with", ["of", "from", "by"]), ("The book is ___ the table.", "on", ["in", "at", "into"]), ("He travels ___ bus.", "by", ["in", "on", "with"]), ("He cut the bread ___ a knife.", "with", ["by", "from", "of"]), ("The letter was written ___ Rahim.", "by", ["with", "from", "of"]), ("He walked ___ the road.", "along", ["on", "at", "by"]), ("The plane flew ___ the clouds.", "above", ["on", "in", "at"]), ("He hid ___ the door.", "behind", ["at", "in", "on"]), ("The thief ran ___ the police.", "from", ["of", "by", "with"]), ("He has been ill ___ a week.", "for", ["since", "from", "at"]), ("She is sitting ___ me.", "beside", ["besides", "at", "on"]), ("___ English, he knows French.", "Besides", ["Beside", "Without", "Except"]), ("All went ___ Rahim.", "except", ["accept", "besides", "with"]), ("The work must be finished ___ Friday.", "by", ["till", "since", "in"]), ("He waited ___ evening.", "till", ["by", "since", "for"]), ("Water boils ___ 100 degrees Celsius.", "at", ["in", "on", "by"]), ("He is junior ___ me by two years.", "to", ["than", "from", "of"])]
for q, a, ds in SPP: add(CH, f"Fill in the blank with an appropriate preposition: {q}", a, ds, f"সঠিক preposition: {a}।")

# ---------- GROUP VERBS (phrasal) ----------
CH = 'Group Verbs'
GVB = [("look after", "take care of"), ("put off", "postpone"), ("give up", "abandon"), ("carry on", "continue"), ("bring up", "rear"), ("call off", "cancel"), ("look into", "investigate"), ("turn down", "reject"), ("set out", "start a journey"), ("come across", "meet by chance"), ("take after", "resemble"), ("put up with", "tolerate"), ("run out of", "have no more left"), ("look down upon", "despise"), ("give in", "surrender"), ("break down", "stop working"), ("look for", "search"), ("look up to", "respect"), ("make up one's mind", "decide"), ("put out", "extinguish"), ("go through", "examine carefully"), ("look forward to", "expect with pleasure"), ("get rid of", "free oneself from"), ("call on", "visit"), ("break out", "start suddenly (war, fire)"), ("hold on", "wait"), ("set up", "establish"), ("pass away", "die"), ("turn up", "appear"), ("find out", "discover"), ("blow up", "explode"), ("keep up with", "stay level with"), ("leave out", "omit"), ("make out", "understand"), ("go off", "explode"), ("take off", "leave the ground"), ("call for", "demand"), ("stand by", "support"), ("bring about", "cause to happen"), ("come of age", "become an adult"), ("give away", "distribute"), ("see off", "say goodbye at departure"), ("throw away", "discard"), ("put on", "wear"), ("fall out", "quarrel"), ("back out", "withdraw"), ("cut down", "reduce"), ("look over", "examine"), ("pull down", "demolish"), ("bear with", "tolerate patiently")]
GM = [m for _, m in GVB]
SYN = [{"tolerate", "tolerate patiently"}, {"explode", "start suddenly (war, fire)"}, {"examine carefully", "examine", "investigate"}, {"abandon", "throw away", "discard", "withdraw"}, {"surrender", "give in"}, {"search", "discover"}, {"cancel", "reject", "postpone"}]
def gs(a, b): return a == b or any(a in g and b in g for g in SYN)
for g, m in GVB:
    add(CH, f"What is the meaning of '{g}'?", m, pick(GM, 3, lambda d: gs(d, m)), f"'{g}' = {m}।")
for g, m in R.sample(GVB, 30):
    add(CH, f"Which group verb means '{m}'?", g, pick([x for x, y in GVB if not gs(y, m)], 3), f"'{g}' = {m}।")

# ---------- ADVERB ----------
CH = 'Adverb'
ADV = [("He works ___ . (hard)", "hard", ["hardly", "harder than", "hardness"], "'hard' (কঠোরভাবে) নিজেই adverb; hardly = খুব কম।"), ("I can ___ hear you. (hard)", "hardly", ["hard", "harder", "hardness"], "hardly = প্রায় না।"), ("He came ___ . (late)", "late", ["lately", "later than", "latest"], "late = দেরিতে।"), ("I have not seen him ___ . (late)", "lately", ["late", "later", "latest"], "lately = সম্প্রতি।"), ("She sings ___ . (good)", "well", ["good", "goodly", "better than"], "good-এর adverb 'well'।"), ("He drives ___ . (careful)", "carefully", ["careful", "carefulness", "care"], "ক্রিয়াকে বিশেষিত করতে adverb।"), ("The baby is sleeping ___ . (peaceful)", "peacefully", ["peaceful", "peace", "peacefuly"], "-ly যোগে adverb।"), ("She is ___ beautiful. (very/much)", "very", ["much", "more", "too much"], "positive adjective-এর আগে very।"), ("He is ___ better now. (very/much)", "much", ["very", "too", "so"], "comparative-এর আগে much।"), ("He ran ___ fast that he caught the bus.", "so", ["too", "very", "such"], "so ... that।"), ("He is ___ weak to walk.", "too", ["so", "very", "enough"], "too ... to।"), ("He is old ___ to understand.", "enough", ["too", "so", "very"], "adjective + enough।")]
for q, a, ds, e in ADV: add(CH, f"Fill in the blank: {q}", a, ds, e)
AK = [("He walks slowly.", "Adverb of manner"), ("I met him yesterday.", "Adverb of time"), ("She lives here.", "Adverb of place"), ("He often comes late.", "Adverb of frequency"), ("It is very hot.", "Adverb of degree"), ("They fought bravely.", "Adverb of manner"), ("He will come soon.", "Adverb of time"), ("She always smiles.", "Adverb of frequency"), ("Come in.", "Adverb of place"), ("He is too tired.", "Adverb of degree")]
AKS = sorted({k for _, k in AK})
for s_, k in AK:
    w = {"He walks slowly.": "slowly", "I met him yesterday.": "yesterday", "She lives here.": "here", "He often comes late.": "often", "It is very hot.": "very", "They fought bravely.": "bravely", "He will come soon.": "soon", "She always smiles.": "always", "Come in.": "in", "He is too tired.": "too"}[s_]
    add(CH, f"In '{s_}', what kind of adverb is '{w}'?", k, pick(AKS, 3, lambda d: d == k), f"'{w}' — {k}।")

if __name__ == '__main__':
    open('gen/eng9b.txt', 'w').write('\n'.join(OUT) + '\n'); print(len(OUT))
