#!/usr/bin/env python3
"""উপসর্গের ব্যাখ্যা: w4.txt (শব্দ|উপসর্গ|মূল|দ্যোতনা|অর্থ|উৎস) → e4auto.txt; বাকি e4man.txt।"""
import json,re,os
D=os.path.dirname(os.path.abspath(__file__));W={}
for l in open(D+'/w4.txt',encoding='utf-8'):
    p=l.strip().split('|')
    if len(p)==6: W[p[0]]=dict(zip('wprdmk',p))
TN={'B':'বাংলা','S':'তৎসম','A':'বিদেশি','F':'বিদেশি'};KN={'B':'খাঁটি বাংলা উপসর্গ','S':'তৎসম (সংস্কৃত) উপসর্গ','A':'আরবি উপসর্গ','F':'ফারসি উপসর্গ'}
BOTH={'আ','সু','বি','নি'}
fam=lambda p:{'নির্':'নিঃ','নিস্':'নিঃ','দুর্':'দুঃ','দুস্':'দুঃ'}.get(p,p)
def kind(x): return f"'{x['p']}' বাংলা ও তৎসম দুই ধরনের উপসর্গেই আছে" if x['p'] in BOTH else f"'{x['p']}' {KN[x['k']]}"
def others(x):
    o=[y for y in W.values() if fam(y['p'])==fam(x['p']) and y is not x]
    return ' একই উপসর্গ: '+', '.join(f"{y['w']} ({y['d']})" for y in o)+'।' if o else ''
def full(x): return f"{x['w']} = {x['p']} + {x['r']}। এখানে '{x['p']}' দেয় '{x['d']}' অর্থ; শব্দের অর্থ: {x['m']}। {kind(x)}।{others(x)}"
def brief(x): return f"{x['p']} + {x['r']}; '{x['p']}' দেয় '{x['d']}' অর্থ। শব্দের অর্থ: {x['m'].split(';')[0]}।"
def mean(d,x):
    e=[y for y in W.values() if y['d']==d]
    if not e: raise KeyError('অর্থ '+d)
    same=[y for y in e if fam(y['p'])==fam(x['p'])]
    y=(same or e)[0]
    return (f"এই অর্থ '{y['p']}' দেয় অন্য শব্দে; যেমন" if same else 'এই অর্থ পাওয়া যায়')+f" {y['w']} ({y['p']} + {y['r']}){'' if same else ' শব্দে'}: {y['m'].split(';')[0]}।"
def pre(p):
    e=[y for y in W.values() if y['p']==p]
    if not e: raise KeyError('উপসর্গ '+p)
    k='বাংলা ও তৎসম উপসর্গ' if p in BOTH else KN[e[0]['k']]
    return f"{k}; যেমন "+', '.join(f"{y['w']} ({y['d']})" for y in e[:2])+'।'
L=json.load(open(D+'/q4.json',encoding='utf-8'));O=[];left=[]
def emit(i,t,e,w): O.append(f'@{i} {t}');O.append('='+e);O.extend(f'-{k} => {v}' for k,v in w.items())
strip=lambda s:re.sub(r'\s*\(.*?\)','',s).strip()
for i,(ch,q,o,a,old) in enumerate(L):
    ok=o[a];wr=[y for j,y in enumerate(o) if j!=a];m=re.match(r"'([^']+)'",q);x=W.get(m[1]) if m else None
    try:
        if x and 'কোন অর্থ প্রকাশ' in q: assert ok==x['d'];emit(i,TN[x['k']],full(x),{y:mean(y,x) for y in wr})
        elif x and 'শব্দে কোন উপসর্গ যুক্ত' in q: assert ok==x['p'] and not any(fam(y)==fam(ok) for y in wr);emit(i,TN[x['k']],full(x),{y:pre(y) for y in wr})
        elif q.startswith('নিচের কোন শব্দটি') or q.startswith('কোন শব্দে উপসর্গটি'):
            t=re.search("'([^']+)'",q)[1];P={y:W[strip(y)] for y in o};key='p' if q.startswith('নিচের') else 'd'
            assert P[ok][key]==t and not any(P[y][key]==t for y in wr)
            emit(i,TN[P[ok]['k']],full(P[ok]),{y:brief(P[y]) for y in wr})
        elif 'কোন জোড়াটি ভুল' in q:
            P={y:(W[strip(y.split(' : ')[0])],y.split(' : ')[1].strip()) for y in o};X=P[ok][0]
            assert P[ok][1]!=X['d'] and all(P[y][0]['d']==P[y][1] for y in wr)
            emit(i,TN[X['k']],f"জোড়াটি ভুল, কারণ ঠিক দ্যোতনা '{X['d']}'। "+full(X),{y:f"জোড়াটি সঠিক; {P[y][0]['w']} = {P[y][0]['p']} + {P[y][0]['r']}, অর্থ: {P[y][0]['m'].split(';')[0]}।" for y in wr})
        elif q.startswith('কোন শব্দগুলোতে'):
            t=re.search("'([^']+)'",q)[1];I=dict(re.findall(r'(i{1,3})\. (\S+)',q));T={z for z in I if fam(W[I[z]]['p'])==t}
            S=lambda y:set(re.findall('i+',y));assert S(ok)==T
            def d(y):
                e=S(y)-T;f=T-S(y);r=[]
                if e: r.append(', '.join(f"{z} নম্বর {I[z]} শব্দে উপসর্গ '{W[I[z]]['p']}'" for z in sorted(e))+', তাই এখানে থাকবে না')
                if f: r.append(', '.join(f"{z} নম্বর {I[z]}" for z in sorted(f))+' বাদ পড়েছে')
                return '; '.join(r)+'।'
            X=W[I[sorted(T)[0]]];emit(i,TN[X['k']],' '.join(f"{z}. {I[z]} = {brief(W[I[z]])}" for z in I),{y:d(y) for y in wr})
        elif x and re.search('যথাক্রমে|কী কী অর্থ',q):
            A,B=[W[z] for z in re.findall("'([^']+)'",q)[:2]];assert ok==f"{A['d']} ও {B['d']}"
            def d(y):
                c,e=y.split(' ও ')
                if (c,e)==(B['d'],A['d']): return 'ক্রমটি উল্টো।'
                r=[]
                if c!=A['d']: r.append(f"{A['w']} শব্দে অর্থ '{A['d']}', '{c}' নয়")
                if e!=B['d']: r.append(f"{B['w']} শব্দে অর্থ '{B['d']}', '{e}' নয়")
                return '; '.join(r)+'।'
            emit(i,TN[A['k']],f"{A['w']} = {brief(A)} {B['w']} = {brief(B)} একই উপসর্গ ভিন্ন শব্দে ভিন্ন অর্থ দিতে পারে।",{y:d(y) for y in wr})
        else: left.append(i)
    except (KeyError,AssertionError) as e: left.append(i);print('!!',i,q,o,a,repr(e))
open(D+'/e4auto.txt','w',encoding='utf-8').write('\n'.join(O)+'\n')
print('auto',len(L)-len(left),'left',left)
