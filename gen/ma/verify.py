# ব্যাখ্যার "রাশি = রাশি" সমতা যাচাই
import json,re,sys
from fractions import Fraction as Fr
B=str.maketrans('০১২৩৪৫৬৭৮৯','0123456789')
SUP=str.maketrans('⁰¹²³⁴⁵⁶⁷⁸⁹','0123456789')
def ev(t):
    t=t.strip();t=re.sub(r'(?<=\d),(?=\d)','',t);t=re.sub(r'(\d+) (\d+)/(\d+)',r'(\1+Fr(\2,\3))',t) if re.fullmatch(r'\d+ \d+/\d+%?',t) else t
    t=t.rstrip('%').replace('−','-').replace('×','*').replace('÷','/')
    t=re.sub(r'([⁰¹²³⁴⁵⁶⁷⁸⁹]+)',lambda m:'**'+m[1].translate(SUP),t)
    if 'Fr(' not in t:
        if not re.fullmatch(r'[\d.+\-*/() ]+',t) or not re.search(r'\d',t):return None
        t=re.sub(r'(\d+\.?\d*)',r'Fr("\1")',t);t=re.sub(r'\*\*Fr\("(\d+)"\)',r'**\1',t)
    try:return eval(t)
    except Exception:return None
bad=n=0
T=json.load(open('/tmp/maT.json'))
for q,e in T.items():
    for l in e.split('\n'):
        if l[:1]!='•':continue
        l=l.translate(B)
        for s in re.split(r'[;।,]\s|: |, | \(| হলে | তাই | এবং |→',l[2:]):
            P=[re.sub(r'^.*[^\d.+\-−×÷*/() ⁰¹²³⁴⁵⁶⁷⁸⁹%,](?=[\d(−])','',re.sub(r'\s*(টাকা|টি|জন|বছর|গ্রাম|মিটার|সে\.মি\.|ঘণ্টা|দিন|মিনিট|কিমি|বর্গফুট|বর্গমিটার|বর্গ সে\.মি\.)\b.*$','',x.strip())) for x in s.split('=')]
            V=[ev(x) for x in P]
            for a,b,x,y in zip(V,V[1:],P,P[1:]):
                if a is None or b is None:continue
                n+=1
                if a!=b and a*100!=b and a!=b*100 and abs(float(a-b))>0.006*max(1,abs(float(b))) and abs(float(a*100-b))>0.006*max(1,abs(float(b))):bad+=1;print(q[:40],'|',x,'=',y)
print('যাচাই',n,'গরমিল',bad)
