#!/usr/bin/env python3
"""শব্দজোড়ের ব্যাখ্যা: w9.txt (শব্দ|জোড়|বাক্য) → e9auto.txt; অর্থ প্রশ্নের উত্তর থেকে; বাকি e9man.txt।"""
import json,re,os
D=os.path.dirname(os.path.abspath(__file__));W={}
for l in open(D+'/w9.txt',encoding='utf-8'):
    p=l.strip().split('|')
    if len(p)==3: W[p[0]]=dict(w=p[0],p=p[1],s=p[2],m=None)
L=json.load(open(D+'/q9.json',encoding='utf-8'));O=[];left=[]
for z in L:
    m=re.match(r"শব্দজোড় অনুযায়ী '([^']+)' শব্দের অর্থ",z[1])
    if m: W[m[1]]['m']=z[2][z[3]]
BY={}
for x in W.values():
    if not x['m']: print('অর্থ নেই',x['w'])
    BY.setdefault(x['m'],x)
XM={'ধরিত্রী':'পৃথিবী'}
pm=lambda x:XM.get(x['p']) or W[x['p']]['m']
full=lambda x:f"'{x['w']}' অর্থ {x['m']}; জোড়ের অন্য শব্দ '{x['p']}' অর্থ {pm(x)}। বাক্য: {x['s']}"
def emit(i,e,w): O.append(f'@{i} শব্দজোড়');O.append('='+e);O.extend(f'-{k} => {v}' for k,v in w.items())
for i,(ch,q,o,a,old) in enumerate(L):
    ok=o[a];wr=[y for j,y in enumerate(o) if j!=a];m=re.match(r"শব্দজোড় অনুযায়ী '([^']+)' শব্দের অর্থ",q)
    try:
        if m:
            x=W[m[1]];emit(i,full(x),{y:f"এটি '{BY[y]['w']}' শব্দের অর্থ; বাক্য: {BY[y]['s']}" if BY[y]['w']!=x['p'] else f"এটি জোড়ের অন্য শব্দ '{x['p']}'-এর অর্থ; বাক্য: {BY[y]['s']}" for y in wr})
        elif 'জোড়াটি ভুল' in q:
            P={y:[s.strip() for s in y.split(' : ')] for y in o};X=W[P[ok][0]];assert P[ok][1]!=X['m'] and all(W[P[y][0]]['m']==P[y][1] for y in wr)
            emit(i,f"জোড়াটি ভুল। {full(X)}",{y:f"জোড়াটি সঠিক; বাক্য: {W[P[y][0]]['s']}" for y in wr})
        else: left.append(i)
    except (KeyError,AssertionError) as e: left.append(i);print('!!',i,q,o,a,repr(e))
open(D+'/e9auto.txt','w',encoding='utf-8').write('\n'.join(O)+'\n')
print('auto',len(L)-len(left),'left',left)
