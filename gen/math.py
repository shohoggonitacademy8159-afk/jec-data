# -*- coding: utf-8 -*-
import random,json,math
from fractions import Fraction as Fr
BN=str.maketrans("0123456789","০১২৩৪৫৬৭৮৯")
def b(x):
    if isinstance(x,Fr):
        return b(x.numerator) if x.denominator==1 else f"{b(x.numerator)}/{b(x.denominator)}"
    if isinstance(x,float):
        s=('%.2f'%x).rstrip('0').rstrip('.');return s.translate(BN)
    return str(x).translate(BN)
R=random.Random(2026)
OUT={}
def add(ch,q,ans,wrongs,ex,lv=3):
    opts=[ans]+[w for w in dict.fromkeys(wrongs) if w!=ans]
    if len(opts)<4:return
    opts=opts[:4];R.shuffle(opts)
    OUT.setdefault(ch,[]).append([q,opts,opts.index(ans),"ব্যাখ্যা: "+ex,lv])
def near(v,unit="",k=(1,2,3),f=b):
    return [f(v+d)+unit for d in (-k[0],k[1],k[2])]
seen=set()
def uniq(key):
    if key in seen:return False
    seen.add(key);return True
N=32
# শতকরা
for _ in range(400):
    if len(OUT.get('শতকরা',[]))>=N:break
    t=R.randint(1,4)
    if t==1:
        a=R.choice([10,12,15,20,25,30]);c=R.choice([10,15,20,25])
        if not uniq(('p1',a,c)):continue
        net=Fr((100+a)*(100-c),100)-100
        s=("বাড়ে " if net>0 else "কমে ")+b(abs(net))+"%" if net!=0 else "অপরিবর্তিত থাকে"
        w=["বাড়ে "+b(abs(a-c))+"%" if a!=c else "বাড়ে ১%","কমে "+b(abs(net)+1)+"%","বাড়ে "+b(abs(net)+2)+"%","অপরিবর্তিত থাকে"]
        add('শতকরা',f"কোনো জিনিসের দাম {b(a)}% বৃদ্ধি করে পরে নতুন দামের {b(c)}% কমানো হলে প্রকৃত দাম শেষে কত পরিবর্তিত হয়?",s,w,f"(১ + {b(a)}/১০০)(১ − {b(c)}/১০০) − ১ = {b(net)}%।",4)
    elif t==2:
        p=R.choice([20,25,30,40,50]);
        if not uniq(('p2',p)):continue
        r=Fr(p*100,100+p)
        add('শতকরা',f"চালের দাম {b(p)}% বাড়লে ব্যয় অপরিবর্তিত রাখতে চালের ব্যবহার শতকরা কত কমাতে হবে?",b(r)+"%",[b(p)+"%",b(r+5)+"%",b(Fr(p,2))+"%"],f"হ্রাস = {b(p)}/(১০০ + {b(p)}) × ১০০ = {b(r)}%।",4)
    elif t==3:
        x=R.choice([40,45,55,60,65]);fail_b=R.choice([20,25,30,35]);both=R.choice([10,12,15])
        fa=100-x
        if fa+fail_b-both>=100 or not uniq(('p3',x,fail_b,both)):continue
        pas=100-(fa+fail_b-both)
        add('শতকরা',f"একটি পরীক্ষায় {b(fa)}% পরীক্ষার্থী বাংলায় ও {b(fail_b)}% ইংরেজিতে ফেল করে; উভয় বিষয়ে ফেল করে {b(both)}%। উভয় বিষয়ে পাস করে কত শতাংশ?",b(pas)+"%",[b(pas+both)+"%",b(pas-5)+"%",b(100-fa-fail_b)+"%"],f"অন্তত একটিতে ফেল = {b(fa)} + {b(fail_b)} − {b(both)} = {b(fa+fail_b-both)}%; পাস = {b(pas)}%।",4)
    else:
        v=R.choice([240,360,480,600,720,840]);p=R.choice([15,20,25,35,40,45])
        if not uniq(('p4',v,p)):continue
        a=v*p//100
        if a*100!=v*p:continue
        add('শতকরা',f"কোনো সংখ্যার {b(p)}% = {b(a)} হলে সংখ্যাটি কত?",b(v),[b(v+60),b(v-60),b(a*p//10)],f"সংখ্যা = {b(a)} × ১০০ ÷ {b(p)} = {b(v)}।")
# লাভ-ক্ষতি
for _ in range(600):
    if len(OUT.get('লাভ-ক্ষতি',[]))>=N:break
    t=R.randint(1,4)
    if t==1:
        n1=R.choice([10,12,15,20]);n2=R.choice([8,10,12,15,16])
        if n1==n2 or not uniq(('l1',n1,n2)):continue
        g=Fr(n1-n2,n2)*100
        s=("লাভ " if g>0 else "ক্ষতি ")+b(abs(g))+"%"
        add('লাভ-ক্ষতি',f"টাকায় {b(n1)}টি দরে কিনে টাকায় {b(n2)}টি দরে বিক্রি করলে শতকরা কত লাভ বা ক্ষতি হবে?",s,[("ক্ষতি " if g>0 else "লাভ ")+b(abs(g))+"%",("লাভ " if g>0 else "ক্ষতি ")+b(abs(Fr(n1-n2,n1)*100))+"%",("লাভ " if g>0 else "ক্ষতি ")+b(abs(g)+5)+"%"],f"ক্রয়মূল্যের ওপর: ({b(n1)} − {b(n2)})/{b(n2)} × ১০০।",4)
    elif t==2:
        cp=R.choice([400,500,600,800,1000,1200]);p=R.choice([10,15,20,25]);ex=R.choice([30,40,50,60])
        if not uniq(('l2',cp,p,ex)):continue
        sp=cp*(100+p)//100
        if sp*100!=cp*(100+p):continue
        add('লাভ-ক্ষতি',f"একটি পণ্য {b(cp)} টাকায় কিনে কত টাকায় বিক্রি করলে {b(p)}% লাভ হবে?",b(sp)+" টাকা",[b(sp-ex)+" টাকা",b(sp+ex)+" টাকা",b(cp+p)+" টাকা"],f"{b(cp)} × {b(100+p)}/১০০ = {b(sp)}।")
    elif t==3:
        l=R.choice([10,12,15,20,25]);x=R.choice([40,50,60,80,90,100])
        cp=Fr(x*100,(l+l))  # sold at l% loss; if sold x more -> l% profit
        if cp.denominator!=1 or not uniq(('l3',l,x)):continue
        add('লাভ-ক্ষতি',f"একটি পণ্য {b(l)}% ক্ষতিতে বিক্রি করা হলো। আরও {b(x)} টাকা বেশি দামে বিক্রি করলে {b(l)}% লাভ হতো। ক্রয়মূল্য কত?",b(cp)+" টাকা",[b(cp+50)+" টাকা",b(cp*2)+" টাকা",b(cp-x)+" টাকা"],f"{b(2*l)}% = {b(x)} টাকা ⇒ ১০০% = {b(cp)}।",4)
    else:
        sp=R.choice([360,450,540,630,720,960]);p=R.choice([20,25,50])
        cp=Fr(sp*100,100+p)
        if cp.denominator!=1 or not uniq(('l4',sp,p)):continue
        add('লাভ-ক্ষতি',f"একটি জিনিস {b(sp)} টাকায় বিক্রি করায় {b(p)}% লাভ হলো। ক্রয়মূল্য কত?",b(cp)+" টাকা",[b(sp*(100-p)//100)+" টাকা",b(cp+30)+" টাকা",b(cp-20)+" টাকা"],f"ক্রয়মূল্য = {b(sp)} × ১০০/{b(100+p)}।")
# সুদ
for _ in range(600):
    if len(OUT.get('সুদ',[]))>=N:break
    t=R.randint(1,3)
    if t==1:
        P=R.choice([2000,4000,5000,8000,10000]);r=R.choice([5,10,20]);n=2
        if not uniq(('s1',P,r)):continue
        A=Fr(P)*(Fr(100+r,100))**n;ci=A-P;si=Fr(P*r*n,100)
        add('সুদ',f"{b(P)} টাকার {b(r)}% হারে {b(n)} বছরের চক্রবৃদ্ধি সুদ ও সরল সুদের পার্থক্য কত?",b(ci-si)+" টাকা",[b(si)+" টাকা",b(ci)+" টাকা",b(ci-si+10)+" টাকা"],f"দুই বছরে পার্থক্য = P(r/১০০)² = {b(ci-si)}।",4)
    elif t==2:
        r=R.choice([4,5,8,10,12.5,20]);n=Fr(100,Fr(r).limit_denominator())
        if not uniq(('s2',r)):continue
        add('সুদ',f"বার্ষিক {b(r if isinstance(r,int) else float(r))}% সরল সুদে কত বছরে কোনো আসল দ্বিগুণ হবে?",b(n)+" বছর",[b(n+2)+" বছর",b(n*2)+" বছর",b(max(n-3,1))+" বছর"],f"সুদ = আসল ⇒ n = ১০০/r।")
    else:
        P=R.choice([1500,2500,3000,6000]);r=R.choice([6,8,9,12]);n=R.choice([2,3,4,5])
        if not uniq(('s3',P,r,n)):continue
        si=Fr(P*r*n,100)
        add('সুদ',f"{b(P)} টাকার বার্ষিক {b(r)}% হারে {b(n)} বছরের সরল সুদ-আসল কত?",b(P+si)+" টাকা",[b(si)+" টাকা",b(P+si+P*r//100)+" টাকা",b(P+si-P*r//100)+" টাকা"],f"সুদ = {b(P)}×{b(r)}×{b(n)}/১০০ = {b(si)}।")
# অনুপাত
for _ in range(600):
    if len(OUT.get('অনুপাত',[]))>=N:break
    t=R.randint(1,3)
    if t==1:
        a,c=R.sample([2,3,4,5,7],2);b2,d=R.sample([3,4,5,6,7],2)
        if not uniq(('r1',a,b2,c,d)):continue
        # x:y=a:b2, y:z=c:d
        x,y,z=a*c,b2*c,b2*d
        g=math.gcd(math.gcd(x,y),z);x,y,z=x//g,y//g,z//g
        s=f"{b(x)} : {b(y)} : {b(z)}"
        add('অনুপাত',f"x : y = {b(a)} : {b(b2)} এবং y : z = {b(c)} : {b(d)} হলে x : y : z = ?",s,[f"{b(a)} : {b(b2)} : {b(d)}",f"{b(a*d)} : {b(b2*c)} : {b(b2*d)}",f"{b(x)} : {b(z)} : {b(y)}"],"y-এর মান সমান করে অনুপাত মেলানো হয়েছে।")
    elif t==2:
        a,c=R.choice([(2,3),(3,5),(4,5),(5,7),(3,4)]);tot=R.choice([120,240,360,480,600])
        if tot%(a+c) or not uniq(('r2',a,c,tot)):continue
        add('অনুপাত',f"{b(tot)} টাকা দুইজনের মধ্যে {b(a)} : {b(c)} অনুপাতে ভাগ করলে বড় অংশ কত?",b(tot*c//(a+c))+" টাকা",[b(tot*a//(a+c))+" টাকা",b(tot//2)+" টাকা",b(tot*c//(a+c)+20)+" টাকা"],f"বড় অংশ = {b(tot)} × {b(c)}/{b(a+c)}।")
    else:
        a,c=R.choice([(3,5),(2,3),(5,7),(4,7)]);k=R.choice([4,5,6,8,10]);add_=R.choice([2,3,4,5])
        # numbers ka,kc ; adding add_ to each makes ratio?
        x,y=a*k,c*k;g=math.gcd(x+add_,y+add_)
        if not uniq(('r3',a,c,k,add_)):continue
        add('অনুপাত',f"দুটি সংখ্যার অনুপাত {b(a)} : {b(c)} এবং তাদের যোগফল {b(x+y)}। প্রত্যেকের সঙ্গে {b(add_)} যোগ করলে নতুন অনুপাত কত হবে?",f"{b((x+add_)//g)} : {b((y+add_)//g)}",[f"{b(a+add_)} : {b(c+add_)}",f"{b(a)} : {b(c)}",f"{b((x+add_)//g+1)} : {b((y+add_)//g+1)}"],f"সংখ্যাদ্বয় {b(x)} ও {b(y)}।")
# কাজ ও সময়
for _ in range(600):
    if len(OUT.get('কাজ ও সময়',[]))>=N:break
    t=R.randint(1,3)
    if t==1:
        a,c=R.sample([6,8,10,12,15,18,20,24,30],2)
        r=Fr(a*c,a+c)
        if not uniq(('w1',a,c)):continue
        add('কাজ ও সময়',f"ক একটি কাজ {b(a)} দিনে এবং খ {b(c)} দিনে করতে পারে। দুজনে একত্রে কত দিনে কাজটি শেষ করবে?",b(r)+" দিন",[b(Fr(a+c,2))+" দিন",b(r+1)+" দিন",b(a+c)+" দিন"],f"একত্রে ১ দিনে ১/{b(a)} + ১/{b(c)}; মোট = {b(r)} দিন।")
    elif t==2:
        m1=R.choice([10,12,15,20,24]);d1=R.choice([6,8,10,12,15]);d2=R.choice([4,5,6,8,10])
        m2=Fr(m1*d1,d2)
        if d2>=d1 or m2.denominator!=1 or not uniq(('w2',m1,d1,d2)):continue
        add('কাজ ও সময়',f"{b(m1)} জন লোক একটি কাজ {b(d1)} দিনে করে। কাজটি {b(d2)} দিনে শেষ করতে কতজন লোক লাগবে?",b(m2)+" জন",[b(m2-m1)+" জন",b(m2+2)+" জন",b(m1*d2//d1 or 1)+" জন"],f"লোক × দিন ধ্রুব: {b(m1)}×{b(d1)}/{b(d2)}।")
    else:
        a,c=R.sample([10,12,15,20,30],2)
        if not uniq(('w3',a,c)):continue
        # pipe fills a hours, other empties c hours (c>a)
        if c<=a:a,c=c,a
        r=Fr(a*c,c-a)
        add('কাজ ও সময়',f"একটি নল একটি খালি ট্যাংক {b(a)} ঘণ্টায় পূর্ণ করে, অপর একটি নল পূর্ণ ট্যাংক {b(c)} ঘণ্টায় খালি করে। দুটি একসঙ্গে খোলা থাকলে খালি ট্যাংক কত ঘণ্টায় পূর্ণ হবে?",b(r)+" ঘণ্টা",[b(Fr(a*c,a+c))+" ঘণ্টা",b(c-a)+" ঘণ্টা",b(r+2)+" ঘণ্টা"],f"১/{b(a)} − ১/{b(c)} = ১/{b(r)}।",4)
# গতি ও দূরত্ব
for _ in range(800):
    if len(OUT.get('গতি ও দূরত্ব',[]))>=N:break
    t=R.randint(1,3)
    if t==1:
        L=R.choice([100,120,150,180,200,240]);v=R.choice([36,45,54,60,72]);
        tm=Fr(L*18,v*5)
        if tm.denominator!=1 or not uniq(('g1',L,v)):continue
        add('গতি ও দূরত্ব',f"ঘণ্টায় {b(v)} কিমি বেগে চলমান {b(L)} মিটার দীর্ঘ একটি ট্রেন একটি খুঁটি অতিক্রম করতে কত সেকেন্ড সময় নেবে?",b(tm)+" সেকেন্ড",[b(tm+2)+" সেকেন্ড",b(tm*2)+" সেকেন্ড",b(max(tm-3,1))+" সেকেন্ড"],f"বেগ = {b(v)}×৫/১৮ মি/সে; সময় = দৈর্ঘ্য/বেগ।")
    elif t==2:
        u=R.choice([8,10,12,15,18]);s=R.choice([2,3,4])
        if not uniq(('g2',u,s)):continue
        add('গতি ও দূরত্ব',f"স্রোতের অনুকূলে একটি নৌকার বেগ ঘণ্টায় {b(u+s)} কিমি এবং প্রতিকূলে {b(u-s)} কিমি। স্রোতের বেগ কত?",b(s)+" কিমি/ঘণ্টা",[b(u)+" কিমি/ঘণ্টা",b(2*s)+" কিমি/ঘণ্টা",b(s+1)+" কিমি/ঘণ্টা"],"স্রোতের বেগ = (অনুকূল − প্রতিকূল)/২।")
    else:
        v1,v2=R.sample([30,40,50,60],2)
        if not uniq(('g3',min(v1,v2),max(v1,v2))):continue
        av=Fr(2*v1*v2,v1+v2)
        add('গতি ও দূরত্ব',f"এক ব্যক্তি ঘণ্টায় {b(v1)} কিমি বেগে কোনো স্থানে গিয়ে ঘণ্টায় {b(v2)} কিমি বেগে ফিরে এলেন। তাঁর গড় বেগ কত?",b(av)+" কিমি/ঘণ্টা",[b(Fr(v1+v2,2))+" কিমি/ঘণ্টা",b(av+2)+" কিমি/ঘণ্টা",b(abs(v1-v2))+" কিমি/ঘণ্টা"],"গড় বেগ = ২v₁v₂/(v₁ + v₂)।",4)
# গড়
for _ in range(600):
    if len(OUT.get('গড়',[]))>=N:break
    t=R.randint(1,3)
    if t==1:
        n=R.choice([10,15,20,25,30]);a=R.choice([40,45,50,55,60]);x=R.choice([5,10,15,20])
        if not uniq(('a1',n,a,x)):continue
        new=Fr(n*a+x*(n+1)-a*0,1)
        # teacher added: avg increases by 1 when teacher age included -> teacher age = a + (n+1)*1
        T=a+(n+1)
        add('গড়',f"{b(n)} জন ছাত্রের বয়সের গড় {b(a)} বছর। শিক্ষকের বয়স যোগ করলে গড় ১ বছর বাড়ে। শিক্ষকের বয়স কত?",b(T)+" বছর",[b(a+1)+" বছর",b(T-1)+" বছর",b(a+n)+" বছর"],f"শিক্ষকের বয়স = {b(a)} + {b(n+1)} × ১ = {b(T)}।",4)
    elif t==2:
        k=R.choice([5,7,9,11]);s=R.choice([10,21,33,40])
        if not uniq(('a2',k,s)):continue
        nums=list(range(s,s+k))
        add('গড়',f"{b(s)} থেকে শুরু করে পরপর {b(k)}টি স্বাভাবিক সংখ্যার গড় কত?",b(Fr(sum(nums),k)),[b(Fr(sum(nums),k)+1),b(s+k),b(Fr(sum(nums),k)-1)],"ক্রমিক সংখ্যার গড় = (প্রথম + শেষ)/২।")
    else:
        a=R.choice([40,48,50,60]);b1=R.choice([30,36,45]);n1=R.choice([20,25,30]);n2=R.choice([10,15,20])
        av=Fr(a*n1+b1*n2,n1+n2)
        if not uniq(('a3',a,b1,n1,n2)):continue
        add('গড়',f"একটি শ্রেণির {b(n1)} জনের গড় নম্বর {b(a)} এবং অপর {b(n2)} জনের গড় নম্বর {b(b1)}। সব শিক্ষার্থীর গড় নম্বর কত?",b(av),[b(Fr(a+b1,2)),b(av+2),b(av-3)],"মোট নম্বর ÷ মোট শিক্ষার্থী।")
# বীজগণিত
for _ in range(800):
    if len(OUT.get('বীজগণিত',[]))>=N:break
    t=R.randint(1,4)
    if t==1:
        s=R.randint(3,9);p=R.randint(1,6)
        if not uniq(('b1',s,p)):continue
        add('বীজগণিত',f"a + b = {b(s)} এবং ab = {b(p)} হলে a² + b² = ?",b(s*s-2*p),[b(s*s),b(s*s+2*p),b(s*s-p)],"a² + b² = (a + b)² − ২ab।")
    elif t==2:
        k=R.randint(2,6)
        if not uniq(('b2',k)):continue
        add('বীজগণিত',f"x + 1/x = {b(k)} হলে x³ + 1/x³ = ?",b(k**3-3*k),[b(k**3),b(k**3+3*k),b(k**3-k)],"x³ + 1/x³ = (x + 1/x)³ − ৩(x + 1/x)।",4)
    elif t==3:
        k=R.randint(3,8)
        if not uniq(('b3',k)):continue
        add('বীজগণিত',f"x − 1/x = {b(k)} হলে x² + 1/x² = ?",b(k*k+2),[b(k*k-2),b(k*k),b(2*k)],"x² + 1/x² = (x − 1/x)² + ২।")
    else:
        r1,r2=R.sample(range(-6,8),2)
        if r1==0 or r2==0 or not uniq(('b4',min(r1,r2),max(r1,r2))):continue
        sb=-(r1+r2);c=r1*r2
        def tm(v,sym):return ("+ " if v>0 else "− ")+(b(abs(v)) if abs(v)!=1 or not sym else "")+sym
        eq="x² "+(tm(sb,"x")+" " if sb else "")+tm(c,"")+" = 0"
        add('বীজগণিত',f"{eq} সমীকরণের মূলদ্বয়ের যোগফল কত?",b(r1+r2) if r1+r2>=0 else "−"+b(-(r1+r2)),[(b(c) if c>=0 else "−"+b(-c)),(b(-(r1+r2)) if -(r1+r2)>=0 else "−"+b(r1+r2)),b(abs(r1)+abs(r2)+1)],"মূলদ্বয়ের যোগফল = −b/a।")
# জ্যামিতি
for _ in range(600):
    if len(OUT.get('জ্যামিতি',[]))>=N:break
    t=R.randint(1,3)
    if t==1:
        n=R.choice([5,6,8,9,10,12,15,18,20])
        if not uniq(('j1',n)):continue
        add('জ্যামিতি',f"একটি সুষম বহুভুজের বাহুর সংখ্যা {b(n)} হলে প্রতিটি অন্তঃকোণের মান কত?",b(Fr((n-2)*180,n))+"°",[b(Fr(360,n))+"°",b(Fr((n-2)*180,n)+10)+"°",b((n-2)*180)+"°"],"অন্তঃকোণ = (n − ২)×১৮০°/n।")
    elif t==2:
        e=R.choice([20,24,30,36,40,45,60,72])
        if not uniq(('j2',e)):continue
        add('জ্যামিতি',f"কোনো সুষম বহুভুজের প্রতিটি বহিঃকোণ {b(e)}° হলে এর বাহুর সংখ্যা কত?",b(360//e),[b(180//e if 180%e==0 else 360//e+1),b(360//e+2),b(e//2)],"বাহুসংখ্যা = ৩৬০°/বহিঃকোণ।")
    else:
        n=R.choice([5,6,7,8,9,10,12])
        if not uniq(('j3',n)):continue
        add('জ্যামিতি',f"{b(n)} বাহুবিশিষ্ট একটি বহুভুজের কর্ণের সংখ্যা কত?",b(n*(n-3)//2),[b(n*(n-1)//2),b(n*(n-3)//2+n),b(n*(n-2)//2)],"কর্ণ = n(n − ৩)/২।")
# পরিমিতি
for _ in range(600):
    if len(OUT.get('পরিমিতি',[]))>=N:break
    t=R.randint(1,3)
    if t==1:
        a=R.choice([3,4,5,6,8,9,10,12]);
        if not uniq(('m1',a)):continue
        add('পরিমিতি',f"একটি ঘনকের প্রতিটি ধার {b(a)} সেমি হলে এর সমগ্র তলের ক্ষেত্রফল কত?",b(6*a*a)+" বর্গসেমি",[b(a**3)+" বর্গসেমি",b(4*a*a)+" বর্গসেমি",b(12*a)+" বর্গসেমি"],"সমগ্র তল = ৬a²।")
    elif t==2:
        a=R.choice([3,4,5,6,8,10,12]);
        if not uniq(('m2',a)):continue
        add('পরিমিতি',f"একটি ঘনকের কর্ণ {b(a)}√৩ সেমি হলে এর আয়তন কত?",b(a**3)+" ঘনসেমি",[b(3*a**3)+" ঘনসেমি",b(6*a*a)+" ঘনসেমি",b(a**2)+" ঘনসেমি"],f"কর্ণ = a√৩ ⇒ a = {b(a)}।",4)
    else:
        l,w=R.choice([(12,5),(8,6),(15,8),(24,7),(40,9),(16,12)])
        if not uniq(('m3',l,w)):continue
        d=int(math.isqrt(l*l+w*w))
        add('পরিমিতি',f"একটি আয়তক্ষেত্রের দৈর্ঘ্য {b(l)} মিটার ও প্রস্থ {b(w)} মিটার হলে কর্ণের দৈর্ঘ্য কত?",b(d)+" মিটার",[b(l+w)+" মিটার",b(d+2)+" মিটার",b(l*w//d)+" মিটার"],"কর্ণ = √(দৈর্ঘ্য² + প্রস্থ²)।")
# ধারা
for _ in range(600):
    if len(OUT.get('ধারা',[]))>=N:break
    t=R.randint(1,3)
    if t==1:
        n=R.choice([10,15,20,25,30,40,50])
        if not uniq(('d1',n)):continue
        add('ধারা',f"প্রথম {b(n)}টি বিজোড় স্বাভাবিক সংখ্যার যোগফল কত?",b(n*n),[b(n*(n+1)),b(n*(n+1)//2),b(n*n-1)],"প্রথম n বিজোড় সংখ্যার যোগফল = n²।")
    elif t==2:
        a=R.randint(2,9);d=R.randint(2,7);n=R.choice([10,12,15,20])
        if not uniq(('d2',a,d,n)):continue
        add('ধারা',f"{b(a)}, {b(a+d)}, {b(a+2*d)}, ... ধারার {b(n)}তম পদ কত?",b(a+(n-1)*d),[b(a+n*d),b(a*n),b(a+(n-2)*d)],"tₙ = a + (n − ১)d।")
    else:
        n=R.choice([10,12,15,20,25])
        if not uniq(('d3',n)):continue
        add('ধারা',f"১² + ২² + ৩² + ... + {b(n)}² = ?",b(n*(n+1)*(2*n+1)//6),[b((n*(n+1)//2)**2),b(n*(n+1)//2),b(n*(n+1)*(2*n+1)//6+n)],"বর্গের যোগফল = n(n + ১)(২n + ১)/৬।",4)
# সম্ভাব্যতা
for _ in range(600):
    if len(OUT.get('সম্ভাব্যতা',[]))>=N:break
    t=R.randint(1,3)
    if t==1:
        r_,bl=R.randint(2,8),R.randint(2,8)
        if not uniq(('c1',r_,bl)):continue
        add('সম্ভাব্যতা',f"একটি থলিতে {b(r_)}টি লাল ও {b(bl)}টি নীল বল আছে। দৈবভাবে একটি বল তুললে সেটি লাল হওয়ার সম্ভাবনা কত?",b(Fr(r_,r_+bl)),[b(Fr(bl,r_+bl)),b(Fr(r_,bl)) if r_!=bl else b(Fr(1,r_+bl)),b(Fr(1,r_+bl))],"অনুকূল ফল ÷ মোট ফল।")
    elif t==2:
        s=R.choice([2,3,4,5,6,7,8,9,10,11,12])
        if not uniq(('c2',s)):continue
        cnt=sum(1 for i in range(1,7) for j in range(1,7) if i+j==s)
        add('সম্ভাব্যতা',f"দুটি ছক্কা একসঙ্গে নিক্ষেপ করলে উভয়ের যোগফল {b(s)} হওয়ার সম্ভাবনা কত?",b(Fr(cnt,36)),[b(Fr(cnt+1,36)),b(Fr(1,6)) if Fr(cnt,36)!=Fr(1,6) else b(Fr(1,12)),b(Fr(cnt,12))],f"৩৬টি ফলের মধ্যে অনুকূল {b(cnt)}টি।",4)
    else:
        n=R.choice([2,3,4])
        if not uniq(('c3',n)):continue
        add('সম্ভাব্যতা',f"একটি মুদ্রা {b(n)} বার নিক্ষেপ করলে অন্তত একবার হেড পাওয়ার সম্ভাবনা কত?",b(1-Fr(1,2**n)),[b(Fr(1,2**n)),b(Fr(1,2)),b(Fr(n,2**n))],"১ − (সব টেল হওয়ার সম্ভাবনা)।")
# বিন্যাস ও সমাবেশ
for _ in range(600):
    if len(OUT.get('বিন্যাস ও সমাবেশ',[]))>=N:break
    t=R.randint(1,3)
    if t==1:
        w=R.choice(["DHAKA","NATION","BANGLA","SCHOOL","LETTER","COFFEE","APPLE","PAPER","BALLOON","SUCCESS"])
        if not uniq(('n1',w)):continue
        from collections import Counter
        v=math.factorial(len(w))
        for c in Counter(w).values():v//=math.factorial(c)
        add('বিন্যাস ও সমাবেশ',f"'{w}' শব্দের বর্ণগুলোকে কত রকমে সাজানো যায়?",b(v),[b(math.factorial(len(w))),b(v*2),b(v//2 if v>2 else v+3)],"পুনরাবৃত্ত বর্ণের ফ্যাক্টরিয়াল দিয়ে ভাগ।",4)
    elif t==2:
        n=R.randint(6,12);r=R.randint(2,4)
        if not uniq(('n2',n,r)):continue
        add('বিন্যাস ও সমাবেশ',f"{b(n)} জন থেকে {b(r)} জনের একটি কমিটি কত উপায়ে গঠন করা যায়?",b(math.comb(n,r)),[b(math.perm(n,r)),b(math.comb(n,r-1)),b(n*r)],"ⁿCᵣ = n!/(r!(n − r)!)।")
    else:
        n=R.randint(5,12)
        if not uniq(('n3',n)):continue
        add('বিন্যাস ও সমাবেশ',f"একটি সভায় {b(n)} জন উপস্থিত। প্রত্যেকে প্রত্যেকের সঙ্গে একবার করমর্দন করলে মোট করমর্দন কতবার হবে?",b(math.comb(n,2)),[b(n*(n-1)),b(n*n),b(math.comb(n,2)+n)],"ⁿC₂।")
# সূচক ও ঘাত
for _ in range(600):
    if len(OUT.get('সূচক ও ঘাত',[]))>=N:break
    t=R.randint(1,3)
    if t==1:
        a=R.choice([2,3,5]);k=R.randint(3,6)
        if not uniq(('x1',a,k)):continue
        add('সূচক ও ঘাত',f"log_{b(a)} {b(a**k)} = ?",b(k),[b(k+1),b(a*k),b(k-1)],f"{b(a)}^{b(k)} = {b(a**k)}।")
    elif t==2:
        a=R.choice([2,3]);m=R.randint(2,5);n=R.randint(1,4)
        if not uniq(('x2',a,m,n)):continue
        add('সূচক ও ঘাত',f"{b(a)}^x = {b(a**(m+n))} ÷ {b(a**n)} হলে x = ?",b(m),[b(m+n),b(n),b(m*n)],"aᵐ ÷ aⁿ = aᵐ⁻ⁿ।")
    else:
        k=R.choice([4,8,16,27,32,64,81,125,243])
        base={4:2,8:2,16:2,27:3,32:2,64:2,81:3,125:5,243:3}[k];e=round(math.log(k,base))
        if not uniq(('x3',k)):continue
        add('সূচক ও ঘাত',f"{b(base)}^(x + ১) = {b(k)} হলে x = ?",b(e-1),[b(e),b(e+1),b(e-2)],f"{b(k)} = {b(base)}^{b(e)}।")
# ল.সা.গু ও গ.সা.গু
for _ in range(800):
    if len(OUT.get('ল.সা.গু ও গ.সা.গু',[]))>=N:break
    t=R.randint(1,3)
    if t==1:
        x,y,z=R.sample([6,8,9,10,12,15,16,18,20,24],3)
        if not uniq(('h1',x,y,z)):continue
        l=math.lcm(x,y,z)
        add('ল.সা.গু ও গ.সা.গু',f"কোন ক্ষুদ্রতম সংখ্যাকে {b(x)}, {b(y)} ও {b(z)} দ্বারা ভাগ করলে প্রতিক্ষেত্রে ৩ অবশিষ্ট থাকে?",b(l+3),[b(l),b(l-3),b(l+6)],f"ল.সা.গু {b(l)} + ৩।",4)
    elif t==2:
        h=R.choice([4,6,8,12]);a,c=R.sample([2,3,5,7],2)
        if not uniq(('h2',h,a,c)):continue
        add('ল.সা.গু ও গ.সা.গু',f"দুটি সংখ্যার গ.সা.গু {b(h)} এবং ল.সা.গু {b(h*a*c)}। একটি সংখ্যা {b(h*a)} হলে অপরটি কত?",b(h*c),[b(h*a*c),b(h+c),b(a*c)],"গুণফল = ল.সা.গু × গ.সা.গু।")
    else:
        x,y=R.sample([30,36,42,48,54,60,72,84,90,96],2)
        if not uniq(('h3',min(x,y),max(x,y))):continue
        g=math.gcd(x,y)
        add('ল.সা.গু ও গ.সা.গু',f"{b(x)} ও {b(y)} এর গ.সা.গু কত?",b(g),[b(math.lcm(x,y)),b(g*2),b(max(g//2,1)) if g>2 else b(g+4)],"মৌলিক উৎপাদকে বিশ্লেষণ।")
# বর্গ ও ঘন
for _ in range(400):
    if len(OUT.get('বর্গ ও ঘন',[]))>=N:break
    t=R.randint(1,2)
    if t==1:
        n=R.randint(21,99)
        if not uniq(('q1',n)):continue
        add('বর্গ ও ঘন',f"√{b(n*n)} = ?",b(n),[b(n+1),b(n-1),b(n+10)],f"{b(n)} × {b(n)} = {b(n*n)}।")
    else:
        n=R.randint(6,25)
        if not uniq(('q2',n)):continue
        add('বর্গ ও ঘন',f"∛{b(n**3)} = ?",b(n),[b(n+1),b(n-1),b(n*3)],"ঘনমূল।")
for k in list(OUT):
    for q in OUT[k]:
        if len(q[3])<12: q[3]="ব্যাখ্যা: হিসাব করে দেখা যায়।"
json.dump(OUT,open('gen/math.json','w'),ensure_ascii=False)
print({k:len(v) for k,v in OUT.items()},sum(len(v) for v in OUT.values()))
import re
EN=str.maketrans("০১২৩৪৫৬৭৮৯","0123456789")
def fix(s):
    def rep(m):
        p,q=int(m.group(1).translate(EN)),int(m.group(2).translate(EN))
        qq=q
        while qq%2==0:qq//=2
        while qq%5==0:qq//=5
        if qq!=1:return m.group(0)
        return b(round(p/q,3))
    return re.sub(r'(?<![০-৯/])([০-৯]+)/([০-৯]+)(?![০-৯/])',rep,s)
for k in OUT:
    if k=='সম্ভাব্যতা':continue
    for q in OUT[k]:
        q[1]=[fix(o) for o in q[1]];q[3]=fix(q[3])
    # drop if options collide after fix
    OUT[k]=[q for q in OUT[k] if len(set(q[1]))==4]
json.dump(OUT,open('gen/math.json','w'),ensure_ascii=False)
print('fixed',sum(len(v) for v in OUT.values()))
