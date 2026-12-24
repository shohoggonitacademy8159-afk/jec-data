#!/usr/bin/env python3
"""ext.py N অধ্যায় : অধ্যায়ের ব্যাখ্যাহীন (📖 নেই) ব্যাকরণ প্রশ্ন qN.json-এ তোলে; /tmp/t.txt-এ তালিকা।"""
import json,glob,sys,os
D=os.path.dirname(os.path.abspath(__file__));N,C=sys.argv[1:3];L=[];seen=set()
for f in sorted(glob.glob(D+'/../../qx/*.json')):
    for x in json.load(open(f,encoding='utf-8')).get('docs',[]):
        if x.get('s')!='bl' or (C[1:]!=(x.get('ch') or x.get('c') or x.get('t')) if C[0]=='=' else C not in str({k:v for k,v in x.items() if k not in('pk','q')})): continue
        for q in x.get('pk') or [x['q']]:
            k=(q[0],tuple(q[1]))
            if '📖' in (q[3] or '') or k in seen: continue
            seen.add(k);L.append([C,q[0],q[1],q[2],q[3]])
json.dump(L,open(f'{D}/q{N}.json','w',encoding='utf-8'),ensure_ascii=False,indent=0)
with open('/tmp/t.txt','w') as o:
    for i,z in enumerate(L): o.write(f"{i} {z[1]} | {' / '.join(('*' if j==z[3] else '')+a for j,a in enumerate(z[2]))} | {(z[4] or '').replace('ব্যাখ্যা: ','')}\n")
print(len(L))
