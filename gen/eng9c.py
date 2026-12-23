# Class 9-10 English Grammar — অংশ ৩: Sentence, Tag, Connectors, it/there, Conditionals, Voice, Narration, Word formation
import random
R = random.Random(912)
OUT = []
def add(ch, q, a, ds, e):
    ds = [d for d in dict.fromkeys(ds) if d != a][:3]
    assert len(ds) == 3, (q, a, ds)
    for x in [q, a, e] + ds: assert '|' not in x, x
    OUT.append('|'.join([ch, q, a] + ds + ['1', e]))
def pick(pool, n, bad=lambda x: False):
    p = [x for x in dict.fromkeys(pool) if not bad(x)]; R.shuffle(p); return p[:n]

# ---------- SENTENCE ----------
CH = 'Sentence'
KS = [("Dhaka is the capital of Bangladesh.", "Assertive"), ("We do not like lies.", "Assertive"), ("Where do you live?", "Interrogative"), ("Did he come yesterday?", "Interrogative"), ("Shut the door.", "Imperative"), ("Please help me.", "Imperative"), ("Do not make a noise.", "Imperative"), ("May you live long!", "Optative"), ("May Allah bless you!", "Optative"), ("Long live Bangladesh!", "Optative"), ("What a beautiful flower it is!", "Exclamatory"), ("How sweet the song is!", "Exclamatory"), ("Alas! He is dead.", "Exclamatory"), ("Let us go out.", "Imperative"), ("The sun sets in the west.", "Assertive"), ("Who is your English teacher?", "Interrogative"), ("Hurrah! We have won the match.", "Exclamatory"), ("Be honest.", "Imperative"), ("Can you swim?", "Interrogative"), ("Would that I were a child again!", "Optative")]
KN = ["Assertive", "Interrogative", "Imperative", "Optative", "Exclamatory"]
for s_, k in KS: add(CH, f"What kind of sentence is this? '{s_}'", k, pick(KN, 3, lambda d: d == k), f"এটি {k} sentence।")
SC = [("He is too weak to walk.", "Simple"), ("Seeing the police, the thief ran away.", "Simple"), ("In spite of his poverty, he is honest.", "Simple"), ("He went to the market to buy fish.", "Simple"), ("I know the man.", "Simple"),
      ("He is so weak that he cannot walk.", "Complex"), ("When the thief saw the police, he ran away.", "Complex"), ("Though he is poor, he is honest.", "Complex"), ("I know the man who came here.", "Complex"), ("If you work hard, you will succeed.", "Complex"), ("He said that he was ill.", "Complex"), ("As he was ill, he could not come.", "Complex"),
      ("He is poor but he is honest.", "Compound"), ("The thief saw the police and ran away.", "Compound"), ("Work hard or you will fail.", "Compound"), ("He was ill, so he could not come.", "Compound"), ("She is rich, yet she is not happy.", "Compound"), ("He came, saw and conquered.", "Compound")]
for s_, k in SC: add(CH, f"Identify the sentence structure: '{s_}'", k, [x for x in ["Simple", "Complex", "Compound", "Optative"] if x != k], {"Simple": "একটি মাত্র finite verb — simple sentence।", "Complex": "principal clause + subordinate clause — complex sentence।", "Compound": "একাধিক স্বাধীন clause coordinating conjunction দিয়ে যুক্ত — compound sentence।"}[k])
TR = [("He is too weak to walk. (Complex)", "He is so weak that he cannot walk.", ["He is very weak and cannot walk.", "He is so weak to walk.", "He is too weak that he cannot walk."]),
 ("Seeing the police, the thief ran away. (Compound)", "The thief saw the police and ran away.", ["When the thief saw the police, he ran away.", "The thief seeing the police and ran away.", "The thief saw the police so ran away."]),
 ("Seeing the police, the thief ran away. (Complex)", "When the thief saw the police, he ran away.", ["The thief saw the police and ran away.", "The thief ran away seeing the police.", "As soon the thief saw the police, ran away."]),
 ("Though he is poor, he is honest. (Simple)", "In spite of his poverty, he is honest.", ["He is poor but he is honest.", "In spite of poor, he is honest.", "Though poverty, he is honest."]),
 ("Though he is poor, he is honest. (Compound)", "He is poor but he is honest.", ["In spite of his poverty, he is honest.", "He is poor and so he is honest.", "He is poor or he is honest."]),
 ("Work hard or you will fail. (Complex)", "If you do not work hard, you will fail.", ["If you work hard, you will fail.", "Unless you do not work hard, you will fail.", "Working hard, you will fail."]),
 ("Work hard or you will fail. (Simple)", "Without working hard, you will fail.", ["By working hard, you will fail.", "If you do not work hard, you will fail.", "Work hard and you will fail."]),
 ("I know the man who came here. (Simple)", "I know the man coming here.", ["I know the man and he came here.", "I know that the man came here.", "I know the man who coming here."]),
 ("As he was ill, he could not come. (Simple)", "Because of his illness, he could not come.", ["He was ill, so he could not come.", "Because he ill, he could not come.", "Being ill, so he could not come."]),
 ("As he was ill, he could not come. (Compound)", "He was ill, so he could not come.", ["Because of his illness, he could not come.", "He was ill but he could not come.", "He was ill or he could not come."]),
 ("He is a good boy. (Negative)", "He is not a bad boy.", ["He is not a good boy.", "He is a not good boy.", "He is never a bad boy."]),
 ("Only Allah can help us. (Negative)", "None but Allah can help us.", ["Nobody can help us.", "Not only Allah can help us.", "Allah cannot help us."]),
 ("He is always punctual. (Negative)", "He is never late.", ["He is not punctual.", "He is always not late.", "He is never punctual."]),
 ("Everybody loves flowers. (Negative)", "There is nobody who does not love flowers.", ["Nobody loves flowers.", "Everybody does not love flowers.", "None loves flowers."]),
 ("He was very glad. (Exclamatory)", "How glad he was!", ["What glad he was!", "How glad was he!", "What a glad he was!"]),
 ("It is a very beautiful bird. (Exclamatory)", "What a beautiful bird it is!", ["How a beautiful bird it is!", "What beautiful a bird it is!", "What a beautiful bird is it!"]),
 ("Everybody wants to be happy. (Interrogative)", "Who does not want to be happy?", ["Does everybody want to be happy?", "Who wants not to be happy?", "Who wants to be happy?"]),
 ("Nobody can do it. (Interrogative)", "Who can do it?", ["Who cannot do it?", "Can nobody do it?", "Can anybody not do it?"]),
 ("He is a fool. (Interrogative)", "Is he not a fool?", ["Is he a fool?", "Is not he a wise?", "Was he not a fool?"]),
 ("Open the door. (Assertive)", "You are requested to open the door.", ["You opened the door.", "The door is opened.", "You are to opened the door."])]
for q, a, ds in TR: add(CH, f"Transform the sentence as directed: {q}", a, ds, f"সঠিক রূপান্তর: {a}")

# ---------- TAG QUESTIONS ----------
CH = 'Tag Question'
TG = []
SUB = [("He", "he", 's'), ("She", "she", 's'), ("They", "they", 'p'), ("We", "we", 'p'), ("You", "you", 'p'), ("Rina", "she", 's'), ("Karim", "he", 's'), ("The boys", "they", 'p'), ("Your brother", "he", 's'), ("It", "it", 's')]
AUXS = [("is", "are", "isn't", "aren't", "busy now"), ("was", "were", "wasn't", "weren't", "at home yesterday"), ("has", "have", "hasn't", "haven't", "finished the work"), ("can", "can", "can't", "can't", "swim"), ("will", "will", "won't", "won't", "come tomorrow"), ("should", "should", "shouldn't", "shouldn't", "help them"), ("had", "had", "hadn't", "hadn't", "left before noon")]
PRS = ['he', 'she', 'they', 'it', 'we', 'you']
NEGF = {"is": "is not", "are": "are not", "was": "was not", "were": "were not", "has": "has not", "have": "have not", "can": "cannot", "will": "will not", "should": "should not", "had": "had not"}
for S, pr, n in SUB:
    for a_s, a_p, ns, np_, rest in R.sample(AUXS, 3):
        if S == 'It' and rest in ('swim', 'help them', 'finished the work', 'left before noon'): continue
        aux = a_s if n == 's' else a_p; neg = ns if n == 's' else np_
        wp = R.choice([x for x in PRS if x != pr])
        if R.random() < 0.5:
            st = f"{S} {aux} {rest}"; ans = f"{neg} {pr}?"; ds = [f"{aux} {pr}?", f"{neg} {wp}?", f"{'doesn' if n == 's' else 'don'}'t {pr}?"]
        else:
            st = f"{S} {NEGF[aux]} {rest}"; ans = f"{aux} {pr}?"; ds = [f"{neg} {pr}?", f"{aux} {wp}?", f"{'does' if n == 's' else 'do'} {pr}?"]
        add(CH, f"Add a suitable tag question: {st}, ___", ans, ds, "বাক্য হ্যাঁ-বোধক হলে tag না-বোধক, না-বোধক হলে হ্যাঁ-বোধক; tag-এ কর্তার সর্বনাম ও একই সাহায্যকারী ক্রিয়া বসে।")
LEX = [("He", "he", "goes to school every day", "doesn't", "does"), ("They", "they", "play football", "don't", "do"), ("Rina", "she", "sings well", "doesn't", "does"), ("You", "you", "like tea", "don't", "do"), ("Karim", "he", "went home early", "didn't", "did"), ("We", "we", "saw the film", "didn't", "did"), ("She", "she", "bought a new dress", "didn't", "did"), ("The boys", "they", "know the answer", "don't", "do")]
for S, pr, vp, neg, pos in LEX:
    wp = R.choice([x for x in PRS if x != pr])
    be = "isn't" if pr in ('he', 'she') else "aren't"
    add(CH, f"Add a suitable tag question: {S} {vp}, ___", f"{neg} {pr}?", [f"{pos} {pr}?", f"{neg} {wp}?", f"{be} {pr}?"], "মূল ক্রিয়ায় সাহায্যকারী ক্রিয়া না থাকলে tag-এ do/does/did বসে।")
SP = [("I am right, ___", "aren't I?", ["am not I?", "isn't I?", "don't I?"], "I am-এর tag: aren't I?"), ("Let's go for a walk, ___", "shall we?", ["will you?", "don't we?", "shan't we?"], "Let's-এর tag: shall we?"), ("Open the window, ___", "will you?", ["shall we?", "don't you?", "won't we?"], "আদেশসূচক বাক্যে tag: will you?"), ("Don't make a noise, ___", "will you?", ["do you?", "shall we?", "don't you?"], "নিষেধসূচকেও will you?"), ("Everybody likes him, ___", "don't they?", ["doesn't he?", "doesn't everybody?", "do they?"], "Everybody/Somebody-র tag-এ they।"), ("Nobody came, ___", "did they?", ["didn't they?", "did he?", "didn't he?"], "Nobody না-বোধক, তাই tag হ্যাঁ-বোধক এবং they।"), ("He never tells a lie, ___", "does he?", ["doesn't he?", "did he?", "isn't he?"], "never না-বোধক, tag হ্যাঁ-বোধক।"), ("She hardly eats rice, ___", "does she?", ["doesn't she?", "is she?", "did she?"], "hardly না-বোধক অর্থ দেয়।"), ("There is a pond near the house, ___", "isn't there?", ["isn't it?", "is there?", "doesn't there?"], "There is-এর tag: isn't there?"), ("Nothing is impossible, ___", "is it?", ["isn't it?", "is there?", "isn't nothing?"], "Nothing না-বোধক, tag-এ it।"), ("Few people know him, ___", "do they?", ["don't they?", "does he?", "doesn't they?"], "Few (প্রায় কেউ না) না-বোধক, tag হ্যাঁ-বোধক।"), ("A few people know him, ___", "don't they?", ["do they?", "doesn't he?", "do he?"], "A few হ্যাঁ-বোধক অর্থ দেয়।"), ("This is your pen, ___", "isn't it?", ["isn't this?", "is it?", "doesn't it?"], "this/that-এর tag-এ it।"), ("These are your books, ___", "aren't they?", ["aren't these?", "are they?", "isn't it?"], "these/those-এর tag-এ they।"), ("He used to live here, ___", "didn't he?", ["usedn't he?", "doesn't he?", "did he?"], "used to-এর tag: didn't।"), ("You had better go now, ___", "hadn't you?", ["didn't you?", "had you?", "wouldn't you?"], "had better-এর tag: hadn't।"), ("I would rather stay home, ___", "wouldn't I?", ["didn't I?", "would I?", "hadn't I?"], "would rather-এর tag: wouldn't।"), ("One should do one's duty, ___", "shouldn't one?", ["should one?", "shouldn't he?", "doesn't one?"], "One-এর tag-এ one।")]
for q, a, ds, e in SP: add(CH, f"Add a suitable tag question: {q}", a, ds, e)

# ---------- CONNECTORS ----------
CH = 'Connectors'
CN = [("___ he was ill, he went to school.", "Although", ["Because", "Since", "So"], "বিপরীত ভাব — Although।"), ("He did not come ___ he was ill.", "because", ["although", "but", "unless"], "কারণ — because।"), ("He worked hard; ___, he failed.", "however", ["therefore", "moreover", "because"], "বিপরীত ফল — however।"), ("He was ill; ___, he could not attend.", "therefore", ["however", "although", "moreover"], "ফল — therefore।"), ("She is intelligent; ___, she is hardworking.", "moreover", ["however", "therefore", "unless"], "অতিরিক্ত তথ্য — moreover।"), ("___ his poverty, he is honest.", "In spite of", ["Although", "Because", "Unless"], "noun phrase-এর আগে In spite of।"), ("You will fail ___ you work hard.", "unless", ["if", "because", "so"], "unless = if not।"), ("Wait here ___ I come back.", "until", ["unless", "since", "though"], "যতক্ষণ না — until।"), ("___ he saw me, he ran away.", "As soon as", ["Unless", "Although", "Despite"], "সঙ্গে সঙ্গে — As soon as।"), ("He is rich, ___ he is not happy.", "but", ["and", "so", "because"], "বিপরীত — but।"), ("He ran fast ___ he could catch the train.", "so that", ["unless", "although", "because of"], "উদ্দেশ্য — so that।"), ("___ the rain, the match was held.", "Despite", ["Although", "Because", "Unless"], "noun-এর আগে Despite।"), ("Walk fast ___ you will miss the bus.", "or", ["and", "but", "so"], "না হলে — or।"), ("He is not only a poet ___ a singer.", "but also", ["and also", "or", "nor"], "not only ... but also।"), ("Neither he ___ his brother came.", "nor", ["or", "and", "but"], "neither ... nor।"), ("Either you ___ Rahim must go.", "or", ["nor", "and", "but"], "either ... or।"), ("It rained heavily, ___ we stayed at home.", "so", ["but", "though", "unless"], "ফল — so।"), ("___ you study, you will pass.", "If", ["Unless", "Though", "Despite"], "শর্ত — If।"), ("He has been ill ___ last week.", "since", ["for", "from", "until"], "since + নির্দিষ্ট সময়।"), ("I will go ___ it rains or not.", "whether", ["if", "unless", "though"], "whether ... or not।"), ("___ the teacher entered, the students stood up.", "When", ["Unless", "Although", "Despite"], "সময় — When।"), ("No sooner had he left ___ it started raining.", "than", ["when", "then", "that"], "No sooner ... than।"), ("Hardly had he reached ___ the train left.", "when", ["than", "then", "so"], "Hardly ... when।"), ("He is as tall ___ his brother.", "as", ["than", "so", "like"], "as ... as।"), ("Take an umbrella ___ it rains.", "in case", ["unless", "although", "despite"], "সম্ভাবনার প্রস্তুতি — in case।")]
for q, a, ds, e in CN: add(CH, f"Fill in the blank with a suitable connector: {q}", a, ds, e)

# ---------- INTRODUCTORY IT & THERE ----------
CH = "Introductory 'it' and 'there'"
IT = [("___ is raining outside.", "It", ["There", "This", "That"], "আবহাওয়া বোঝাতে It।"), ("___ is a book on the table.", "There", ["It", "This", "Here"], "অস্তিত্ব বোঝাতে There।"), ("___ is ten o'clock now.", "It", ["There", "That", "This"], "সময় বোঝাতে It।"), ("___ are many students in the class.", "There", ["It", "They", "Those"], "There are + plural noun।"), ("___ is difficult to learn a language.", "It", ["There", "This", "That"], "to-infinitive কর্তা হলে It দিয়ে শুরু।"), ("___ was once a king.", "There", ["It", "He", "That"], "গল্পের শুরু — There was।"), ("___ is no use crying.", "It", ["There", "This", "That"], "It is no use + -ing।"), ("___ is no point in waiting.", "There", ["It", "That", "This"], "There is no point in + -ing।"), ("___ is five kilometres to the station.", "It", ["There", "That", "This"], "দূরত্ব বোঝাতে It।"), ("___ seems that he is ill.", "It", ["There", "This", "He"], "It seems that ...।"), ("___ is said that he is rich.", "It", ["There", "That", "This"], "It is said that ...।"), ("___ were twenty people at the meeting.", "There", ["It", "They", "These"], "There were + plural।"), ("___ is Monday today.", "It", ["There", "This", "That"], "দিন বোঝাতে It।"), ("___ is no water in the glass.", "There", ["It", "This", "That"], "কিছু নেই — There is no।"), ("___ was Rahim who helped me.", "It", ["There", "That", "He"], "জোর দিতে It was ... who।")]
for q, a, ds, e in IT: add(CH, f"Fill in the blank: {q}", a, ds, e)

# ---------- CONDITIONALS ----------
CH = 'Conditionals'
CP = [("study", "studied", "studied", "you", "pass", "passed", "the exam"), ("rain", "rained", "rained", "it", "stay", "stayed", "at home", ), ("hurry", "hurried", "hurried", "you", "catch", "caught", "the train"), ("work", "worked", "worked", "he", "succeed", "succeeded", ""), ("invite", "invited", "invited", "you", "come", "come", "to the party"), ("have", "had", "had", "I", "buy", "bought", "a car"), ("know", "knew", "known", "I", "tell", "told", "you"), ("see", "saw", "seen", "I", "give", "given", "him the message"), ("leave", "left", "left", "we", "reach", "reached", "on time"), ("practise", "practised", "practised", "she", "win", "won", "the prize")]
for b, p, pp, sub, mv, mpp, obj in CP:
    S3 = {"you": "you", "it": "it", "he": "he", "I": "I", "we": "we", "she": "she"}[sub]
    pres = b + ('s' if sub in ('it', 'he', 'she') and b not in ('have',) else '') if b != 'have' else ('has' if sub in ('he', 'she', 'it') else 'have')
    if b.endswith('y') and sub in ('he', 'she', 'it'): pres = b[:-1] + 'ies'
    main_subj = {"rain": "we", "invite": "I", "have": "I", "know": "I", "see": "I"}.get(b, sub)
    if b == 'rain': c1 = f"If it ___ , we will {mv} {obj}. ({b})"; ans1 = 'rains'; c2 = f"If it ___ , we would {mv} {obj}. ({b})"; c3 = f"If it ___ , we would have {mpp} {obj}. ({b})"
    else:
        ms = main_subj
        c1 = f"If {sub} ___ , {ms} will {mv} {obj}. ({b})".replace(' ,', ',').replace('  ', ' '); ans1 = pres
        c2 = f"If {sub} ___ , {ms} would {mv} {obj}. ({b})".replace(' ,', ',').replace('  ', ' ')
        c3 = f"If {sub} ___ , {ms} would have {mpp} {obj}. ({b})".replace(' ,', ',').replace('  ', ' ')
    c1, c2, c3 = [c.replace(' .', '.') for c in (c1, c2, c3)]
    c1, c2, c3 = [c[0].upper() + c[1:] for c in (c1, c2, c3)]
    add(CH, f"Choose the correct form: {c1}", ans1, [p, 'had ' + pp, 'will ' + b], "First conditional: If + present, main clause-এ will + base।")
    add(CH, f"Choose the correct form: {c2}", p if b != 'have' else 'had', ['had ' + pp, ans1, 'will ' + b], "Second conditional: If + past, main clause-এ would + base।")
    add(CH, f"Choose the correct form: {c3}", 'had ' + pp, [p, ans1, 'would ' + b], "Third conditional: If + past perfect, main clause-এ would have + pp।")
CI = [("If you heat ice, it melts.", "Zero conditional"), ("If it rains, we will stay home.", "First conditional"), ("If I were a bird, I would fly.", "Second conditional"), ("If he had worked hard, he would have passed.", "Third conditional"), ("If you mix red and white, you get pink.", "Zero conditional"), ("If she comes, I will tell her.", "First conditional"), ("If I had money, I would buy a car.", "Second conditional"), ("If they had left early, they would have caught the bus.", "Third conditional"), ("Had I known it, I would have helped you.", "Third conditional"), ("Were I rich, I would help the poor.", "Second conditional")]
CS = ["Zero conditional", "First conditional", "Second conditional", "Third conditional"]
for s_, k in CI: add(CH, f"Identify the type: '{s_}'", k, [x for x in CS if x != k], f"এটি {k}।")
add(CH, "'If I were you' expresses ___.", "an unreal/imaginary situation", ["a real future possibility", "a general truth", "a past fact"], "অবাস্তব কল্পনা — second conditional।")
add(CH, "'Unless you work hard, you will fail.' means ___", "If you do not work hard, you will fail.", ["If you work hard, you will fail.", "Though you work hard, you will fail.", "As you work hard, you will fail."], "unless = if not।")

# ---------- VOICE ----------
CH = 'Voice'
AV = [("write", "wrote", "written", "a letter", "letters"), ("sing", "sang", "sung", "a song", "songs"), ("draw", "drew", "drawn", "a picture", "pictures"), ("eat", "ate", "eaten", "a mango", "mangoes"), ("take", "took", "taken", "a photo", "photos"), ("give", "gave", "given", "a gift", "gifts"), ("speak", "spoke", "spoken", "the truth", None), ("choose", "chose", "chosen", "a leader", "leaders"), ("drive", "drove", "driven", "the car", "cars"), ("break", "broke", "broken", "the window", "windows"), ("see", "saw", "seen", "a tiger", "tigers"), ("do", "did", "done", "the work", None)]
AG = [("Rahim", "Rahim", 's'), ("He", "him", 's'), ("She", "her", 's'), ("They", "them", 'p'), ("We", "us", 'p'), ("I", "me", 'I'), ("My sister", "my sister", 's')]
def act(subj, n, v, tense):
    b, p, pp = v[:3]
    s3 = b + ('es' if b in ('do',) else 's')
    if b == 'do': s3 = 'does'
    if tense == 'pres': return (s3 if n == 's' else b)
    if tense == 'past': return p
    if tense == 'fut': return 'will ' + b
    if tense == 'cont': return ({'s': 'is', 'p': 'are', 'I': 'am'}[n]) + ' ' + (b[:-1] if b.endswith('e') and b not in ('see',) else b) + 'ing'
    if tense == 'perf': return ('has ' if n == 's' else 'have ') + pp
    if tense == 'pastc': return ('was ' if n in ('s', 'I') else 'were ') + (b[:-1] if b.endswith('e') and b not in ('see',) else b) + 'ing'
    if tense == 'pperf': return 'had ' + pp
    if tense == 'can': return 'can ' + b
PAS = {'pres': ('is', 'are'), 'past': ('was', 'were'), 'fut': ('will be', 'will be'), 'cont': ('is being', 'are being'), 'perf': ('has been', 'have been'), 'pastc': ('was being', 'were being'), 'pperf': ('had been', 'had been'), 'can': ('can be', 'can be')}
for v in AV:
    for tense in R.sample(list(PAS), 8):
        subj, ag, n = R.choice(AG)
        pl = v[4] and R.random() < 0.4
        obj = v[4] if pl else v[3]
        A_ = f"{subj} {act(subj, n, v, tense)} {obj}."
        be = PAS[tense][1 if pl else 0]
        O = obj[0].upper() + obj[1:]
        ans = f"{O} {be} {v[2]} by {ag}."
        others = [t for t in PAS if t != tense]
        w1 = f"{O} {PAS[R.choice(others)][1 if pl else 0]} {v[2]} by {ag}."
        w2 = f"{O} {be} {v[1]} by {ag}." if v[1] != v[2] else f"{O} {be} {v[0]} by {ag}."
        w3 = f"{O} {PAS[tense][0 if pl else 1]} {v[2]} by {ag}." if PAS[tense][0] != PAS[tense][1] else f"{O} {be} {v[2]} by {subj if subj != 'I' else 'I'}."
        if w3 == ans: w3 = f"{O} {be} {v[2]} by {subj}." if subj not in ('Rahim', 'My sister') else f"{O} {be} {v[1]} by {ag}."
        if w3 == ans or w3 in (w1, w2): w3 = f"{O} {be} being {v[2]} by {ag}."
        add(CH, f"Change the voice: {A_}", ans, [w1, w2, w3], f"Passive: object + {be} + past participle ({v[2]}) + by + agent।")
VS = [("Who wrote this letter?", "By whom was this letter written?", ["Who was written this letter?", "By whom this letter was written?", "Whom was this letter written by him?"]), ("Open the door.", "Let the door be opened.", ["The door is opened.", "Let the door opened.", "Let open the door."]), ("Do not insult the poor.", "Let not the poor be insulted.", ["Let the poor be not insult.", "The poor are not insulted.", "Do not let the poor insulted."]), ("Everybody loves him.", "He is loved by everybody.", ["He was loved by everybody.", "Him is loved by everybody.", "He is love by everybody."]), ("The news surprised me.", "I was surprised at the news.", ["I was surprised by news.", "I am surprised at the news.", "Me was surprised at the news."]), ("I know him.", "He is known to me.", ["He is known by me.", "He was known to me.", "Him is known to me."]), ("The box contains toys.", "Toys are contained in the box.", ["Toys are contained by the box.", "Toys is contained in the box.", "The box is contained toys."]), ("They made him captain.", "He was made captain by them.", ["Captain was made him by them.", "He is made captain by them.", "He was make captain by them."]), ("People speak English all over the world.", "English is spoken all over the world.", ["English was spoken all over the world.", "English is speak all over the world.", "English are spoken all over the world."]), ("We should respect our teachers.", "Our teachers should be respected by us.", ["Our teachers should respected by us.", "Our teachers should be respect by us.", "Our teachers are respected by us."])]
for q, a, ds in VS: add(CH, f"Change the voice: {q}", a, ds, f"সঠিক passive: {a}")

# ---------- NARRATION ----------
CH = 'Narration'
NS = [("He said, \"I am busy.\"", "He said that he was busy.", ["He said that I was busy.", "He said that he is busy.", "He told that he was busy."]),
 ("She said to me, \"I like you.\"", "She told me that she liked me.", ["She told me that I liked her.", "She said me that she liked me.", "She told me that she likes you."]),
 ("Rahim said, \"I will go home tomorrow.\"", "Rahim said that he would go home the next day.", ["Rahim said that he will go home tomorrow.", "Rahim said that I would go home the next day.", "Rahim said that he would go home yesterday."]),
 ("He said, \"I have finished the work.\"", "He said that he had finished the work.", ["He said that he has finished the work.", "He said that he finished the work.", "He said that I had finished the work."]),
 ("She said, \"I am reading a book now.\"", "She said that she was reading a book then.", ["She said that she is reading a book now.", "She said that she was reading a book now.", "She said that she had read a book then."]),
 ("He said, \"I saw a tiger yesterday.\"", "He said that he had seen a tiger the previous day.", ["He said that he saw a tiger yesterday.", "He said that he had seen a tiger the next day.", "He said that he has seen a tiger the previous day."]),
 ("The teacher said, \"The earth moves round the sun.\"", "The teacher said that the earth moves round the sun.", ["The teacher said that the earth moved round the sun.", "The teacher said that the earth had moved round the sun.", "The teacher told that the earth is moving round the sun."]),
 ("He said to me, \"Where do you live?\"", "He asked me where I lived.", ["He asked me where did I live.", "He asked me where do you live.", "He told me where I lived."]),
 ("She said to him, \"Are you ill?\"", "She asked him if he was ill.", ["She asked him that he was ill.", "She asked him if was he ill.", "She told him if he is ill."]),
 ("He said to me, \"What is your name?\"", "He asked me what my name was.", ["He asked me what was my name.", "He asked me what is your name.", "He told me what my name was."]),
 ("The teacher said to us, \"Do your homework.\"", "The teacher told us to do our homework.", ["The teacher told us that do our homework.", "The teacher said us to do our homework.", "The teacher told us to do your homework."]),
 ("Mother said to me, \"Don't go out.\"", "Mother told me not to go out.", ["Mother told me to not go out.", "Mother told me don't go out.", "Mother said me not to go out."]),
 ("He said, \"Let us go home.\"", "He proposed that they should go home.", ["He told let us go home.", "He proposed that we should go home.", "He said that let them go home."]),
 ("He said, \"Alas! I am undone.\"", "He exclaimed with sorrow that he was undone.", ["He exclaimed with joy that he was undone.", "He said alas that he was undone.", "He exclaimed with sorrow that I was undone."]),
 ("She said, \"May you be happy!\"", "She wished that I might be happy.", ["She wished that I may be happy.", "She said that may I be happy.", "She prayed that I be happy."]),
 ("He said to me, \"Please help me.\"", "He requested me to help him.", ["He requested me to help me.", "He ordered me to help him.", "He requested me that help him."]),
 ("He said, \"I can swim.\"", "He said that he could swim.", ["He said that he can swim.", "He said that I could swim.", "He told that he could swim."]),
 ("She said, \"I may go there.\"", "She said that she might go there.", ["She said that she may go there.", "She said that she might go here.", "She said that I might go there."]),
 ("He said, \"I came here two days ago.\"", "He said that he had come there two days before.", ["He said that he came here two days ago.", "He said that he had come here two days ago.", "He said that he had come there two days after."]),
 ("He said to me, \"Did you see him?\"", "He asked me if I had seen him.", ["He asked me if I saw him.", "He asked me did I see him.", "He asked me if you had seen him."]),
 ("She said, \"What a beautiful scene it is!\"", "She exclaimed that it was a very beautiful scene.", ["She exclaimed that what a beautiful scene it was.", "She said that it is a very beautiful scene.", "She exclaimed what a beautiful scene it is."]),
 ("He said, \"This is my book.\"", "He said that that was his book.", ["He said that this was his book.", "He said that that is my book.", "He said that that was my book."])]
for q, a, ds in NS: add(CH, f"Change the narration: {q}", a, ds, f"সঠিক indirect speech: {a}")
TW = [("now", "then"), ("today", "that day"), ("tomorrow", "the next day"), ("yesterday", "the previous day"), ("here", "there"), ("this", "that"), ("these", "those"), ("ago", "before"), ("tonight", "that night"), ("last night", "the previous night"), ("next week", "the following week"), ("come", "go"), ("thus", "so")]
TWs = [b for _, b in TW]
for a, b in TW: add(CH, f"In indirect speech, '{a}' usually changes to ___.", b, pick(TWs, 3, lambda d: d == b), f"Indirect speech-এ '{a}' → '{b}'।")
TB = [("am/is", "was"), ("are", "were"), ("has/have", "had"), ("will", "would"), ("can", "could"), ("may", "might"), ("shall (future)", "should"), ("did (past simple)", "had + past participle"), ("present continuous", "past continuous"), ("present perfect", "past perfect")]
TBs = [b for _, b in TB]
for a, b in TB: add(CH, f"When the reporting verb is in the past tense, '{a}' in the reported speech changes to ___.", b, pick(TBs, 3, lambda d: d == b), f"{a} → {b}।")
add(CH, "Which reporting verb is used for a question in indirect speech?", "asked", ["told", "said", "exclaimed"], "প্রশ্নবোধক বাক্যে said to → asked।")
add(CH, "Which linker is used for a yes/no question in indirect speech?", "if/whether", ["that", "to", "what"], "হ্যাঁ/না প্রশ্নে if বা whether।")
add(CH, "Which linker is used in indirect speech for an assertive sentence?", "that", ["if", "to", "whether"], "বিবৃতিমূলক বাক্যে that।")
add(CH, "Universal truth in reported speech keeps its ___ tense.", "present", ["past", "past perfect", "future"], "চিরন্তন সত্যের tense বদলায় না।")

# ---------- WORD FORMATION (suffix/prefix) ----------
CH = 'Word Formation'
WF = """able|ability|enable|able|ably;nation|nation|nationalise|national|nationally;strong|strength|strengthen|strong|strongly;beauty|beauty|beautify|beautiful|beautifully;success|success|succeed|successful|successfully;danger|danger|endanger|dangerous|dangerously;wide|width|widen|wide|widely;deep|depth|deepen|deep|deeply;courage|courage|encourage|courageous|courageously;
create|creation|create|creative|creatively;describe|description|describe|descriptive|descriptively;economy|economy|economise|economic|economically;
industry|industry|industrialise|industrial|industrially;glory|glory|glorify|glorious|gloriously;pure|purity|purify|pure|purely;simple|simplicity|simplify|simple|simply;clear|clarity|clarify|clear|clearly;
just|justice|justify|just|justly;real|reality|realise|real|really;regular|regularity|regularise|regular|regularly;familiar|familiarity|familiarise|familiar|familiarly;sympathy|sympathy|sympathise|sympathetic|sympathetically;
memory|memory|memorise|memorable|memorably;critic|criticism|criticise|critical|critically;origin|origin|originate|original|originally;special|speciality|specialise|special|specially;
person|person|personify|personal|personally;terror|terror|terrify|terrible|terribly;horror|horror|horrify|horrible|horribly;sense|sense|sense|sensible|sensibly;
power|power|empower|powerful|powerfully;rich|richness|enrich|rich|richly;
hope|hope|hope|hopeful|hopefully;care|care|care|careful|carefully;peace|peace|pacify|peaceful|peacefully;
honour|honour|honour|honourable|honourably;child|childhood|_|childish|childishly;friend|friendship|befriend|friendly|_;danger2|_|_|_|_;
attract|attraction|attract|attractive|attractively;act|action|act|active|actively;educate|education|educate|educational|educationally;inform|information|inform|informative|informatively;
prosper|prosperity|prosper|prosperous|prosperously;humble|humility|humble|humble|humbly;wise|wisdom|_|wise|wisely;free|freedom|free|free|freely;
high|height|heighten|high|highly;long|length|lengthen|long|_;broad|breadth|broaden|broad|broadly;fertile|fertility|fertilise|fertile|_;
able2|_|_|_|_;apply|application|apply|applicable|_;compare|comparison|compare|comparative|comparatively;
necessary|necessity|necessitate|necessary|necessarily;danger3|_|_|_|_;please|pleasure|please|pleasant|pleasantly"""
FAM = [x.split('|') for x in WF.replace('\n', '').split(';') if not x.split('|')[0][-1].isdigit()]
POSN = {1: 'noun', 2: 'verb', 3: 'adjective', 4: 'adverb'}
for f in FAM:
    root = f[0]
    for i in (1, 2, 3, 4):
        a = f[i]
        if a == '_' or a == root: continue
        others = [x for j, x in enumerate(f[1:], 1) if j != i and x not in ('_', a)]
        if len(set(others)) < 2: continue
        fake = {1: root + 'ism', 2: root + 'ify', 3: root + 'ous', 4: root + 'ally'}[i]
        ds = list(dict.fromkeys(others + [fake]))
        ds = [d for d in ds if d != a]
        if len(ds) < 3: ds.append(root + 'ive' if i != 3 else root + 'ize')
        add(CH, f"What is the {POSN[i]} form of '{root}'?", a, ds[:3], f"'{root}' — noun: {f[1]}, verb: {f[2]}, adjective: {f[3]}, adverb: {f[4]}".replace('_', '—') + "।")
PRE = [("honest", "dishonest"), ("possible", "impossible"), ("legal", "illegal"), ("regular", "irregular"), ("happy", "unhappy"), ("literate", "illiterate"), ("patient", "impatient"), ("responsible", "irresponsible"), ("like", "dislike"), ("agree", "disagree"), ("polite", "impolite"), ("logical", "illogical"), ("mature", "immature"), ("relevant", "irrelevant"), ("appear", "disappear"), ("able", "unable"), ("known", "unknown"), ("perfect", "imperfect"), ("moral", "immoral"), ("correct", "incorrect"), ("complete", "incomplete"), ("sense", "nonsense"), ("obey", "disobey"), ("fair", "unfair"), ("accurate", "inaccurate")]
PFX = ["un", "in", "im", "il", "ir", "dis", "non", "mis"]
for b, ng in PRE:
    pf = ng[:len(ng) - len(b)]
    ds = [p + b for p in PFX if p != pf and not (b == 'able' and p == 'dis') and not (b == 'like' and p == 'un')]
    ds = pick(ds, 3)
    add(CH, f"Which word is the correct negative (opposite) form of '{b}'?", ng, ds, f"'{b}'-এর বিপরীত '{ng}' (prefix '{pf}-')।")

if __name__ == '__main__':
    open('gen/eng9c.txt', 'w').write('\n'.join(OUT) + '\n'); print(len(OUT))
