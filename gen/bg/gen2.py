#!/usr/bin/env python3
"""সন্ধির ব্যাখ্যা: w2.txt (শব্দ|বিচ্ছেদ|ধরন|সূত্র|অর্থ) থেকে e2auto.txt বানায়; নিয়মের বাইরের প্রশ্ন e2man.txt-এ।"""
import json,re,os
D=os.path.dirname(os.path.abspath(__file__))
TN={'V':'স্বরসন্ধি','C':'ব্যঞ্জনসন্ধি','B':'বিসর্গসন্ধি','NC':'নিপাতনে সিদ্ধ ব্যঞ্জনসন্ধি','NV':'নিপাতনে সিদ্ধ স্বরসন্ধি'}
W={}
for l in open(D+'/w2.txt',encoding='utf-8'):
    p=l.strip().split('|')
    if len(p)==5: W[p[0]]=dict(w=p[0],s=p[1],t=p[2],r=p[3],m=p[4])
W['শিরচ্ছেদ']=W['শিরশ্ছেদ']
def fam(r):
    if r in('অ + অ = আ','অ + আ = আ','আ + অ = আ','আ + আ = আ'): return 'অ বা আ-এর পরে অ বা আ থাকলে দুইয়ে মিলে আ (া) হয়'
    if r in('ই + ই = ঈ','ই + ঈ = ঈ','ঈ + ই = ঈ','ঈ + ঈ = ঈ'): return 'ই বা ঈ-এর পরে ই বা ঈ থাকলে দুইয়ে মিলে ঈ (ী) হয়'
    if r=='উ + উ = ঊ': return 'উ বা ঊ-এর পরে উ বা ঊ থাকলে দুইয়ে মিলে ঊ (ূ) হয়'
    if r in('অ + ই = এ','অ + ঈ = এ','আ + ই = এ','আ + ঈ = এ'): return 'অ বা আ-এর পরে ই বা ঈ থাকলে দুইয়ে মিলে এ (ে) হয়'
    if r in('অ + উ = ও','আ + উ = ও','আ + ঊ = ও','অ + ঊ = ও'): return 'অ বা আ-এর পরে উ বা ঊ থাকলে দুইয়ে মিলে ও (ো) হয়'
    if r in('অ + ঋ = অর্','আ + ঋ = অর্'): return 'অ বা আ-এর পরে ঋ থাকলে দুইয়ে মিলে অর্ হয়, র্ রেফ হয়ে পরের বর্ণে বসে'
    if r=='অ + ঋত = আর্': return 'অ বা আ-এর পরে ঋত শব্দ থাকলে অর্ না হয়ে আর্ হয়'
    if r in('অ + এ = ঐ','আ + এ = ঐ'): return 'অ বা আ-এর পরে এ বা ঐ থাকলে দুইয়ে মিলে ঐ (ৈ) হয়'
    if r in('অ + ও = ঔ','আ + ঔ = ঔ'): return 'অ বা আ-এর পরে ও বা ঔ থাকলে দুইয়ে মিলে ঔ (ৌ) হয়'
    if r.startswith('ই + অন্য'): return 'ই বা ঈ-এর পরে ভিন্ন স্বর থাকলে ই/ঈ বদলে য-ফলা হয়'
    if r.startswith('উ + অন্য'): return 'উ বা ঊ-এর পরে ভিন্ন স্বর থাকলে উ/ঊ বদলে ব-ফলা হয়'
    if r.startswith('ঋ + অন্য'): return 'ঋ-এর পরে ভিন্ন স্বর থাকলে ঋ বদলে র-ফলা হয়'
    if r.startswith('এ + অন্য'): return 'এ-এর পরে স্বর থাকলে এ ভেঙে অয়্ হয়'
    if r.startswith('ঐ + অন্য'): return 'ঐ-এর পরে স্বর থাকলে ঐ ভেঙে আয়্ হয়'
    if r.startswith('ও + অন্য'): return 'ও-এর পরে স্বর থাকলে ও ভেঙে অব্ হয়'
    if r.startswith('ঔ + অন্য'): return 'ঔ-এর পরে স্বর থাকলে ঔ ভেঙে আব্ হয়'
    if r.startswith('স্বর + ছ'): return 'স্বরধ্বনির পরে ছ থাকলে ছ-এর জায়গায় চ্ছ হয়'
    if r=='ত্ + চ = চ্চ': return 'ত্ বা দ্-এর পরে চ বা ছ থাকলে ত্/দ্ বদলে চ্ হয়'
    if r=='দ্ + জ = জ্জ': return 'ত্ বা দ্-এর পরে জ বা ঝ থাকলে ত্/দ্ বদলে জ্ হয়'
    if r=='ত্ + ল = ল্ল': return 'ত্ বা দ্-এর পরে ল থাকলে ত্/দ্ বদলে ল্ হয়'
    if '+ স্বর =' in r: return 'বর্গের প্রথম ধ্বনির পরে স্বর থাকলে তা ওই বর্গের তৃতীয় ধ্বনি হয় (ক্ > গ্, ট্ > ড্, ত্ > দ্)'
    if r=='ক্ + দ = গ্দ': return 'বর্গের প্রথম ধ্বনির পরে ঘোষধ্বনি থাকলে প্রথম ধ্বনি বদলে তৃতীয় ধ্বনি হয়'
    if r=='দ্ + হ = দ্ধ': return 'ত্ বা দ্-এর পরে হ থাকলে দুইয়ে মিলে দ্ধ হয়'
    if r in('ত্ + ন = ন্ন','ত্ + ম = ন্ম'): return 'ত্ বা দ্-এর পরে নাসিক্য ধ্বনি (ন, ম) থাকলে ত্/দ্ বদলে ন্ হয়'
    if r in('ম্ + ক = ঙ্ক','ম্ + চ = ঞ্চ','ম্ + ত = ন্ত','ম্ + ন = ন্ন','ম্ + ম = ম্ম'): return 'ম্-এর পরে বর্গীয় ধ্বনি থাকলে ম্ সেই বর্গের নাসিক্য ধ্বনি হয় (ক-বর্গে ঙ্, চ-বর্গে ঞ্, ত-বর্গে ন্, প-বর্গে ম্)'
    if r=='ম্ + য = ংয': return 'ম্-এর পরে য, র, ল, ব, শ, ষ, স, হ থাকলে ম্ বদলে ং হয়'
    if r=='ষ্ + থ = ষ্ঠ': return 'ষ্-এর পরে ত বা থ থাকলে তা বদলে ট বা ঠ হয়'
    if r=="বিসর্গ 'ও' হয়": return 'অ-ধ্বনির পরের বিসর্গের পরে বর্গের তৃতীয়, চতুর্থ, পঞ্চম ধ্বনি বা য, র, ল, হ থাকলে বিসর্গ ও (ো) হয়'
    if r=="বিসর্গ 'র্' হয়": return 'অ, আ ছাড়া অন্য স্বরের পরের বিসর্গের পরে স্বর বা ঘোষধ্বনি থাকলে বিসর্গ র্ হয়; পুনঃ, অন্তঃ, অহঃ-এর বিসর্গও র্ হয়'
    if r=="বিসর্গ 'শ্' হয়": return 'বিসর্গের পরে চ বা ছ থাকলে বিসর্গ শ্ হয়'
    if r=="বিসর্গ 'ষ্' হয়": return 'বিসর্গের পরে ট বা ঠ থাকলে, অথবা ই/উ-এর পরের বিসর্গের পরে ক, খ, প, ফ থাকলে বিসর্গ ষ্ হয়'
    if r=="বিসর্গ 'স্' হয়": return 'বিসর্গের পরে ত বা থ থাকলে, অথবা অ/আ-এর পরের বিসর্গের পরে ক, প ইত্যাদি থাকলে কিছু শব্দে বিসর্গ স্ হয়'
    if r.startswith('বিসর্গ লোপ'): return 'ই বা উ-এর পরের বিসর্গের পরে র থাকলে বিসর্গ লোপ পায় এবং আগের স্বর দীর্ঘ হয় (নি > নী)'
    if r.startswith('বিসর্গ বিদ্যমান'): return 'অ-এর পরের বিসর্গের পরে ক, খ, প, ফ বা স থাকলে অনেক শব্দে বিসর্গ বদলায় না'
    if r.startswith('নিপাতনে'): return 'শব্দটি সাধারণ সূত্র মেনে গঠিত হয়নি, তাই নিপাতনে সিদ্ধ'
    raise KeyError(r)
def ex(r,skip=()):
    e=[x for x in W.values() if x['r']==r and x['w'] not in skip]
    return ', '.join(f"{x['w']} ({x['s']})" for x in list({x['w']:x for x in e}.values())[:2])
def n(s): return re.sub(r'\s*\+\s*',' + ',s.strip())
def full(x): return f"{x['s']} = {x['w']}; {fam(x['r'])}। সূত্র: {x['r']}। অর্থ: {x['m']}।"
def full2(x): return full(x).replace('সূত্র: নিপাতনে সিদ্ধ। ','')
def brief(x): return f"{x['s']}; {TN[x['t']]}"+('' if x['t'][0]=='N' else f" ({x['r']})")+'।'
SP={'বর্তন':'এভাবে মিললে শব্দ হতো প্রতিবর্তন','আর্ত':"আর্ এসেছে অ ও ঋত-এর মিলনে, মূল শব্দ 'ঋত'",
('ষষ্','ষড়ানন'):"ষষ্ থেকে হয় ষষ্ঠ; এখানে ড় এসেছে ট্ থেকে",('ষড়','ষড়ানন'):"'ষড়' মিলনের পরের রূপ, আগের রূপ নয়",('দুই','দ্যুলোক'):"'দিব্' অর্থ স্বর্গ, 'দুই' সংখ্যা",('দ্বি','দ্যুলোক'):"'দ্বি' অর্থ দুই, স্বর্গ নয়",('দুঃ','দ্যুলোক'):"'দুঃ' মন্দ অর্থের উপসর্গ, স্বর্গ অর্থ দেয় না"}
def why(x,wr):
    a,b=x['s'].split(' + ');q=n(wr).split(' + ')
    if len(q)!=2: return f"সঠিক বিচ্ছেদ {x['s']}।"
    c,d=q;h='্'
    def cmpb():
        if d+'্'==b or d==b+'্': return 'হসন্তের ভুল'
        P={'ই':'ঈ','ঈ':'ই','উ':'ঊ','ঊ':'উ'}
        if d[0] in P and P[d[0]]==b[0] and d[1:]==b[1:]: return f"'{d}' বানানে হ্রস্ব-দীর্ঘ স্বরের ভুল"
        if (c+d)==x['w']: return 'শব্দটি শুধু কেটে লেখা হয়েছে, মিলনে বদলে যাওয়া ধ্বনি দেখানো হয়নি'
        if d in SP: return SP[d]
        if len(d)>1 and d[1:]==b[1:]: return f"শুরুর ধ্বনি '{b[0]}', '{d[0]}' নয়"
        return f"মূল শব্দ '{b}', '{d}' নয়"
    def cmpa():
        if c+'্'==a: return f"হসন্ত (্) বাদ পড়েছে; ব্যঞ্জনান্ত মূল রূপ লিখতে হয়"
        if a[-1]=='ঃ':
            if c+'ঃ'==a: return 'বিসর্গ বাদ পড়েছে, অথচ বিসর্গ ছাড়া এ সন্ধি হয় না'
            if c[-1]=='ো' and x['w'].startswith(c): return f"'{c}' সন্ধির পরের রূপ, মিলনের আগে ছিল বিসর্গ"
            if c.endswith('স্'): return 'বিসর্গসন্ধির বিচ্ছেদে স্ নয়, বিসর্গ লেখা হয়'
            if c[-1]=='্': return f"'{c}' সন্ধির পরের রূপ, মিলনের আগে ছিল বিসর্গ"
            return f"মূল শব্দ '{a}', '{c}' নয়"
        V={'ি':'ী','ী':'ি','ু':'ূ','ূ':'ু'}
        if c[:-1]==a[:-1] and V.get(c[-1])==a[-1]: return f"'{c}' বানানে হ্রস্ব-দীর্ঘ স্বরের ভুল"
        if c+'া'==a: return 'আ-কার বাদ পড়েছে'
        if c==a+'া': return 'বাড়তি আ-কার যোগ হয়েছে'
        if (c,x['w']) in SP: return SP[(c,x['w'])]
        if a[-1] in '্ৎ' and c[-1]=='্':
            if x['w'].startswith(c[:-1]): return f"'{c}' মিলনের পরের রূপ, আগের রূপ নয়"
            return f"মূল রূপের শেষ ধ্বনি {a[-2:] if a[-1]=='্' else a[-1]}, {c[-2:]} নয়"
        return f"মূল শব্দ '{a}', '{c}' নয়"
    if c==a and d==b: return 'বিচ্ছেদটি সঠিক।'
    if c==a: return f"প্রথম অংশ ঠিক, কিন্তু দ্বিতীয় অংশ হবে {b}; {cmpb()}।"
    if d==b: return f"দ্বিতীয় অংশ ঠিক, কিন্তু প্রথম অংশ হবে {a}; {cmpa()}।"
    if c+d==x['w']: return 'শব্দটি শুধু কেটে লেখা হয়েছে; মিলনের আগের মূল অংশ দুটি দেখানো হয়নি।'
    return f"দুই অংশই ভুল; মূল অংশ {a} ও {b}।"
TG={'V':'স্বর','C':'ব্যঞ্জন','B':'বিসর্গ','NC':'নিপাতন','NV':'নিপাতন'}
L=json.load(open(D+'/q2.json',encoding='utf-8'));O=[];left=[]
def emit(i,t,e,w): O.append(f'@{i} {t}');O.append('='+e);O.extend(f'-{k} => {v}' for k,v in w.items())
def word(o): return W.get(o.strip())
for i,(ch,q,o,a,old) in enumerate(L):
    ok=o[a];wr=[y for j,y in enumerate(o) if j!=a];m=re.search(r"'([^']+)'",q);x=W.get(m[1]) if m else None
    try:
        if x and re.search('সন্ধি[- ]?বিচ্ছেদ',q) and n(ok)==x['s']: emit(i,TG[x['t']],full2(x),{y:why(x,y) for y in wr})
        elif x and re.search('ধরনের সন্ধি|কোন সন্ধি সাধিত',q): emit(i,TG[x['t']],full2(x),{})
        elif x and re.search('কোন সূত্রে|সন্ধির সূত্র',q): assert ok==x['r'];emit(i,TG[x['t']],full2(x),{y:fam(y)+(f"; যেমন {ex(y)}" if ex(y) else '')+'।' for y in wr})
        elif x and 'বিসর্গের কী পরিবর্তন' in q: assert ok==x['r'];emit(i,'বিসর্গ',full2(x),{y:fam(y)+f"; যেমন {ex(y)}।" for y in wr})
        elif 'সূত্রের উদাহরণ' in q: assert word(ok)['r']==m[1],ok;emit(i,TG[word(ok)['t']],full2(word(ok)),{y:brief(word(y)) for y in wr})
        elif re.search('^কোন শব্দে সন্ধির ফলে|^নিচের কোনটি|ভিন্ন ধরনের সন্ধিতে',q) and all(word(y) for y in o): emit(i,TG[word(ok)['t']],full2(word(ok)),{y:brief(word(y)) for y in wr})
        elif q.startswith('নিচের কোন সন্ধিবিচ্ছেদটি'):
            P={y:[s.strip() for s in y.split('=')] for y in o}
            def d(y): X=W[P[y][0]];return f"বিচ্ছেদটি সঠিক; {TN[X['t']]}"+('' if X['t'][0]=='N' else f", সূত্র: {X['r']}")+'।' if n(P[y][1])==X['s'] else f"সঠিক রূপ {X['s']}। {why(X,P[y][1])}"
            X=W[P[ok][0]];bad='ভুল' in q;assert (n(P[ok][1])==X['s'])!=bad
            emit(i,TG[X['t']],(d(ok)+' ' if bad else '')+full2(X),{y:d(y) for y in wr})
        elif 'একই সূত্রে গঠিত' in q:
            P={y:[W[s.strip()] for s in y.split(',')] for y in o};A,B=P[ok];assert A['r']==B['r']
            emit(i,TG[A['t']],f"{A['w']} = {A['s']}, {B['w']} = {B['s']}। দুটিতেই {fam(A['r'])}। সূত্র: {A['r']}।",{y:' '.join(f"{z['w']}: {brief(z)}" for z in P[y])+' সূত্র দুটি আলাদা।' for y in wr})
            for y in wr: assert P[y][0]['r']!=P[y][1]['r'],y
        elif q.startswith('কোন শব্দগুলো'):
            k=re.search(r'শব্দগুলো (\S+?)সন্ধির',q)[1]+'সন্ধি';I=dict(re.findall(r'(i{1,3})\. (\S+)',q));T={z for z in I if TN[W[I[z]]['t']]==k}
            def S(y): return set(re.findall('i+',y))
            assert S(ok)==T,(ok,T)
            def d(y):
                e=S(y)-T;f=T-S(y);r=[]
                if e: r.append(', '.join(f"{z} নম্বর {I[z]} {TN[W[I[z]]['t']]}" for z in sorted(e))+', তাই এখানে থাকবে না')
                if f: r.append(', '.join(f"{z} নম্বর {I[z]}" for z in sorted(f))+' বাদ পড়েছে')
                return '; '.join(r)+'।'
            emit(i,{'স্বরসন্ধি':'স্বর','ব্যঞ্জনসন্ধি':'ব্যঞ্জন','বিসর্গসন্ধি':'বিসর্গ'}[k],' '.join(f"{z}. {I[z]} = {brief(W[I[z]])}" for z in I),{y:d(y) for y in wr})
        else: left.append(i)
    except (KeyError,AssertionError,TypeError) as e: left.append(i);print('!!',i,q,o,repr(e))
open(D+'/e2auto.txt','w',encoding='utf-8').write('\n'.join(O)+'\n')
print('auto',len(L)-len(left),'left',len(left),left)
