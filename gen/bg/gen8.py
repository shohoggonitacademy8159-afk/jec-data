#!/usr/bin/env python3
"""বিপরীত শব্দের ব্যাখ্যা: w8.txt (শব্দ|বিপরীত|অর্থ|অর্থ) → e8auto.txt; বাকি e8man.txt।"""
import json,re,os
D=os.path.dirname(os.path.abspath(__file__));P={};R={}
for l in open(D+'/w8.txt',encoding='utf-8'):
    p=l.strip().split('|')
    if len(p)==4: P[p[0]]=(p[1],p[2],p[3]);R.setdefault(p[1],(p[0],p[3]))
L=json.load(open(D+'/q8.json',encoding='utf-8'));O=[];left=[];fx=lambda s:s.replace('ভৌঁতা','ভোঁতা')
PX=[('অ','অ'),('নিঃ','নিঃ'),('নির','নির্'),('না','না'),('বে','বে')]
def form(a,b):
    if b in('অযাচিত','অশিষ্ট','অনর্থ','অস্থাবর','নাহক','নিঃসম্বল','নিরুদ্দিষ্ট'): return ' গঠন: মূল শব্দের আগে '+{'অযাচিত':'অ','অশিষ্ট':'অ','অনর্থ':'অন','অস্থাবর':'অ','নাহক':'না','নিঃসম্বল':'নিঃ','নিরুদ্দিষ্ট':'নির্'}[b]+' উপসর্গ বসেছে।'
    if (a,b) in {('অনুকূল','প্রতিকূল'),('আকর্ষণ','বিকর্ষণ'),('আদান','প্রদান'),('সুলভ','দুর্লভ'),('অনুরাগ','বিরাগ'),('উৎকর্ষ','অপকর্ষ'),('উপসর্গ','অনুসর্গ'),('অতিবৃষ্টি','অনাবৃষ্টি'),('অজ্ঞ','বিজ্ঞ'),('অপ্রতিভ','সপ্রতিভ'),('অচল','সচল'),('দুর্মতি','সুমতি'),('অনুরক্ত','বিরক্ত'),('সঞ্চয়','অপচয়')}: return ' গঠন: মূল অংশ একই, উপসর্গ বদলে অর্থ উল্টেছে।'
    return ''
full=lambda a:f"'{a}' অর্থ {P[a][1]}; '{P[a][0]}' অর্থ {P[a][2]}।{form(a,P[a][0])}"
def emit(i,e,w,q=None,o=None):
    O.append(f'@{i} বিপরীত');O.append('='+e);O.extend(f'-{k} => {v}' for k,v in w.items())
    if q: O.append('!q='+q)
    if o: O.append('!o='+';;'.join(o))
for i,(ch,q0,o0,a,old) in enumerate(L):
    q=fx(q0);o=[fx(y) for y in o0]
    if i==76: o=[y.replace('চালু','উদার') for y in o]
    no=o if o!=o0 else None;nq=q if q!=q0 else None
    ok=o[a];wr=[y for j,y in enumerate(o) if j!=a];m=re.match(r"'([^']+)' শব্দের বিপরীত শব্দ কোনটি",q);x=m[1] if m else None
    try:
        if x in P: assert ok==P[x][0];emit(i,full(x),{y:f"অর্থ {R[y][1]}; বিপরীত শব্দ '{R[y][0]}'।" for y in wr},nq,no)
        elif 'কোন জোড়াটি ভুল' in q:
            S={y:[s.strip() for s in y.split(' – ')] for y in o};A,B=S[ok];assert P[A][0]!=B and all(P[S[y][0]][0]==S[y][1] for y in wr)
            emit(i,f"জোড়াটি ভুল; '{A}' শব্দের বিপরীত '{P[A][0]}'। {full(A)} '{B}' অর্থ {R[B][1]}, তার বিপরীত '{R[B][0]}'।",{y:f"জোড়াটি সঠিক; '{S[y][0]}' অর্থ {P[S[y][0]][1]}, '{S[y][1]}' অর্থ {P[S[y][0]][2]}।" for y in wr},nq,no)
        else: left.append(i)
    except (KeyError,AssertionError) as e: left.append(i);print('!!',i,q,o,a,repr(e))
open(D+'/e8auto.txt','w',encoding='utf-8').write('\n'.join(O)+'\n')
print('auto',len(L)-len(left),'left',left)
