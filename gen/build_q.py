# ডুপ্লিকেট-বর্জনসহ বিল্ড; উদ্ধৃত শব্দ ভিন্ন হলে ডুপ্লিকেট ধরা হয় না; প্রতি ডকে সর্বোচ্চ ২০০
import json,sys,re,random,difflib,os
sys.path.insert(0,'.')
from build_gk import norm,existing
def qt(s): return tuple(re.findall(r"'([^']+)'",s))
def build(srcs,s,name,lv,seed=7):
    f=f'qx/{name}.json'
    if os.path.exists(f):os.remove(f)
    EX=[(norm(x),qt(x)) for x in existing()]
    idx={}
    for n,t in EX: idx.setdefault(n[:6],[]).append((n,t))
    rnd=random.Random(seed);by={};seen=set();dup=[];bad=0
    for src in srcs:
     for ln in open(src,encoding='utf-8'):
        ln=ln.strip()
        if not ln:continue
        p=ln.split('|')
        if len(p)!=8 or len(set(p[2:6]))!=4:bad+=1;print('BAD',ln[:70]);continue
        ch,q,o,a,e=p[0],p[1],p[2:6],int(p[6])-1,p[7]
        n=norm(q);t=qt(q);key=(n,o[a])
        if key in seen:dup.append(q);continue
        hit=False
        for x,xt in EX:
            if abs(len(n)-len(x))<10 and (x==n or difflib.SequenceMatcher(None,n,x).quick_ratio()>0.9 and difflib.SequenceMatcher(None,n,x).ratio()>0.9):
                if t and xt and t!=xt:continue
                hit=True;break
        if hit:dup.append(q);continue
        seen.add(key);i=list(range(4));rnd.shuffle(i)
        by.setdefault(ch,[]).append([q,[o[k] for k in i],i.index(a),"ব্যাখ্যা: "+e])
    docs=[];j=0
    for ch,L in sorted(by.items()):
        rnd.shuffle(L)
        for k in range(0,len(L),200):
            j+=1;docs.append({"id":f"{name}-{j}","s":s,"ch":ch,"lv":lv,"packer":0,"pk":L[k:k+200]})
    json.dump({"docs":docs},open(f,'w'),ensure_ascii=False,separators=(',',':'))
    open(f'/tmp/{name}-dups.txt','w').write('\n'.join(dup))
    print(name,sum(len(v) for v in by.values()),'dup',len(dup),'bad',bad)
    for d in docs:print(' ',d['id'],d['ch'],len(d['pk']))
if __name__=='__main__':build(sys.argv[4:],sys.argv[1],sys.argv[2],int(sys.argv[3]))
