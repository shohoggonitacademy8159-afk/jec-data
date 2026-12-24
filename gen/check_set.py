#!/usr/bin/env python3
"""ব্যবহার: check_set.py qx/nq-bs4.json — অবস্থান, দৈর্ঘ্য ও পুরোনো প্রশ্নের সঙ্গে মিল পরীক্ষা"""
import json,glob,re,difflib,collections,os,sys
T=sys.argv[1]
new=[(d['ch'],q) for d in json.load(open(T))['docs'] for q in d['pk']]
print(len(new),collections.Counter(q[2] for _,q in new),collections.Counter(c for c,_ in new))
print('longest(tie)',sum(len(q[1][q[2]])==max(map(len,q[1])) for _,q in new),'strict',sum(all(len(q[1][q[2]])>len(o) for i,o in enumerate(q[1]) if i!=q[2]) for _,q in new))
print('bad',[q[0] for _,q in new if re.search('[\ufffd\u0400-\u04ff\u4e00-\u9fff\u0900-\u0963\u0966-\u097f]',json.dumps(q,ensure_ascii=False))])
old=set()
def walk(o):
    if isinstance(o,list):
        if len(o)>=3 and isinstance(o[0],str) and isinstance(o[1],list) and isinstance(o[2],int): old.add((o[0],str(o[1][o[2]]) if o[2]<len(o[1]) else ''))
        else:
            for x in o: walk(x)
    elif isinstance(o,dict):
        if isinstance(o.get('q'),str): old.add((o['q'],str(o.get('a',''))))
        for x in o.values(): walk(x)
    elif isinstance(o,str) and '|' in o:
        for l in o.split('\n'):
            p=l.split('|')
            if len(p)>5: old.add((p[0],p[int(p[5])] if p[5] in '1234' else ''))
for f in glob.glob('qx/**/*.json',recursive=True):
    if os.path.basename(f)==os.path.basename(T) or '/xp/' in f or 'manifest' in f: continue
    walk(json.load(open(f)))
if os.path.exists('/tmp/blk.json'): walk(json.load(open('/tmp/blk.json')))
n=lambda s:re.sub(r'[\s\W]','',s.replace('\u200c',''))
O=[(n(o),o,a) for o,a in old if re.search('[\u0980-\u09ff]',o)];print('old',len(O))
def cmp(a,b,t):
    s=difflib.SequenceMatcher(None,a,b)
    return s.ratio() if s.real_quick_ratio()>t and s.quick_ratio()>t else 0
for i,(c,q) in enumerate(new):
    a=n(q[0])
    for b,o,z in O:
        r=cmp(a,b,.78)
        if r>.78 and (r>.9 or n(z)==n(q[1][q[2]])): print(round(r,2),q[0],'=>',q[1][q[2]],'##',o,'=>',z)
    for c2,q2 in new[:i]:
        if cmp(a,n(q2[0]),.9)>.9: print('SELF',q[0],'|',q2[0])
