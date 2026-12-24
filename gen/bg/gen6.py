#!/usr/bin/env python3
"""প্রতিশব্দের ব্যাখ্যা: w6.txt (#মূল|বাড়তি প্রতিশব্দ|মনে রাখার সূত্র, তারপর শব্দ=অর্থ) → e6auto.txt"""
import json,re,os
D=os.path.dirname(os.path.abspath(__file__));H={};WH={}
for l in open(D+'/w6.txt',encoding='utf-8'):
    l=l.strip()
    if not l: continue
    if l[0]=='#': h,x,t=l[1:].split('|');H[h]=dict(x=x,t=t,w={});c=H[h]
    else: k,v=l.split('=',1);c['w'][k]=v;WH.setdefault(k,[]).append(h)
L=json.load(open(D+'/q6.json',encoding='utf-8'));O=[];left=[]
SIM={'পানি','চুল','সোনা','ঘোড়া','হাতি','সাপ','পৃথিবী','রাত','ছেলে','মেয়ে','কবুতর','স্ত্রী','যুদ্ধ','অন্ধকার','আকাশ','আগুন','মেঘ','পদ্ম','বিজলি','বাতাস','ঢেউ','বন','বাড়ি','শরীর'}
def df(h,w):
    v=H[h]['w'][w];f,_,r=v.partition(';')
    if f in SIM or f==h: return f"; {r.strip()}" if r else ''
    return ': '+v
for h,c in H.items():
    k=h.replace('/',' বা ')
    s=f"'{k}' শব্দের প্রতিশব্দ: "+'; '.join(f"{w}: {v.split(';')[0]}" if v.split(';')[0] not in({h}|SIM) else w for w,v in c['w'].items())+'।'
    if c['x']: s+=f" আরও: {c['x']}।"
    if c['t']: s+=f" মনে রাখুন: {c['t']}"
    O.append(f'T {k}={s}')
hn=lambda h:h.replace('/',' বা ')
oth=lambda w,h:next(z for z in WH[w] if z!=h)
def emit(i,h,e,w): O.append(f'@{i} {hn(h)}');O.append('='+e);O.extend(f'-{k} => {v}' for k,v in w.items())
def rest(h,w): return ', '.join([z for z in H[h]['w'] if z!=w][:3])
for i,(ch,q,o,a,old) in enumerate(L):
    ok=o[a];wr=[y for j,y in enumerate(o) if j!=a];m=re.search(r"'([^']+)'",q);h=m[1] if m else ''
    try:
        if h in H and ('শব্দের প্রতিশব্দ' in q or 'কোন গুচ্ছের' in q):
            c=H[h];lst=[z.strip() for z in old.split('প্রতিশব্দ: ')[-1].rstrip('। ').split(',')];assert set(lst)==set(c['w']),(lst,list(c['w']))
            if 'গুচ্ছের' in q:
                P={y:[z.strip() for z in y.split(',')] for y in o};assert all(z in c['w'] for z in P[ok]);w={}
                for y in wr:
                    b=[z for z in P[y] if z not in c['w']];assert b
                    w[y]=' '.join(f"'{z}' অর্থ {hn(WH[z][0])}{df(WH[z][0],z)}।" for z in b)+' বাকিগুলো ঠিক।'
                emit(i,h,f"তিনটিই '{hn(h)}' অর্থ দেয়। "+' '.join(f"{z}: {c['w'][z].split(';')[0]}।" for z in P[ok]),w)
            elif 'প্রতিশব্দ নয়' in q:
                assert ok not in c['w'] and all(y in c['w'] for y in wr);g=WH[ok][0]
                emit(i,h,f"'{ok}' অর্থ {hn(g)}{df(g,ok)}। '{hn(g)}' শব্দের অন্য প্রতিশব্দ: {rest(g,ok)}।",{y:f"'{hn(h)}' শব্দের প্রতিশব্দ{df(h,y)}।" for y in wr})
            else:
                assert ok in c['w'] and not any(y in c['w'] for y in wr)
                emit(i,h,f"'{ok}' অর্থ {hn(h)}{df(h,ok)}।"+(f" একই অর্থে: {rest(h,ok)}।"),{y:f"অর্থ {hn(oth(y,h))}{df(oth(y,h),y)}।" for y in wr})
        else: left.append(i)
    except (KeyError,AssertionError,StopIteration) as e: left.append(i);print('!!',i,q,o,a,repr(e))
open(D+'/e6auto.txt','w',encoding='utf-8').write('\n'.join(O)+'\n')
print('auto',len(L)-len(left),'left',left)
