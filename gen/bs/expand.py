#!/usr/bin/env python3
"""বাংলা সাহিত্য ব্যাখ্যা: '{{নাম}}' লাইনকে bios.txt-এর পরিচিতি দিয়ে প্রতিস্থাপন করে।
ব্যবহার: expand.py out.txt in1.txt [in2.txt ...]"""
import sys,re,os
D=os.path.dirname(os.path.abspath(__file__))
bios={};cur=None
for l in open(os.path.join(D,'bios.txt'),encoding='utf-8').read().split('\n'):
    if l.startswith('%'): cur=l[1:].strip(); bios[cur]=[]
    elif cur and l.strip(): bios[cur].append(l.strip())
bios={k:' '.join(v) for k,v in bios.items()}
out=[];err=[]
for f in sys.argv[2:]:
    for l in open(f,encoding='utf-8').read().split('\n'):
        m=re.fullmatch(r'\{\{(.+?)\}\}\s*',l)
        if m:
            k=m.group(1).strip()
            if k not in bios: err.append(k); continue
            out.append(f'📖 {k} — পরিচিতি: {bios[k]}')
        else: out.append(l)
if err: print('MISSING BIO:',sorted(set(err))); sys.exit(1)
open(sys.argv[1],'w',encoding='utf-8').write('\n'.join(out)); print('bios',len(bios),'ok')
