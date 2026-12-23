# -*- coding: utf-8 -*-
# src/gk/<topic>.txt -> qx/gkh-<topic>.json  (dedup against existing, shuffle options, lv=4)
import json,glob,sys,re,random,difflib,os
BN="০১২৩৪৫৬৭৮৯"
def norm(t):
    t=re.sub(r"[\s\?\.\,\'\"\u2018\u2019।:;\-–()]","",t)
    return t
def existing():
    S=[]
    s=open('/home/claude/job-exam-coach/www/snap.js',encoding='utf-8').read() if os.path.exists('/home/claude/job-exam-coach/www/snap.js') else ''
    for m in re.finditer(r'"q":\["([^"]{12,300})"',s):S.append(m.group(1))
    for f in glob.glob('qx/*.json')+['curm.json','cur.json']:
        if os.path.basename(f).startswith('gkh-'):continue
        try:d=json.load(open(f))
        except:continue
        docs=d.get('docs',d) if isinstance(d,dict) else d
        if isinstance(d,dict) and 'pk' in d:docs=[d]
        for x in docs if isinstance(docs,list) else []:
            if isinstance(x,dict):
                for q in x.get('pk',[]):S.append(q[0])
                if x.get('q'):S.append(x['q'][0])
    return [norm(x) for x in S]
EX=None
def build(topic,s,ch,seed):
    global EX
    if EX is None:EX=existing()
    rnd=random.Random(seed);out=[];seen=set();dup=0;bad=0
    for ln in open(f'src/gk/{topic}.txt',encoding='utf-8'):
        ln=ln.strip()
        if not ln:continue
        p=ln.split('|')
        if len(p)!=7:bad+=1;print('BAD',ln[:60]);continue
        q,o,a,e=p[0],p[1:5],int(p[5])-1,p[6]
        if len(set(o))!=4 or not 0<=a<4:bad+=1;print('BAD',ln[:60]);continue
        n=norm(q)
        if n in seen:dup+=1;continue
        if any(n==x or (abs(len(n)-len(x))<12 and difflib.SequenceMatcher(None,n,x).ratio()>0.88) for x in EX):dup+=1;continue
        seen.add(n)
        idx=list(range(4));rnd.shuffle(idx)
        out.append([q,[o[i] for i in idx],idx.index(a),"ব্যাখ্যা: "+e])
    docs=[]
    for i in range(0,len(out),200):
        docs.append({"id":f"gkh-{topic}-{i//200+1}","s":s,"ch":ch,"lv":4,"packer":0,"pk":out[i:i+200]})
    json.dump({"docs":docs},open(f'qx/gkh-{topic}.json','w'),ensure_ascii=False,separators=(',',':'))
    print(topic,'ok',len(out),'dup',dup,'bad',bad)
if __name__=='__main__':
    build(sys.argv[1],sys.argv[2],sys.argv[3],sum(map(ord,sys.argv[1])))
