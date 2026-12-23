import json,glob,re,collections
def n(t):return re.sub(r"[\s\?\.\,'\"।:;\-–()]","",str(t))
bank=set()
for f in glob.glob('qx/*.json'):
    if 'jsol' in f or 'manifest' in f:continue
    for d in json.load(open(f))['docs']:
        for q in d['pk']:bank.add(n(q[0]))
s=open('/home/claude/job-exam-coach/www/snap.js',encoding='utf-8').read()
for m in re.finditer(r'\["((?:[^"\\]|\\.){8,400})",\[',s):bank.add(n(m.group(1)))
miss=collections.Counter();tot=collections.Counter();ex=[]
for f in sorted(glob.glob('qx/jsol-*.json')):
    for d in json.load(open(f))['docs']:
        for q in d['pk']:
            sj=q[5] if len(q)>5 else '?'
            tot[(f,sj)]+=1
            if n(q[0]) not in bank:miss[(f,sj)]+=1;ex.append((f,sj,q[0][:60]))
for k in sorted(tot):print(k,tot[k],'missing',miss[k])
print('TOTAL',sum(tot.values()),'MISSING',sum(miss.values()))
