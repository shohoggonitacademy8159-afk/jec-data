#!/usr/bin/env python3
"""বাগ্‌ধারার ব্যাখ্যা: w7.txt (বাগ্‌ধারা|উৎস|বাক্য) → e7auto.txt; অর্থ প্রশ্নের পুরোনো ব্যাখ্যা থেকে; বাকি e7man.txt।"""
import json,re,os
D=os.path.dirname(os.path.abspath(__file__));W={}
for l in open(D+'/w7.txt',encoding='utf-8'):
    p=l.strip().split('|')
    if len(p)==3: W[p[0]]=dict(w=p[0],n=p[1],s=p[2],m=None)
L=json.load(open(D+'/q7.json',encoding='utf-8'));O=[];left=[]
for z in L:
    for w,m in re.findall(r"'([^']+)' অর্থ ([^;।]+)।",z[4] or '')+re.findall(r"([^;=:।]+?) = ([^;।]+)",(z[4] or '').replace('ব্যাখ্যা: ','')):
        w=w.strip()
        if w in W:
            if W[w]['m'] and W[w]['m']!=m.strip(): 
                if len(z[4])<400 and 'জোড়ার' in z[1]: print('ভিন্ন',w,W[w]['m'],'|',m)
            else: W[w]['m']=m.strip()
for w in W.values():
    if not w['m']: print('অর্থ নেই',w['w'])
BY={}
for w in W.values(): BY.setdefault(w['m'],[]).append(w)
def sim(x): 
    o=[y['w'] for y in BY[x['m']] if y is not x];return f" একই অর্থে: {', '.join(o)}।" if o else ''
full=lambda x:f"'{x['w']}' অর্থ {x['m']}। {x['n']}। বাক্য: {x['s']}{sim(x)}"
brief=lambda x:f"অর্থ {x['m']}; {x['n']}।"
def emit(i,e,w,o=None):
    O.append(f'@{i} বাগধারা');O.append('='+e);O.extend(f'-{k} => {v}' for k,v in w.items())
    if o: O.append('!o='+';;'.join(o))
for i,(ch,q,o,a,old) in enumerate(L):
    no=None
    if i==171: o=[y.replace('কোমর বাঁধা, আদা-জল খেয়ে লাগা','কোমর বাঁধা, কাঁচা পয়সা') for y in o];no=o
    ok=o[a];wr=[y for j,y in enumerate(o) if j!=a];m=re.match(r"'([^']+)'",q);x=W.get(m[1]) if m else None
    try:
        if x and ok==x['m'] and all(y in BY for y in wr): emit(i,full(x),{y:"এই অর্থের বাগ্‌ধারা '"+BY[y][0]['w']+f"'; {BY[y][0]['n']}।" for y in wr})
        elif 'অর্থে কোন বাগ' in q: assert W[ok]['m']==m[1] and all(W[y]['m']!=m[1] for y in wr);emit(i,full(W[ok]),{y:brief(W[y]) for y in wr})
        elif 'কোন জোড়াটি ভুল' in q:
            P={y:[s.strip() for s in y.split(' : ')] for y in o};X=W[P[ok][0]];assert P[ok][1]!=X['m'] and all(W[P[y][0]]['m']==P[y][1] for y in wr)
            emit(i,'জোড়াটি ভুল। '+full(X),{y:f"জোড়াটি সঠিক; {W[P[y][0]]['n']}।" for y in wr})
        elif 'কোন জোড়ার' in q:
            P={y:[W[s.strip()] for s in y.split(',')] for y in o};A,B=P[ok]
            emit(i,f"'{A['w']}' অর্থ {A['m']}: {A['n']}। '{B['w']}' অর্থ {B['m']}: {B['n']}। "+('দুটির অর্থ একই।' if A['m']==B['m'] else 'দুটির ভাব কাছাকাছি।'),{y:f"'{P[y][0]['w']}' অর্থ {P[y][0]['m']}, '{P[y][1]['w']}' অর্থ {P[y][1]['m']}; ভাব আলাদা।" for y in wr},no)
        else: left.append(i)
    except (KeyError,AssertionError) as e: left.append(i);print('!!',i,q,o,a,repr(e))
open(D+'/e7auto.txt','w',encoding='utf-8').write('\n'.join(O)+'\n')
print('auto',len(L)-len(left),'left',left)
