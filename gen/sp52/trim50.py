#!/usr/bin/env python3
"""একবারের কাজ (২৯ ডিসে ২০২৬): মিশ্র ৬০→৫০ (১৭+১৭+১৬) ও রিভিশন ৭৫→৫০ (প্রতি বিষয় ১০)। ফুল মডেল ১৫০-ই থাকে। build.py-এর পরে চলে।"""
import json,os,hashlib
os.chdir(os.path.dirname(os.path.abspath(__file__))+'/../..')
I=json.load(open('qx/sp52/idx.json'));n=0
P={'bl':(0,10),'bs':(1,10),'eng':(0,14),'engl':(1,6)}
KEEP={('b',17):(9,8),('b',16):(8,8),('e',17):(12,5),('e',16):(11,5)}
for x in I['x']:
    if x['m']==150:continue
    assert x['m'] in(60,75),x['m']
    q=json.load(open(f"qx/sp52/{x['f']}.json"));assert len(q)==x['m'];o=[]
    if x['k']==1:
        ks=[];
        for s in x['syll']:
            k={'bl':'b','bs':'b','eng':'e','engl':'e','gkbd':'d','gkint':'i','math':'m'}[s['s']]
            if k not in ks:ks.append(k)
        assert len(ks)==3
        for i,k in enumerate(ks):
            z=q[i*20:i*20+20];w=16 if i==2-n%3 else 17
            if (k,w) in KEEP:
                a,b=KEEP[k,w];c=10 if k=='b' else 14;o+=z[:a]+z[c:c+b]
            else:o+=z[:w]
        n+=1
    else:
        for i,c in enumerate((8,11,0,0,0)):
            z=q[i*15:i*15+15];o+=z[:10] if not c else z[:(5 if i==0 else 7)]+z[c:c+(5 if i==0 else 3)]
    assert len(o)==50 and len({a[0] for a in o})==50
    t=json.dumps(o,ensure_ascii=False,separators=(',',':'));open(f"qx/sp52/{x['f']}.json",'w').write(t)
    x['m']=50;x['min']=30;x['h']=hashlib.md5(t.encode()).hexdigest()[:8]
json.dump(I,open('qx/sp52/idx.json','w'),ensure_ascii=False,separators=(',',':'))
print(len(I['x']),sum(x['m'] for x in I['x']))
