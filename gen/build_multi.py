import json,sys,re,random,difflib,glob,os
sys.path.insert(0,'.')
from build_gk import norm,existing
def build(src,s,name,lv,seed):
    f=f'qx/{name}.json'
    if os.path.exists(f):os.remove(f)
    EX=existing()
    rnd=random.Random(seed);by={};seen=set();dup=bad=0
    for ln in open(src,encoding='utf-8'):
        ln=ln.strip()
        if not ln:continue
        p=ln.split('|')
        if len(p)!=8:bad+=1;print('BAD',ln[:60]);continue
        ch,q,o,a,e=p[0],p[1],p[2:6],int(p[6])-1,p[7]
        if len(set(o))!=4:bad+=1;print('BADO',ln[:60]);continue
        n=norm(q)
        if n in seen or any(n==x or (abs(len(n)-len(x))<10 and difflib.SequenceMatcher(None,n,x).ratio()>0.9) for x in EX):dup+=1;continue
        seen.add(n);i=list(range(4));rnd.shuffle(i)
        by.setdefault(ch,[]).append([q,[o[k] for k in i],i.index(a),"ব্যাখ্যা: "+e])
    docs=[{"id":f"{name}-{j+1}","s":s,"ch":ch,"lv":lv,"packer":0,"pk":L} for j,(ch,L) in enumerate(sorted(by.items()))]
    json.dump({"docs":docs},open(f'qx/{name}.json','w'),ensure_ascii=False,separators=(',',':'))
    print(name,sum(len(v) for v in by.values()),'dup',dup,'bad',bad)
if __name__=='__main__':build(sys.argv[1],sys.argv[2],sys.argv[3],int(sys.argv[4]),7)
