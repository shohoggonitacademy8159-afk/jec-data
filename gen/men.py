# -*- coding: utf-8 -*-
import random,json,math,datetime
BN=str.maketrans("0123456789","০১২৩৪৫৬৭৮৯")
def b(x):return str(x).translate(BN)
R=random.Random(77);OUT={};seen=set()
def add(ch,q,ans,wr,ex,lv=3):
    o=[ans]+[w for w in dict.fromkeys(wr) if w!=ans]
    if len(o)<4 or q in seen:return
    seen.add(q);o=o[:4];R.shuffle(o);OUT.setdefault(ch,[]).append([q,o,o.index(ans),"ব্যাখ্যা: "+ex,lv])
N=30
# সংখ্যা সিরিজ
while len(OUT.get('সংখ্যা সিরিজ',[]))<N:
    t=R.randint(1,5);a=R.randint(2,9)
    if t==1:
        d=R.randint(3,9);s=[a+i*d for i in range(5)];nx=a+5*d;ex=f"প্রতিবার {b(d)} যোগ।"
    elif t==2:
        r=R.choice([2,3]);s=[a*r**i for i in range(5)];nx=a*r**5;ex=f"প্রতিবার {b(r)} দিয়ে গুণ।"
    elif t==3:
        s=[];v=a
        for i in range(5):s.append(v);v+=i+1+a%3
        nx=v;ex="পার্থক্য ক্রমান্বয়ে ১ করে বাড়ে।"
    elif t==4:
        st=R.randint(1,6);s=[(st+i)**2 for i in range(5)];nx=(st+5)**2;ex="ক্রমিক সংখ্যার বর্গ।"
    else:
        s=[a];
        for i in range(4):s.append(s[-1]*2+1)
        nx=s[-1]*2+1;ex="আগের সংখ্যা × ২ + ১।"
    add('সংখ্যা সিরিজ',"ধারাটির পরের সংখ্যা কত? "+", ".join(b(x) for x in s)+", ?",b(nx),[b(nx+1),b(nx-2),b(nx+s[-1]-s[-2])],ex,4 if t in(3,5) else 3)
# কোডিং-ডিকোডিং
words=["DHAKA","RIVER","PAPER","LIGHT","MONEY","WATER","TIGER","CLOUD","EARTH","SMILE","BRAVE","CHAIR","GREEN","HOUSE","PLANT","STONE","TRAIN","QUEEN","FIELD","NIGHT","BREAD","OCEAN","MANGO","SHIRT","FRUIT","STORM","GLASS","SWEET","BLOOD","DREAM"]
def sh(w,k):return "".join(chr((ord(c)-65+k)%26+65) for c in w)
for w in words:
    if len(OUT.get('কোডিং-ডিকোডিং',[]))>=N:break
    k=R.choice([1,2,3,-1,-2]);w2=R.choice([x for x in words if x!=w])
    add('কোডিং-ডিকোডিং',f"কোনো সংকেতে '{w}' কে '{sh(w,k)}' লেখা হয়। একই সংকেতে '{w2}' কে কী লেখা হবে?",sh(w2,k),[sh(w2,-k),sh(w2,k+1),sh(w2[::-1],k)],f"প্রতিটি বর্ণ বর্ণমালায় {b(abs(k))} ঘর {'সামনে' if k>0 else 'পেছনে'} সরানো হয়েছে।",4)
# দিক ও দূরত্ব
D=[(0,1,'উত্তর'),(1,0,'পূর্ব'),(0,-1,'দক্ষিণ'),(-1,0,'পশ্চিম')]
trip=[(3,4),(6,8),(5,12),(8,6),(9,12),(12,5),(4,3),(8,15),(12,16),(15,20),(7,24),(20,21)]
for a,c in trip*3:
    if len(OUT.get('দিক ও দূরত্ব',[]))>=N:break
    i=R.randint(0,3);turn=R.choice([1,-1]);j=(i+turn)%4
    x=D[i][0]*a+D[j][0]*c;y=D[i][1]*a+D[j][1]*c;dist=math.isqrt(x*x+y*y)
    if dist*dist!=x*x+y*y:continue
    q=f"এক ব্যক্তি {b(a)} কিমি {D[i][2]} দিকে গিয়ে {'ডানে' if turn==1 else 'বামে'} ঘুরে {b(c)} কিমি গেলেন। যাত্রাবিন্দু থেকে তিনি কত দূরে আছেন?"
    add('দিক ও দূরত্ব',q,b(dist)+" কিমি",[b(a+c)+" কিমি",b(abs(a-c))+" কিমি",b(dist+2)+" কিমি"],"পিথাগোরাসের সূত্র: √(a² + b²)।")
# বয়স ও র‍্যাংক
while len(OUT.get('বয়স ও র‍্যাংক',[]))<N:
    t=R.randint(1,2)
    if t==1:
        f=R.randint(1,40);bk=R.randint(1,40)
        add('বয়স ও র‍্যাংক',f"একটি সারিতে রহিম সামনে থেকে {b(f)}তম এবং পেছন থেকে {b(bk)}তম। সারিতে মোট কতজন আছে?",b(f+bk-1),[b(f+bk),b(f+bk+1),b(f+bk-2)],"মোট = সামনে থেকে + পেছন থেকে − ১।")
    else:
        s=R.randint(5,15);k=R.choice([3,4,5]);y=R.randint(3,8)
        fa=k*s
        add('বয়স ও র‍্যাংক',f"বর্তমানে পিতার বয়স পুত্রের বয়সের {b(k)} গুণ। পুত্রের বয়স এখন {b(s)} বছর হলে {b(y)} বছর পর পিতার বয়স পুত্রের বয়সের কত গুণ হবে?",(b(fa+y)+"/"+b(s+y)) if (fa+y)%(s+y) else b((fa+y)//(s+y)),[b(k),b(k-1),b(k+1)],f"{b(y)} বছর পর বয়স {b(fa+y)} ও {b(s+y)}।")
# ঘড়ি ও ক্যালেন্ডার
DAYS=["সোমবার","মঙ্গলবার","বুধবার","বৃহস্পতিবার","শুক্রবার","শনিবার","রবিবার"]
MON=["জানুয়ারি","ফেব্রুয়ারি","মার্চ","এপ্রিল","মে","জুন","জুলাই","আগস্ট","সেপ্টেম্বর","অক্টোবর","নভেম্বর","ডিসেম্বর"]
while len(OUT.get('ঘড়ি ও ক্যালেন্ডার',[]))<N:
    t=R.randint(1,2)
    if t==1:
        h=R.randint(1,11);m=R.choice([0,10,15,20,30,40,45,50])
        ang=abs(30*h-5.5*m);ang=min(ang,360-ang)
        s=b(int(ang)) if ang==int(ang) else b(ang).replace('.5',' ১/২').replace('.৫',' ১/২')
        a2=ang+30 if ang+30<=180 else ang-30
        add('ঘড়ি ও ক্যালেন্ডার',f"ঘড়িতে যখন {b(h)}টা বেজে {b(m)} মিনিট, তখন ঘণ্টা ও মিনিটের কাঁটার মধ্যবর্তী কোণ কত?",s+"°",[(b(int(a2)) if a2==int(a2) else b(int(a2))+" ১/২")+"°",b(abs(30*h-6*m) % 360)+"°",b(30*h)+"°"],"কোণ = |৩০H − ১১M/২|।",4)
    else:
        d=datetime.date(R.randint(2024,2028),R.randint(1,12),R.randint(1,28));k=R.choice([10,15,20,25,30,45,50,60,100])
        e=d+datetime.timedelta(days=k)
        add('ঘড়ি ও ক্যালেন্ডার',f"{b(d.day)} {MON[d.month-1]} {b(d.year)} তারিখ {DAYS[d.weekday()]} হলে এর {b(k)} দিন পর কী বার হবে?",DAYS[e.weekday()],[DAYS[(e.weekday()+1)%7],DAYS[(e.weekday()-1)%7],DAYS[(e.weekday()+3)%7]],f"{b(k)} ÷ ৭-এর ভাগশেষ {b(k%7)}।")
json.dump(OUT,open('gen/men.json','w'),ensure_ascii=False)
print({k:len(v) for k,v in OUT.items()})
