#!/usr/bin/env python3
"""৯ ব্যাংক সিনিয়র অফিসার: আগের ১৮টির সংক্ষিপ্ত ব্যাখ্যা পূর্ণ করা ও নাম থেকে '(আংশিক)' সরানো।"""
import json,glob
B='/home/claude/jec-data/qx/'
X={
'কোনটি ব্যতিহার বহুব্রীহি':'কানে কানে যে কথা = কানাকানি: একই শব্দ দুবার বসে পারস্পরিক ক্রিয়া বোঝায়। একই রকম: হাতাহাতি, লাঠালাঠি। পীতাম্বর (পীত অম্বর যার), দশানন (দশ আনন যার): সমানাধিকরণ বহুব্রীহি; হাতেখড়ি: অলুক বহুব্রীহি।',
"'সত্য' শব্দের প্রকৃতি":'সৎ + য = সত্য: শব্দের পরে বসায় তদ্ধিত প্রত্যয়। একই রকম: সম + য = সাম্য, কবি + য = কাব্য, মধুর + য = মাধুর্য।',
'সন্ধিতে কিসের মিলন':'পাশাপাশি দুটি ধ্বনির মিলন সন্ধি (বিদ্যা + আলয় = বিদ্যালয়); আলোচিত হয় ধ্বনিতত্ত্বে। পদের মিলন সমাস, আলোচিত হয় রূপতত্ত্বে। সন্ধির উদ্দেশ্য উচ্চারণ সহজ ও শ্রুতিমধুর করা।',
"'গমনের ইচ্ছা'":'জিগমিষা = গমনের ইচ্ছা। জুগুপ্সা = নিন্দা বা ঘৃণা; জঙ্গম = গতিশীল। আরও ইচ্ছাবাচক: জিজীবিষা (বাঁচার), জিঘাংসা (হত্যার), বুভুক্ষা (ভোজনের), পিপাসা (পানের), মুমুক্ষা (মুক্তির)।',
'Which literary device gives':'Personification: জড় বস্তুতে মানুষের গুণ আরোপ (The wind whispered)। Simile: like/as দিয়ে তুলনা; Metaphor: সরাসরি তুলনা; Hyperbole: অতিরঞ্জন; Irony: কথার উল্টো অর্থ।',
"The phrase 'spill the beans'":'spill the beans = গোপন কথা ফাঁস করা; একই অর্থ let the cat out of the bag। make a mistake = drop a brick।',
"Synonym of 'obfuscate'":'obfuscate = অস্পষ্ট বা বিভ্রান্তিকর করা; সমার্থক confuse, blur। clarify, simplify, illuminate বিপরীত অর্থের।',
'The board insisted that':'insist, demand, suggest, recommend + that + subject + V1 (subjunctive): সব subject-এ মূল রূপ, s/es বা will বসে না।',
'A number of students':'A number of (অনেক) + plural noun + plural verb; The number of (সংখ্যাটি) + plural noun + singular verb।',
"'A penny saved":"'A penny saved is a penny earned' = সঞ্চয়ই উপার্জন; প্রবাদটি Benjamin Franklin-এর নামে প্রচলিত। কাছের প্রবাদ: Cut your coat according to your cloth।",
"In Shakespeare's 'Othello'":"Othello (1603–04): ইয়াগোর প্ররোচনায় ঈর্ষায় অন্ধ হয়ে নিরপরাধ স্ত্রী Desdemona-কে হত্যা করে। William Shakespeare (1564–1616): ৩৭ নাটক, ১৫৪ সনেট; চার মহান tragedy-র ত্রুটি (hamartia): Hamlet সিদ্ধান্তহীনতা, Othello ঈর্ষা, Macbeth উচ্চাকাঙ্ক্ষা, King Lear অহংকার ও ভুল বিচার।",
"Synonym of 'pusillanimous'":'pusillanimous = ভীরু; সমার্থক cowardly, timid; বিপরীত courageous। loquacious = বাচাল; transparent = স্বচ্ছ।',
"Synonym of 'eloquent'":'eloquent = বাগ্মী, ভাবপ্রকাশে দক্ষ; সমার্থক expressive, fluent; বিপরীত inarticulate। noun eloquence।',
"Antonym of 'alacrity'":'alacrity = সানন্দ তৎপরতা; সমার্থক enthusiasm, swiftness; বিপরীত reluctance (অনীহা), apathy। clarity = স্পষ্টতা।',
"Synonym of 'perfunctory'":'perfunctory = দায়সারা; সমার্থক cursory, superficial; বিপরীত thorough, diligent, meticulous (খুঁতখুঁতে যত্নশীল)।',
"Antonym of 'coercive'":'coercive = জবরদস্তিমূলক; বিপরীত gentle, persuasive। opinionated = একগুঁয়ে মতের; verb coerce, noun coercion।',
'The intruder stood quietly':'a few + countable plural = কয়েকটি (হ্যাঁ-বাচক)। few = প্রায় নেই; the few = যে কয়টি আছে সবকটি; time uncountable, তাই few time ভুল।',
"'Knowledge comes, but wisdom":"Locksley Hall (1842) কবিতার চরণ। Alfred Tennyson (1809–1892): Victorian যুগের প্রতিনিধি কবি, Poet Laureate (1850); In Memoriam, Ulysses, The Lotos-Eaters, The Charge of the Light Brigade, Idylls of the King। T. S. Eliot: The Waste Land; Keats: Ode to a Nightingale; Shelley: Ode to the West Wind।",
}
fj=B+'jsol-bank26.json';j=json.load(open(fj,encoding='utf-8'));d=j['docs'][0];m={}
for q in d['pk']:
    k=[k for k in X if q[0].startswith(k)];assert len(k)==1,q[0]
    m[(q[0],q[3])]=X[k[0]]
d['ch']='সমন্বিত ৯টি ব্যাংক ও ২টি আর্থিক প্রতিষ্ঠান – সিনিয়র অফিসার (২০২৬)'
assert len(m)==18
n=0
for f in sorted(glob.glob(B+'*.json')):
    if 'manifest' in f:continue
    x=j if f==fj else json.load(open(f,encoding='utf-8'));t=0
    for y in x['docs']:
        for q in y.get('pk',[]):
            if len(q)>3 and (q[0],q[3]) in m:q[3]=m[(q[0],q[3])];t+=1
    if t:n+=t;json.dump(x,open(f,'w',encoding='utf-8'),ensure_ascii=False,separators=(',',':'));print(f[len(B):],t)
print('ব্যাখ্যা বদল',n)
