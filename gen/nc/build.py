#!/usr/bin/env python3
"""নন-ক্যাডার জব সলিউশন: gen/nc/n*.txt → qx/jsol-nc-4.json (পরীক্ষা) ও qx/qbj-nc-4.json (মূল ব্যাংক)। চালান: python3 gen/nc/build.py
ব্লক: #বিষয়|টপিক (আগে ! = উত্তর নিশ্চিত নয়, ব্যাংকে যায় না) / প্রশ্ন / অপশন| / সঠিক নম্বর / ব্যাখ্যা… / xN=ভুল অপশন।
ED (শিক্ষা) ব্যাংকে যায় না। গণিতে xN ঐচ্ছিক, ব্যাখ্যা পুরোটা নিজে লেখা থাকে।"""
import json,re,glob,os,sys,difflib,collections
H=os.path.dirname(os.path.abspath(__file__));R=H+'/../../';B=R+'qx/'
s=open(R+'gen/may3/build.py',encoding='utf-8').read().replace('../../',R)
g={'__file__':H};exec(s[:s.index('docs=[];bad=[]')],g);exec(s[s.index('bank={}'):s.index('seen_load()\nfor')].replace("'qbj-may3'","'qbj-nc'"),g)
SJ=dict(g['SJ'],ED='শিক্ষা ও শিক্ষাবিজ্ঞান');mp,N,isdup,addq,bank=g['mp'],g['N'],g['isdup'],g['addq'],g['bank']
g['seen_load']()
for (sj,an),v in list(bank.items()):
    for n in v:addq(sj,n,an)
docs=[];out=collections.defaultdict(list);err=[];dup=0;st=collections.Counter()
for f in sorted(glob.glob(H+'/n*.txt')):
    t=open(f,encoding='utf-8').read().strip();h,*bl=re.split(r'\n(?=!?#)',t);i,nm,d,o,p=h[1:].split('|');pk=[]
    for k,b in enumerate(bl,1):
        L=[x.strip() for x in b.split('\n') if x.strip()];un=L[0][0]=='!';a,tp=L[0].lstrip('!#').split('|')
        q=L[1];op=L[2].split('|');E=lambda m:err.append((os.path.basename(f),k,q[:50],m))
        try:c=int(L[3])-1
        except ValueError:E('উত্তর');continue
        if len(op)!=4 or len(set(op))!=4 or not 0<=c<4:E('অপশন');continue
        x={int(l[1])-1:l[3:] for l in L[4:] if re.match(r'x[1-4]=',l)};body=[l for l in L[4:] if not re.match(r'x[1-4]=',l)]
        if a!='M' and set(x)!={0,1,2,3}-{c}:E('xN '+str([z+1 for z in x]))
        if c in x:E('সঠিকে x')
        e='✅ '+(body[0] if body[0].startswith(op[c]+' (') else op[c]+': '+body[0])+'\n'
        for l in body[1:]:e+=('\n' if not l.startswith('•') and not e.endswith('\n\n') and (e.count('\n')==1 or l[0] in '⚡📝⚠📌' ) else '')+l+'\n'
        e=e.rstrip('\n')
        if x:e+='\n\n'+'\n'.join(f'❌ {op[z]}: {re.sub("^"+re.escape(op[z])+"(?:: | (?!(?:ও|এর|এ|দিয়ে|থেকে) ))","",x[z])}' for z in sorted(x))
        pk.append([q,op,c,e,'',SJ[a],tp]);st[a]+=1
        if un or a=='ED':continue
        m=mp(SJ[a],tp)
        if not m:E('ব্যাংক বিষয়');continue
        n=N(q);an=N(op[c])
        if isdup(m[0],n,an):dup+=1;continue
        bank.setdefault((m[0],an),[]).append(n);addq(m[0],n,an);out[m].append([q,op,c,e])
    docs.append({"id":i,"s":"jsol","ch":nm,"lv":3,"packer":0,"date":d,"org":o,"post":p,"pk":pk});print(nm,len(pk))
    z=collections.Counter(q[0] for q in pk);[err.append((f,k)) for k,v in z.items() if v>1]
if err:print('ভুল',*err,sep='\n');sys.exit(1)
W=lambda f,d:json.dump({"docs":d},open(B+f,'w',encoding='utf-8'),ensure_ascii=False,separators=(',',':'))
W('jsol-nc-4.json',docs);bd=[]
for (sj,c),L in sorted(out.items()):
    for j in range(0,len(L),200):bd.append({"id":f"qbj-nc-{sj}-{len(bd)+1}","s":sj,"ch":c,"lv":3,"packer":0,"pk":L[j:j+200]})
W('qbj-nc-4.json',bd);print(dict(st),'মোট',sum(st.values()),'ব্যাংকে নতুন',sum(len(x['pk']) for x in bd),'আগেই ছিল',dup)
m=json.load(open(B+'manifest.json',encoding='utf-8'))
for x in('jsol-nc-4.json','qbj-nc-4.json'):
    if x not in m['files']:m['files'].append(x)
json.dump(m,open(B+'manifest.json','w',encoding='utf-8'),ensure_ascii=False,separators=(',',':'))
