# Class 9-10 English Grammar (NCTB 2026) — প্রশ্ন জেনারেটর, অংশ ১
import random
R = random.Random(910)
OUT = []
def add(ch, q, a, ds, e):
    ds = [d for d in dict.fromkeys(ds) if d != a][:3]
    assert len(ds) == 3, (q, a, ds)
    for x in [q, a, e] + ds: assert '|' not in x, x
    OUT.append('|'.join([ch, q, a] + ds + ['1', e]))
def pick(pool, n, bad=lambda x: False):
    p = [x for x in dict.fromkeys(pool) if not bad(x)]; R.shuffle(p); return p[:n]

# ---------- NOUN ----------
CH = 'Noun'
PL = """child children childs childrens;man men mans mens;woman women womans womens;foot feet foots feets;tooth teeth tooths teeths;goose geese gooses geeses;mouse mice mouses mices;ox oxen oxes oxs;louse lice louses lices;sheep sheep sheeps sheepes;deer deer deers deeres;fish fish fishs fishes_x;
crisis crises crisises crisiss;analysis analyses analysises analysiss;thesis theses thesises thesiss;basis bases basises basiss;hypothesis hypotheses hypothesises hypothesiss;oasis oases oasises oasiss;axis axes axises axiss;
phenomenon phenomena phenomenons phenomenas;criterion criteria criterions criterias;datum data datums datas;medium media mediums_x mediumes;curriculum curricula curriculums_x curriculae;memorandum memoranda memorandums_x memorandae;
radius radii radiuses_x radiis;stimulus stimuli stimuluses stimulis;syllabus syllabi_x syllabuss syllabies;alumnus alumni alumnuses alumnis;fungus fungi_x funguss fungies;nucleus nuclei nucleuses nucleis;
formula formulae_x formulaes formulas_x;
knife knives knifes knivs;wife wives wifes wivs;leaf leaves leafs leafes;thief thieves thiefs thiefes;half halves halfs halfes;wolf wolves wolfs wolfes;loaf loaves loafs loafes;shelf shelves shelfs shelfes;calf calves calfs calfes;life lives lifes livs;
roof roofs rooves roofes;chief chiefs chieves chiefes;proof proofs prooves proofes;belief beliefs believes_x beliefes;cliff cliffs clives cliffes;safe safes saves_x safs;
hero heroes heros heroies;potato potatoes potatos potatoies;tomato tomatoes tomatos tomatoies;mango mangoes_x mangos_x mangoies;echo echoes echos echoies;
photo photos photoes photoies;piano pianos pianoes pianoies;radio radios radioes radioies;kilo kilos kiloes kiloies;studio studios studioes studioies;
baby babies babys babyes;lady ladies ladys ladyes;city cities citys cityes;story stories storys storyes;boy boys boies boyes;day days daies dayes;key keys keies keyes;toy toys toies toyes;
box boxes boxs boxies;church churches churchs churchies;bus buses buss busies;glass glasses glasss glassies;brush brushes brushs brushies;
son-in-law sons-in-law son-in-laws sons-in-laws;passer-by passers-by passer-bys passers-bys;commander-in-chief commanders-in-chief commander-in-chiefs commanders-in-chiefs;mother-in-law mothers-in-law mother-in-laws mothers-in-laws;
man-servant men-servants man-servants men-servant;woman-doctor women-doctors woman-doctors women-doctor;
spoonful spoonfuls spoonsful spoonfuls_x;handful handfuls handsful handfulls"""
for ent in PL.replace('\n', '').split(';'):
    w = ent.split()
    s, p = w[0], w[1]
    if p.endswith('_x'): continue
    wr = [x for x in w[2:] if '_' not in x]
    extra = [s + 's', s + 'es', p + 's', s + 'ies', p + 'es']
    ds = pick(wr + extra, 3, lambda d: d in (p, s) or d in w and d.endswith('_x'))
    ds = [d for d in wr if d not in (p,)][:3] + [d for d in ds if d not in wr]
    add(CH, f"What is the plural form of '{s}'?", p, ds, f"'{s}'-এর বহুবচন '{p}'।")
    if s != p and p not in ('axes', 'bases') and R.random() < 0.6:
        sd = [x for x in [s + 's', p.rstrip('s'), p[:-1] if p.endswith('s') else p + 'e', s[:-1] if len(s) > 3 else s + 'e'] if x not in (s, p)]
        sd = list(dict.fromkeys(sd))
        if len(sd) >= 3: add(CH, f"What is the singular form of '{p}'?", s, sd, f"'{p}' হলো '{s}'-এর বহুবচন।")
GEN = """actor actress;author authoress;bachelor spinster;bridegroom bride;bull cow;cock hen;count countess;drake duck;duke duchess;emperor empress;father-in-law mother-in-law;fox vixen;gentleman lady;god goddess;heir heiress;hero heroine;horse mare;host hostess;husband wife;king queen;lad lass;landlord landlady;lion lioness;lord lady;manager manageress;master mistress;monk nun;nephew niece;poet poetess;priest priestess;prince princess;sir madam;son daughter;stag hind;steward stewardess;tiger tigress;uncle aunt;waiter waitress;widower widow;wizard witch;ram ewe;gander goose;peacock peahen;he-goat she-goat;milkman milkmaid;sultan sultana;czar czarina;signor signora"""
GEN = [g.split() for g in GEN.split(';')]
FEM = [f for _, f in GEN]
for m, f in GEN:
    ds = pick([m + 'ess', m + 'ine', m + 'a'] + FEM, 3, lambda d: d == f or d == m)
    add(CH, f"What is the feminine gender of '{m}'?", f, ds, f"'{m}' (পুংলিঙ্গ) — '{f}' (স্ত্রীলিঙ্গ)।")
for m, f in R.sample(GEN, 25):
    ds = pick([x for x, _ in GEN], 3, lambda d: d == m)
    add(CH, f"What is the masculine gender of '{f}'?", m, ds, f"'{f}'-এর পুংলিঙ্গ '{m}'।")
COMMON = ['teacher', 'child', 'student', 'doctor', 'cousin', 'friend', 'parent', 'baby', 'person', 'servant', 'enemy', 'pupil', 'neighbour', 'orphan', 'relative', 'singer']
NEUT = ['book', 'table', 'chair', 'pen', 'house', 'tree', 'river', 'stone', 'bag', 'window', 'road', 'clock']
GW = [m for m, _ in GEN] + FEM
for w in COMMON:
    add(CH, f"Which of the following is a common gender noun?", w, pick(GW, 2) + pick(NEUT, 1), f"'{w}' দিয়ে পুরুষ বা নারী উভয়কে বোঝায়, তাই এটি common gender।")
for w in NEUT:
    add(CH, f"Which of the following is a neuter gender noun?", w, pick(GW, 2) + pick(COMMON, 1), f"'{w}' জড়বস্তু, তাই neuter gender।")
UNC = ['information', 'furniture', 'advice', 'luggage', 'baggage', 'news', 'scenery', 'equipment', 'knowledge', 'machinery', 'poetry', 'traffic', 'homework', 'jewellery', 'rice', 'water', 'milk', 'honesty', 'happiness', 'weather', 'money', 'evidence', 'research', 'progress', 'bread', 'sugar', 'oil', 'gold', 'music', 'courage']
CNT = ['chair', 'apple', 'book', 'tree', 'student', 'car', 'idea', 'pen', 'house', 'river', 'bottle', 'letter', 'egg', 'cup', 'bag', 'shoe', 'coin', 'flower', 'lesson', 'table']
for u in UNC:
    add(CH, "Which of the following is an uncountable noun?", u, pick(CNT, 3), f"'{u}' গণনা করা যায় না (uncountable), তাই সাধারণত এর বহুবচন বা আগে a/an বসে না।")
for c in CNT[:15]:
    add(CH, "Which of the following is a countable noun?", c, pick(UNC, 3), f"'{c}' গণনা করা যায় (countable)।")
for u in ['information', 'furniture', 'advice', 'luggage', 'scenery', 'equipment', 'machinery', 'poetry', 'homework', 'jewellery', 'baggage', 'knowledge']:
    add(CH, f"Which is correct?", f"some {u}", [f"a {u}", f"an {u}s" if u[0] in 'aeiou' else f"a {u}s", f"many {u}s"], f"'{u}' uncountable, তাই a/an বা -s বসে না; 'some {u}' সঠিক।")
COL = [('cattle', 'herd'), ('bees', 'swarm'), ('sheep', 'flock'), ('fish', 'shoal'), ('wolves', 'pack'), ('lions', 'pride'), ('ships', 'fleet'), ('soldiers', 'troop'), ('stars', 'galaxy'), ('grapes', 'bunch'), ('keys', 'bunch'), ('flowers', 'bouquet'), ('thieves', 'gang'), ('players', 'team'), ('singers', 'choir'), ('judges', 'bench'), ('mountains', 'range'), ('islands', 'group'), ('books', 'library'), ('cards', 'pack'), ('birds', 'flock'), ('people', 'crowd'), ('ants', 'colony'), ('puppies', 'litter'), ('arrows', 'quiver'), ('directors', 'board'), ('elephants', 'herd'), ('locusts', 'swarm'), ('stairs', 'flight'), ('rioters', 'mob')]
CW = sorted({c for _, c in COL})
for th, c in COL:
    ok = {cc for t2, cc in COL if t2 == th}
    add(CH, f"Fill in the blank with a suitable collective noun: a ___ of {th}", c, pick(CW, 3, lambda d: d in ok or d in ('group','crowd','bunch','team','colony','pack') or (th=='sheep' and d=='herd') or (th=='birds' and d=='flight')), f"a {c} of {th} — collective noun।")
KIND = [("Dhaka", "Proper noun"), ("Rabindranath", "Proper noun"), ("the Padma", "Proper noun"), ("Bangladesh", "Proper noun"), ("Friday", "Proper noun"), ("boy", "Common noun"), ("city", "Common noun"), ("river", "Common noun"), ("teacher", "Common noun"), ("team", "Collective noun"), ("class", "Collective noun"), ("army", "Collective noun"), ("committee", "Collective noun"), ("family", "Collective noun"), ("gold", "Material noun"), ("water", "Material noun"), ("iron", "Material noun"), ("cotton", "Material noun"), ("silver", "Material noun"), ("honesty", "Abstract noun"), ("childhood", "Abstract noun"), ("kindness", "Abstract noun"), ("freedom", "Abstract noun"), ("wisdom", "Abstract noun"), ("beauty", "Abstract noun"), ("youth", "Abstract noun"), ("happiness", "Abstract noun")]
KN = ["Proper noun", "Common noun", "Collective noun", "Material noun", "Abstract noun"]
for w, k in KIND:
    add(CH, f"What kind of noun is '{w}'?", k, pick(KN, 3, lambda d: d == k), f"'{w}' একটি {k}।")
ABS = [('child', 'childhood'), ('wise', 'wisdom'), ('brave', 'bravery'), ('free', 'freedom'), ('young', 'youth'), ('true', 'truth'), ('poor', 'poverty'), ('long', 'length'), ('strong', 'strength'), ('high', 'height'), ('deep', 'depth'), ('wide', 'width'), ('friend', 'friendship'), ('king', 'kingdom'), ('slave', 'slavery'), ('hero', 'heroism'), ('honest', 'honesty'), ('kind', 'kindness'), ('able', 'ability'), ('decide', 'decision'), ('die', 'death'), ('grow', 'growth'), ('think', 'thought'), ('serve', 'service'), ('believe', 'belief'), ('choose', 'choice'), ('please', 'pleasure'), ('fly', 'flight'), ('see', 'sight'), ('move', 'movement')]
AW = [a for _, a in ABS]
for b, a in ABS:
    add(CH, f"What is the abstract noun form of '{b}'?", a, pick(AW, 2, lambda d: d == a) + [b + 'ness' if b + 'ness' != a else b + 'ment'], f"'{b}' → '{a}' (abstract noun)।")
POSS = [("the book of Rahim", "Rahim's book"), ("the toys of the children", "the children's toys"), ("the hostel of the girls", "the girls' hostel"), ("the tail of the cat", "the cat's tail"), ("the house of my brother-in-law", "my brother-in-law's house"), ("the caps of the boys", "the boys' caps"), ("the shop of Karim and Rahim (one shop)", "Karim and Rahim's shop"), ("the cars of men", "men's cars"), ("the poems of Keats", "Keats's poems"), ("the room of the ladies", "the ladies' room")]
for ph, a in POSS:
    s1 = a.replace("'s", "s'") if "'s" in a else a.replace("s'", "'s")
    s2 = a.replace("'", "")
    s3 = a.replace("'s", "") + "'s" if "'s" in a else a.replace("s'", "s's")
    add(CH, f"Choose the correct possessive form of '{ph}':", a, [s1, s2, s3], f"সঠিক possessive রূপ: {a}।")

# ---------- PRONOUN ----------
CH = 'Pronoun'
P = [('I', 'me', 'my', 'mine', 'myself'), ('we', 'us', 'our', 'ours', 'ourselves'), ('you', 'you', 'your', 'yours', 'yourself'), ('he', 'him', 'his', 'his', 'himself'), ('she', 'her', 'her', 'hers', 'herself'), ('they', 'them', 'their', 'theirs', 'themselves'), ('it', 'it', 'its', 'its', 'itself')]
SUBJ = {'I': ('I', 'am'), 'we': ('We', 'are'), 'he': ('He', 'is'), 'she': ('She', 'is'), 'they': ('They', 'are')}
for s, o, pa, pp, rf in P:
    if s in ('you', 'it'): continue
    Sv, be = SUBJ[s]
    allrf = [x[4] for x in P]
    for v in ['hurt', 'cut', 'enjoyed', 'introduced', 'blamed']:
        if v == 'enjoyed' and s == 'it': continue
        add(CH, f"{Sv} {v} ___ {'at the party' if v=='enjoyed' else 'while working' if v in ('hurt','cut') else 'to the guests' if v=='introduced' else 'for the mistake'}.", rf, pick(allrf, 2, lambda d: d == rf) + [x for x in [pa + 'self', o + 'self', s.lower() + 'self', rf[:-4] + 'selves' if rf.endswith('self') else rf[:-6] + 'self'] if x != rf][:1], f"কর্তা '{s}' নিজের ওপর কাজ করলে reflexive '{rf}' বসে।")
    if pp != pa:
        add(CH, f"This pen is not yours. It is ___ (belongs to {o}).", pp, [x for x in dict.fromkeys([pa, o, s, rf]) if x != pp], f"Noun ছাড়া বসলে possessive pronoun '{pp}' বসে; '{pa}' (possessive adjective) এর পরে noun লাগে।")
    add(CH, f"Rina and ___ went to the market. (use the correct form of '{s}')" if s in ('he','she','I','we','they') else "", s, [x for x in dict.fromkeys([o, pa, pp, rf]) if x != s], f"কর্তার স্থানে subjective form '{s}' বসে।")
    add(CH, f"The teacher praised ___ and Rina. (use the correct form of '{s}')", o, [x for x in dict.fromkeys([s, pa, pp, rf]) if x != o], f"কর্মের স্থানে objective form '{o}' বসে।")
OUT[:] = [x for x in OUT if x.split('|')[1]]
REL = [("The man ___ came here yesterday is my uncle.", "who", ["which", "whose", "whom"]), ("This is the book ___ I bought yesterday.", "which", ["who", "whom", "whose"]), ("The boy ___ father is a doctor is my friend.", "whose", ["who", "which", "whom"]), ("The girl ___ you met is my sister.", "whom", ["which", "whose", "what"]), ("He is the best player ___ I have ever seen.", "that", ["which", "whose", "what"]), ("I know ___ you want.", "what", ["which", "who", "whose"]), ("The house ___ roof is red belongs to Karim.", "whose", ["which", "who", "whom"]), ("The pen ___ is on the table is mine.", "which", ["who", "whom", "whose"]), ("All ___ glitters is not gold.", "that", ["which", "what", "who"]), ("Those ___ work hard succeed.", "who", ["which", "whose", "whom"]), ("This is the person to ___ I gave the money.", "whom", ["who", "which", "that"]), ("I have lost the watch ___ my father gave me.", "that", ["who", "whom", "what"]), ("He did ___ he was told.", "what", ["which", "who", "that"]), ("The student ___ answers are correct will get a prize.", "whose", ["which", "who", "whom"]), ("Who ___ has common sense will do this?", "that", ["who", "which", "whom"])]
for q, a, ds in REL:
    add(CH, f"Fill in the blank with a suitable relative pronoun: {q}", a, ds, f"এখানে '{a}' সঠিক relative pronoun।")
MISC = [("Each of the boys has done ___ homework.", "his", ["their", "its", "theirs"], "Each একবচন, তাই 'his'।"), ("Between you and ___, he is not honest.", "me", ["I", "my", "mine"], "Preposition-এর পরে objective 'me'।"), ("It is ___ who am to blame.", "I", ["me", "my", "mine"], "'It is ___ who am' — ক্রিয়া 'am', তাই 'I'।"), ("(Formal English) He is taller than ___.", "I", ["me", "my", "mine"], "than-এর পরে উহ্য ক্রিয়া (than I am), তাই 'I'।"), ("Let ___ go.", "us", ["we", "our", "ours"], "Let-এর পরে objective 'us'।"), ("The cat licked ___ paw.", "its", ["it's", "it", "itself"], "Possessive 'its' (apostrophe ছাড়া); it's = it is।"), ("This is a friend of ___.", "mine", ["me", "my", "I"], "'a friend of mine' — double possessive।"), ("You and ___ are friends.", "I", ["me", "my", "mine"], "কর্তার অংশ, তাই 'I'।"), ("They love each ___.", "other", ["another", "others", "one"], "দুইজনের মধ্যে পারস্পরিক — each other।"), ("The two sisters help ___ .", "each other", ["themself", "one another's", "theirs"], "দুইজনের ক্ষেত্রে each other।")]
for q, a, ds, e in MISC: add(CH, f"Fill in the blank: {q}", a, ds, e)

# ---------- ADJECTIVE (degrees) ----------
CH = 'Adjective'
ADJ = """tall taller tallest;short shorter shortest;long longer longest;strong stronger strongest;young younger youngest;old older oldest;fast faster fastest;small smaller smallest;great greater greatest;cold colder coldest;kind kinder kindest;rich richer richest;poor poorer poorest;cheap cheaper cheapest;clean cleaner cleanest;bright brighter brightest;deep deeper deepest;
large larger largest;wise wiser wisest;brave braver bravest;fine finer finest;nice nicer nicest;safe safer safest;wide wider widest;
big bigger biggest;hot hotter hottest;thin thinner thinnest;fat fatter fattest;wet wetter wettest;sad sadder saddest;red redder reddest;
happy happier happiest;easy easier easiest;busy busier busiest;heavy heavier heaviest;dirty dirtier dirtiest;early earlier earliest;pretty prettier prettiest;lazy lazier laziest;funny funnier funniest;angry angrier angriest;
good better best;bad worse worst;many more most;much more most;little less least;far farther farthest;
beautiful more_beautiful most_beautiful;important more_important most_important;difficult more_difficult most_difficult;expensive more_expensive most_expensive;interesting more_interesting most_interesting;careful more_careful most_careful;famous more_famous most_famous;intelligent more_intelligent most_intelligent;dangerous more_dangerous most_dangerous;comfortable more_comfortable most_comfortable;honest more_honest most_honest;useful more_useful most_useful;popular more_popular most_popular;modern more_modern most_modern;
free freer freest;true truer truest"""
ADJ = [[w.replace('_', ' ') for w in a.split()] for a in ADJ.replace('\n', '').split(';')]
def wrongc(b, c):
    w = {b + 'er', ('more ' + b) if not b.endswith('y') else b + 'yer', b + 'r', 'more ' + c, b[:-1] + 'ier' if b.endswith('y') else b + b[-1] + 'er'}
    return [x for x in w if x != c]
def wrongs(b, s):
    w = {b + 'est', ('most ' + b) if not b.endswith('y') else b + 'yest', b + 'st', 'most ' + s, b[:-1] + 'iest' if b.endswith('y') else b + b[-1] + 'est'}
    return [x for x in w if x != s]
for b, c, s in ADJ:
    if b in ('many', 'much'):
        add(CH, f"What is the comparative degree of '{b}'?", c, ['manier' if b == 'many' else 'mucher', 'most', 'mor'], f"'{b}' → '{c}' → '{s}'।"); continue
    add(CH, f"What is the comparative degree of '{b}'?", c, pick(wrongc(b, c), 3), f"'{b}' → '{c}' → '{s}'।")
    add(CH, f"What is the superlative degree of '{b}'?", s, pick(wrongs(b, s), 3), f"'{b}' → '{c}' → '{s}'।")
for b, c, s in R.sample([a for a in ADJ if a[0] not in ('many', 'much', 'little', 'far')], 40):
    add(CH, f"This one is ___ than that one. ({b})", c, [s, b, ('more ' + c) if not c.startswith('more') else b + 'er'], f"দুইয়ের তুলনায় comparative '{c}' বসে।")
    add(CH, f"This one is the ___ of all. ({b})", s, [c, b, ('most ' + s) if not s.startswith('most') else b + 'est'], f"সবার মধ্যে তুলনায় superlative '{s}' বসে।")
for b, c, s in R.sample([a for a in ADJ if a[0] not in ('many', 'much', 'little', 'far', 'good', 'bad')], 20):
    add(CH, f"This one is as ___ as that one. ({b})", b, [c, s, 'more ' + b if not c.startswith('more') else b + 'er'], "as ... as-এর মাঝে positive degree বসে।")
DGM = [("Superior, inferior, senior, junior, prior — these comparatives are followed by:", "to", ["than", "from", "with"], "এই Latin comparative-এর পরে 'than' নয়, 'to' বসে।"), ("He is senior ___ me.", "to", ["than", "from", "of"], "senior to"), ("This cloth is inferior ___ that one.", "to", ["than", "from", "with"], "inferior to"), ("She is the ___ of the two sisters.", "elder", ["eldest", "older than", "oldest"], "দুইজনের মধ্যে the + comparative; পরিবারে elder।"), ("He is ___ than his brother. (old, age)", "older", ["elder", "eldest", "oldest"], "than-এর সঙ্গে older; elder-এর পরে than বসে না।"), ("Dhaka is ___ than any other city in Bangladesh.", "larger", ["largest", "large", "the largest"], "'than any other' এর সঙ্গে comparative।"), ("No other boy in the class is as tall as Rakib. — Superlative:", "Rakib is the tallest boy in the class.", ["Rakib is taller than any boy in the class.", "Rakib is the taller boy in the class.", "Rakib is most tall boy in the class."], "No other ... as ... as → superlative।"), ("Very few cities in the world are as big as Tokyo. — Comparative:", "Tokyo is bigger than most other cities in the world.", ["Tokyo is bigger than any other city in the world.", "Tokyo is the biggest city in the world.", "Tokyo is as big as other cities in the world."], "Very few → 'than most other'।"), ("Iron is the most useful metal. — Comparative:", "Iron is more useful than any other metal.", ["Iron is more useful than all metal.", "Iron is useful than any other metal.", "Iron is most useful than other metal."], "Superlative → 'than any other' + singular noun।"), ("The ___ you work, the ___ you get.", "harder, more", ["hard, much", "hardest, most", "more hard, many"], "The + comparative ..., the + comparative ...")]
for q, a, ds, e in DGM: add(CH, q, a, ds, e)
OADJ = [("a ___ old man (nice)", "nice"), ]
ORD = [("a ___ table", "beautiful old round wooden", ["old beautiful wooden round", "wooden round old beautiful", "round beautiful wooden old"]), ("a ___ girl", "pretty little Bangladeshi", ["Bangladeshi little pretty", "little Bangladeshi pretty", "pretty Bangladeshi little"]), ("a ___ car", "new red Japanese", ["red new Japanese", "Japanese new red", "red Japanese new"]), ("a ___ bag", "big black leather", ["leather big black", "black leather big", "black big leather"]), ("___ shirts", "two new cotton", ["new two cotton", "cotton two new", "two cotton new"])]
for b, a, ds in ORD: add(CH, f"Choose the correct order of adjectives: {b}", a, ds, "Adjective-এর ক্রম: opinion → size → age → shape → colour → origin → material।")

# ---------- VERB FORMS ----------
CH = 'Verb Forms'
VF = """arise arose arisen;awake awoke awoken;bear bore borne;beat beat beaten;become became become;begin began begun;bend bent bent;bet bet bet;bind bound bound;bite bit bitten;bleed bled bled;blow blew blown;break broke broken;breed bred bred;bring brought brought;build built built;buy bought bought;catch caught caught;choose chose chosen;cling clung clung;come came come;cost cost cost;creep crept crept;cut cut cut;deal dealt dealt;dig dug dug;do did done;draw drew drawn;drink drank drunk;drive drove driven;eat ate eaten;fall fell fallen;feed fed fed;feel felt felt;fight fought fought;find found found;flee fled fled;fling flung flung;fly flew flown;forbid forbade forbidden;forget forgot forgotten;forgive forgave forgiven;freeze froze frozen;get got got;give gave given;go went gone;grind ground ground;grow grew grown;have had had;hear heard heard;hide hid hidden;hit hit hit;hold held held;hurt hurt hurt;keep kept kept;know knew known;lay laid laid;lead led led;leave left left;lend lent lent;let let let;lose lost lost;make made made;mean meant meant;meet met met;pay paid paid;put put put;quit quit quit;read read read;ride rode ridden;ring rang rung;rise rose risen;run ran run;say said said;see saw seen;seek sought sought;sell sold sold;send sent sent;set set set;shake shook shaken;shine shone shone;shoot shot shot;shrink shrank shrunk;shut shut shut;sing sang sung;sink sank sunk;sit sat sat;sleep slept slept;slide slid slid;speak spoke spoken;spend spent spent;spin spun spun;spread spread spread;stand stood stood;steal stole stolen;stick stuck stuck;sting stung stung;strike struck struck;swear swore sworn;sweep swept swept;swim swam swum;swing swung swung;take took taken;teach taught taught;tear tore torn;tell told told;think thought thought;throw threw thrown;tread trod trodden;understand understood understood;wake woke woken;wear wore worn;weave wove woven;weep wept wept;win won won;withdraw withdrew withdrawn;write wrote written;forsee foresaw foreseen;overcome overcame overcome;undertake undertook undertaken;withstand withstood withstood;slay slew slain;tread2 trod trodden"""
VF = [v.split() for v in VF.split(';') if not v.startswith(('forsee', 'tread2'))]
PASTS = [p for _, p, _ in VF]; PPS = [q for _, _, q in VF]
def reg(b): return b + 'd' if b.endswith('e') else b + 'ed'
for b, p, pp in VF:
    w1 = [reg(b), pp if pp != p else b + 'en', b + 's', b + 'ing']
    w1 = [x for x in w1 if x != p]
    add(CH, f"What is the past form of '{b}'?", p, pick(w1, 3), f"{b} – {p} – {pp}")
    w2 = [reg(b), p if p != pp else b + 'en', b + 's', p + 'en' if not p.endswith('en') else b + 'ed']
    w2 = [x for x in w2 if x != pp]
    add(CH, f"What is the past participle form of '{b}'?", pp, pick(w2, 3), f"{b} – {p} – {pp}")
for b, p, pp in R.sample([v for v in VF if v[1] != v[2]], 40):
    add(CH, f"He has already ___ . ({b})", pp, [p, reg(b), b + 's'], f"have/has-এর পরে past participle: {pp}।")
    add(CH, f"They ___ yesterday. ({b})", p, [pp, b + 's', reg(b) if reg(b) not in (p, pp) else b + 'ing'], f"yesterday — past simple: {p}।")
CONF = [("lie (মিথ্যা বলা)", "lied", ["lay", "lain", "laid"], "lie (মিথ্যা বলা) – lied – lied।"), ("lie (শোয়া)", "lay", ["lied", "laid", "lain"], "lie (শোয়া) – lay – lain।"), ("lay (স্থাপন করা)", "laid", ["lay", "lied", "lain"], "lay – laid – laid।"), ("hang (ফাঁসি দেওয়া)", "hanged", ["hung", "hang", "hunged"], "hang (ফাঁসি) – hanged; ঝোলানো অর্থে hung।"), ("hang (ঝোলানো)", "hung", ["hanged", "hangen", "hunged"], "hang (ঝোলানো) – hung – hung।"), ("find (খুঁজে পাওয়া)", "found", ["founded", "find", "finded"], "find – found – found।"), ("found (প্রতিষ্ঠা করা)", "founded", ["found", "fund", "finded"], "found – founded – founded।"), ("fly (ওড়া)", "flew", ["flied", "flown", "flyed"], "fly – flew – flown।"), ("flow (প্রবাহিত হওয়া)", "flowed", ["flew", "flown", "flowen"], "flow – flowed – flowed।"), ("rise (ওঠা)", "rose", ["raised", "risen", "rised"], "rise – rose – risen; raise – raised।"), ("raise (তোলা)", "raised", ["rose", "risen", "rised"], "raise – raised – raised।"), ("fall (পড়া)", "fell", ["felled", "fallen", "falled"], "fall – fell – fallen।"), ("fell (কেটে ফেলা)", "felled", ["fell", "fallen", "falled"], "fell (গাছ কাটা) – felled।"), ("wind (ঘড়িতে দম দেওয়া)", "wound", ["winded", "wind", "wounded"], "wind – wound – wound।"), ("wound (আহত করা)", "wounded", ["wound", "winded", "woundn"], "wound – wounded।")]
for b, a, ds, e in CONF: add(CH, f"What is the past form of '{b}'?", a, ds, e)

if __name__=='__main__':
    open('gen/eng9a.txt','w').write('\n'.join(OUT)+'\n');print(len(OUT))
