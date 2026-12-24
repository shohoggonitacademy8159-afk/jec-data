#!/usr/bin/env python3
"""ব্যাকরণ ব্যাখ্যা: build.py N → qN.json (প্রশ্নতালিকা) + eN*.txt → qx/*.json-এ ব্যাখ্যা বসায়।
T নাম=মূল ধারণা | G অপশন=অর্থ | @ক্রম নাম (নাম=T) | =সঠিকের ব্যাখ্যা | -অপশন=ব্যাখ্যা | -*=বাকি সবের ব্যাখ্যা | !o=নতুন;;অপশন | !a=সঠিক | !q=প্রশ্ন"""
import sys,re,os,json,glob
D=os.path.dirname(os.path.abspath(__file__));N=sys.argv[1]
L=json.load(open(f'{D}/q{N}.json',encoding='utf-8'));T={};G={};E={};c=None;err=[]
for f in [D+'/g.txt']+sorted(glob.glob(f'{D}/e{N}*.txt')):
    for l in open(f,encoding='utf-8'):
        l=l.rstrip('\n')
        if not l.strip(): continue
        if l[:2] in('T ','G '): k,v=l[2:].split('=',1);(T if l[0]=='T' else G)[k.strip()]=v.strip()
        elif l[0]=='@':
            p=l[1:].split(None,1);i=int(p[0])
            if i in E: err.append(f'দ্বিগুণ @{i}')
            c=E[i]={'t':p[1].strip() if len(p)>1 else '','e':'','w':{}}
        elif l[0]=='=': c['e']=l[1:].strip()
        elif l[0]=='-': k,v=('*',l[3:]) if l.startswith('-*=') else l[1:].split(' => ',1) if ' => ' in l else l[1:].split('=',1);c['w'][k.strip()]=v.strip()
        elif l[0]=='!': c[l[1]]=l[3:].strip()
        else: sys.exit('BAD '+f+': '+l)
V={'দ্বিতীয়া':'দ্বিতীয়া বিভক্তি: কে, রে','২য়া':'দ্বিতীয়া বিভক্তি: কে, রে','তৃতীয়া':'তৃতীয়া: দ্বারা, দিয়া, কর্তৃক','৩য়া':'তৃতীয়া: দ্বারা, দিয়া, কর্তৃক','পঞ্চমী':'পঞ্চমী: হতে, থেকে, চেয়ে','৫মী':'পঞ্চমী: হতে, থেকে, চেয়ে','সপ্তমী':'সপ্তমী: এ, য়, তে','৭মী':'সপ্তমী: এ, য়, তে'}
def desc(o,w):
    if o in w: return w[o]
    if o in G: return G[o]
    m=re.match(r'(কর্তা|কর্তৃ|কর্ম|করণ|অপাদান|অধিকরণ|সম্প্রদান|সম্বন্ধ|কর্তায়|কর্মে|করণে|অপাদানে|অধিকরণে|সম্প্রদানে)( ?কারক)?( (.+))?$',o)
    if m:
        b=m[1].replace('কর্তায়','কর্তা').replace('কর্তৃ','কর্তা');b=b if b in('কর্তা','কর্ম','করণ','অপাদান','অধিকরণ','সম্প্রদান','সম্বন্ধ') else b[:-1]
        v=V.get((m[4] or '').strip());return G['কা:'+b]+(f' ({v})' if v else '')
    if '*' in w: return w['*']
Q={(z[1],tuple(z[2])):(i,z) for i,z in enumerate(L)};R={}
for i,z in enumerate(L):
    if i not in E: err.append(f'বাকি {i}: {z[1]}');continue
    c=E[i];o=[x.strip() for x in c['o'].split(';;')] if 'o' in c else z[2];a=o.index(c['a']) if 'a' in c else z[3];w=c['w']
    if not c['e']: err.append(f'ব্যাখ্যা নেই {i}')
    if c['t'] and c['t'] not in T: err.append(f'T নেই {i} {c["t"]}')
    for k in w:
        if k!='*' and k not in o or k==o[a]: err.append(f'বাড়তি -{k} @{i}')
    x=[f'✅ {o[a]}: {c["e"]}']
    if c['t'] in T: x.append(f'📖 মূল ধারণা: {T[c["t"]]}')
    for j,y in enumerate(o):
        if j==a: continue
        d=desc(y,w)
        if not d: err.append(f'বর্ণনা নেই @{i} {y}')
        x.append(f'❌ {y}: {d}')
    R[(z[1],tuple(z[2]))]=[c.get('q',z[1]),o,a,'\n'.join(x)]
if err: print('\n'.join(err));print('ERR',len(err));sys.exit(1)
n=0;hit=set()
for f in sorted(glob.glob(D+'/../../qx/*.json')):
    d=json.load(open(f,encoding='utf-8'));ch=0
    for x in d.get('docs',[]):
        if x.get('s')!='bl': continue
        for q in x.get('pk') or [x['q']]:
            k=(q[0],tuple(q[1]))
            if k in R: q[:4]=R[k];ch+=1;hit.add(k)
    if ch: json.dump(d,open(f,'w',encoding='utf-8'),ensure_ascii=False,separators=(',',':'));print(os.path.basename(f),ch);n+=ch
print('OK',n,'of',len(L),'unmatched',len(R)-len(hit))
