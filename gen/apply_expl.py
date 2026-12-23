import json,re,sys
# usage: apply_expl.py qxfile expl1 [expl2..]
qf=sys.argv[1];d=json.load(open(qf))
items=[q for doc in d['docs'] for q in doc['pk']]
txt=''.join(open(f).read()+'\n' for f in sys.argv[2:])
blocks=re.split(r'^@(\d+)\s*$',txt,flags=re.M)
err=[];seen=set()
for i in range(1,len(blocks),2):
    n=int(blocks[i]);body=blocks[i+1].strip('\n');seen.add(n)
    q=items[n-1];lines=body.split('\n');meta={}
    while lines and lines[0].startswith('!'):
        k,v=lines.pop(0)[1:].split('=',1);meta[k]=v.strip()
    if 'q' in meta:q[0]=meta['q']
    if 'opts' in meta:q[1]=[o.strip() for o in meta['opts'].split(';;')]
    if 'ans' in meta:
        if meta['ans'] not in q[1]:err.append((n,'ans not in opts'));continue
        q[2]=q[1].index(meta['ans'])
    ex='\n'.join(lines).strip()
    ok=[l[2:].split(':',1)[0].strip() for l in lines if l.startswith('✅ ')]
    bad=[l[2:].split(':',1)[0].strip() for l in lines if l.startswith('❌ ')]
    if ok!=[q[1][q[2]]]:err.append((n,'ok mismatch',ok,q[1][q[2]]))
    if sorted(bad+ok)!=sorted(q[1]):err.append((n,'opts cover',bad,q[1]))
    q[3]=ex
miss=[k+1 for k in range(len(items)) if k+1 not in seen]
print('items',len(items),'applied',len(seen),'missing',miss[:20])
for e in err:print('ERR',e)
if not err and '--write' in sys.argv[2:] or (not err and len(sys.argv)>2 and sys.argv[-1]!='--dry'):
    pass
if not err:
    json.dump(d,open(qf,'w'),ensure_ascii=False,separators=(',',':'));print('written')
