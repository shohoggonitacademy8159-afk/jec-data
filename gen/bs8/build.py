#!/usr/bin/env python3
"""bs8 প্রশ্ন নির্মাতা: a*.txt -> qx/nq-bs8.json। বিন্যাস: %%লেখক, G অপশন=পরিচয়, Q প্রশ্ন|সঠিক|ভুল×৩, =ব্যাখ্যা, -অপশন=ব্যাখ্যা"""
import sys,re,os,json,random
D=os.path.dirname(os.path.abspath(__file__))
bios={};cur=None
for l in open(D+'/bios.txt',encoding='utf-8'):
    l=l.strip()
    if l.startswith('%'): cur=l[1:].strip();bios[cur]=[]
    elif cur and l: bios[cur].append(l)
for l in open(D+'/../bs/bios.txt',encoding='utf-8'):
    l=l.strip()
    if l.startswith('%'): cur=l[1:].strip(); new=cur not in bios; bios.setdefault(cur,[])
    elif cur and l and new: bios[cur].append(l)
GG=dict(l.strip().split('=',1) for l in open(D+'/g.txt',encoding='utf-8') if '=' in l)
A={};G={};a=None;q=None;order=[]
for f in sorted(x for x in os.listdir(D) if re.match(r'a\d+\.txt$',x)):
    for l in open(D+'/'+f,encoding='utf-8'):
        l=l.rstrip('\n')
        if not l.strip(): continue
        if l.startswith('%%'): a=l[2:].strip();A.setdefault(a,[]);G.setdefault(a,{});order.append(a) if a not in order else 0
        elif l.startswith('G '): k,v=l[2:].split('=',1);G[a][k.strip()]=v.strip()
        elif l.startswith('Q '):
            p=[x.strip() for x in l[2:].split('|')]
            assert len(p)==5 and len(set(p[1:]))==4,l
            q={'q':p[0],'o':p[1:],'e':'','w':{}};A[a].append(q)
        elif l.startswith('@'): q['b']=l[1:].strip()
        elif l.startswith('='): q['e']=l[1:].strip()
        elif l.startswith('-'): k,v=l[1:].split('=',1);q['w'][k.strip()]=v.strip()
        else: sys.exit('BAD '+f+': '+l)
err=[];docs=[];seen=set();rng=random.Random(20261224)
for i,a in enumerate(order,1):
    pk=[];pos=[0,1,2,3]*(len(A[a])//4+1);pos=pos[:len(A[a])];rng.shuffle(pos)
    for q,p in zip(A[a],pos):
        if q['q'] in seen: err.append('DUP '+q['q'])
        seen.add(q['q'])
        ok=q['o'][0];w=q['o'][1:]
        for k in q['w']:
            if k not in w: err.append(f"extra -{k} :: {q['q']}")
        if not q['e']: err.append('no expl '+q['q'])
        rng.shuffle(w);o=w[:];o.insert(p,ok);L=[f"✅ {ok}: {q['e']}",f"📖 {q['b']} — পরিচিতি: {' '.join(bios[q['b']])}"]
        for x in o:
            if x==ok: continue
            t=q['w'].get(x) or GG.get(x)
            if not t: err.append(f'NO DESC {x} :: {q["q"]}');t='?'
            L.append(f'❌ {x}: {t}')
        pk.append([q['q'],o,p,'\n'.join(L)])
    docs.append({'id':f'nq-bs8-{i}','s':'bs','ch':a,'lv':4,'packer':0,'pk':pk});print(a,len(pk))
print('\n'.join(err) or 'OK')
if not err: json.dump({'docs':docs},open(D+'/../../qx/nq-bs8.json','w',encoding='utf-8'),ensure_ascii=False,separators=(',',':'))
