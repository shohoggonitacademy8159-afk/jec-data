import re,json,random,collections,glob,sys
D='/home/claude/jec-data/';B={};k=0
for l in open(D+'gen/age/b.txt',encoding='utf8'):
    l=l.strip()
    if l[:2]=='%%':k=l[2:];assert k not in B;B[k]=[]
    elif l:B[k].append(l)
C=[];q=None
for l in open(D+'gen/age/a.txt',encoding='utf8'):
    l=l.strip()
    if not l:continue
    if l[:3]=='## ':C.append([l[3:],[]]);continue
    if re.match(r'Q[123] ',l):q={'l':int(l[1]),'q':l[3:],'w':[]};C[-1][1].append(q)
    elif l[:2] in('A ','W '):
        o,e=l[2:].split(' ~ ',1)
        if l[0]=='A':q['a']=(o,e)
        else:q['w'].append((o,e))
    elif l[:2]=='B ':q['b']=l[2:].split()
    else:raise SystemExit('? '+l)
old=set();N=lambda t:re.sub(r'\W','',t).lower()
for f in glob.glob(D+'qx/*.json'):
    if 'engl-age' in f or 'manifest' in f:continue
    for x in (json.load(open(f)).get('docs') or []):
        for z in x.get('pk',[]):old.add(N(z[0]))
r=random.Random(7);docs=[];seen=set();used=set();tot=0;lg=0;pos=collections.Counter();lv=collections.Counter()
for i,(ch,qs) in enumerate(C,1):
    pk=[];bag=[];LV=[]
    for z in sorted(qs,key=lambda z:z['l']):
        O=[z['a']]+z['w'];assert len(O)==4==len({o.lower() for o,_ in O}),z['q']
        n=N(z['q']);assert n not in seen and n not in old,z['q'];seen.add(n)
        if not bag:bag=[0,1,2,3];r.shuffle(bag)
        p=bag.pop();w=z['w'][:];r.shuffle(w);w.insert(p,z['a']);pos[p]+=1;lv[z['l']]+=1
        used|=set(z['b']);lg+=len(z['a'][0])>max(len(o) for o,_ in z['w'])
        e=f"✅ {z['a'][0]}: {z['a'][1]}\n\n"+'\n\n'.join('\n'.join(B[b]) for b in z['b'])+'\n\n'+'\n'.join(f"❌ {o}: {t}" for o,t in w if o!=z['a'][0])
        pk.append([z['q'],[o for o,_ in w],p,e]);LV.append(z['l'])
    tot+=len(pk);docs+=[{'id':f'engl-age-{i}-{a}','s':'engl','ch':ch,'lv':v,'pk':[y for y,m in zip(pk,LV) if m==a],'packer':0} for a,v in((1,1),(2,2),(3,4))];print(ch,len(pk))
json.dump({'docs':docs},open(D+'qx/engl-age.json','w',encoding='utf8'),ensure_ascii=False,separators=(',',':'))
print(tot,'level',dict(lv),'pos',dict(pos),'answer longest',lg,'unused',set(B)-used)
L=sorted(len(z[3]) for d in docs for z in d['pk']);print(L[0],L[len(L)//2],L[-1])
