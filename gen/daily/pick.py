# দৈনিক ফ্রি পরীক্ষার ৩২০ সেট × ১০ প্রশ্ন -> qx/xp/daily.json {"p":{},"dl":{"s":["id.idx,...",...]}}; আগের সেট বদলাতে হলে seed বদলান
import json,re,random,collections,sys
sys.path[:0]=['/home/claude/jec-data/gen/opt']
import scan
Q='/home/claude/jec-data/qx/';N=320;R=random.Random(20261225)
m=json.load(open(Q+'manifest.json'));xp={}
for f in m['xpf']:xp.update(json.load(open(Q+f))['p'])
def pat(r):
    q=r[5];p=xp.get(r[1])
    if r[0]!='app' or not p:return q
    if 'k' in p:
        t=p['k'].get('¦'.join([q[0]]+q[1]));p=t or {}
    q=list(q)
    if 'q' in p:
        for i,v in enumerate(p['q']):
            if i<len(q):q[i]=v
            else:q.append(v)
    elif 'e' in p:
        while len(q)<4:q.append('')
        q[3]=p['e']
    return q
STALE=re.compile(r'বর্তমান|সর্বশেষ|সাম্প্রতিক|এখন|চলতি|সম্প্রতি|২০২[৩-৯]|202[3-9]|current|latest|এ পর্যন্ত|সর্বোচ্চ রপ্তানি|নিচের চিত্র|চিত্রে|অনুচ্ছেদটি পড়|উদ্দীপক')
XCH=re.compile(r'সাম্প্রতিক|নোবেল|জব সলিউশন|চলমান|নৈতিকতা')
def ok(r,q,mn):
    if len(q)<4 or len(q[1])!=4 or len(set(map(str,q[1])))!=4:return False
    e=q[3] or ''
    if len(e)<mn or len(q[0])>150 or max(len(str(o)) for o in q[1])>70:return False
    return not(STALE.search(q[0]) or STALE.search(' '.join(map(str,q[1]))) or XCH.search(r[4]))
def osim(q):
    o=[str(x) for x in q[1]];a=q[2];s=[scan.sim(o[a],o[i]) for i in range(4) if i!=a];return sum(s)/3
def tpl(q):
    t=re.sub(r"[‘'\"“].*?[’'\"”]",'#',q[0]);t=re.sub(r'[০-৯\d.,/]+','N',t);return t[:60]
A=scan.load();P=collections.defaultdict(list);seen=set()
for r in A:
    q=pat(r);k=re.sub(r'\W','',q[0])
    if r[0].startswith(('jsol','qbj')) :continue
    P[r[3]].append((r,q,k))
def choose(subs,n,mn,tc,cc=.34,need=None):
    C=collections.defaultdict(list);T=collections.Counter();U=collections.Counter()
    for s in subs:
        for r,q,k in P[s]:
            if ok(r,q,mn) and (not need or need(r,q)):C[r[4]].append((osim(q)+R.random()*.5,r,q,k))
    for c in C:C[c].sort(key=lambda x:-x[0])
    out=[];cap=max(6,int(n*cc));chs=sorted(C,key=lambda c:-len(C[c]))
    while len(out)<n:
        g=0
        for c in chs:
            # বড় অধ্যায় বেশি বার
            for _ in range(1+min(3,len(C[c])//150)):
                if len(out)>=n or U[c]>=cap:break
                while C[c]:
                    _s,r,q,k=C[c].pop(0);t=tpl(q)
                    if k in seen or T[t]>=tc:continue
                    seen.add(k);T[t]+=1;U[c]+=1;out.append((r,q));g+=1;break
        if not g:break
    print(subs,'চাই',n,'পেয়েছি',len(out),U.most_common(8));return out
full=lambda r,q:'📖' in q[3]
S=[('bl',choose(['bl'],N,100,14,need=full)),('bs',choose(['bs'],N,100,14,need=full)),('eng',choose(['eng'],2*N,45,14,.12)),('math',choose(['math'],2*N,45,7,.1)),('gkbd',choose(['gkbd'],2*N,110,20)),('gkint',choose(['gkint'],N,30,20)),('sci',choose(['sci','it'],N,18,20))]
if __name__=='__main__':
    # একই অধ্যায় পরপর না পড়ে এমনভাবে ছড়ানো
    def spread(L,k):
        g=collections.defaultdict(list)
        for x in L:g[x[0][4]].append(x)
        for c in g:R.shuffle(g[c])
        o=[];pos=[]
        for c,v in g.items():
            for i,x in enumerate(v):pos.append(((i+R.random())/len(v),x))
        return [x for _,x in sorted(pos,key=lambda y:y[0])]
    days=[[] for _ in range(N)]
    for s,L in S:
        k=len(L)//N;L=spread(L,k)
        assert len(L)==k*N,(s,len(L))
        for i in range(N):
            for j in range(k):days[i].append(L[i*k+j])
    ref=lambda r:r[1]+('.'+str(r[2]) if r[2] or multi[r[1]] else '')
    multi=collections.defaultdict(bool);cn=collections.Counter(r[1] for r in A)
    for k,v in cn.items():multi[k]=v>1
    s=[','.join(ref(r) for r,q in d) for d in days];al=[x for d in s for x in d.split(',')]
    assert len(al)==len(set(al))==N*10
    json.dump({'p':{},'dl':{'n':10,'s':s}},open(Q+'xp/daily.json','w'),ensure_ascii=False,separators=(',',':'))
    json.dump([[[r[3],r[4],q] for r,q in d] for d in days],open('/tmp/w/days.json','w'),ensure_ascii=False)
    import os;print('size',os.path.getsize(Q+'xp/daily.json'))
