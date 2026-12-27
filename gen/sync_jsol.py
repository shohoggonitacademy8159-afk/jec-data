# ব্যাংকের পূর্ণ ব্যাখ্যা জব সলিউশনের একই প্রশ্নে বসানো (প্রশ্ন, সব অপশন ও উত্তর এক হলে তবেই)
import json,glob,re,collections,sys
R='/home/claude/jec-data/qx/';W='--write' in sys.argv
n=lambda t:re.sub(r'[\s\u200c\u200d]+',' ',t).strip()
k=lambda q:(n(q[0]),tuple(sorted(map(n,q[1]))),n(q[1][q[2]]))
B={};src=collections.Counter()
for f in glob.glob(R+'*.json'):
    if 'manifest' in f or '/jsol' in f:continue
    for x in json.load(open(f,encoding='utf8')).get('docs',[]):
        for q in x.get('pk',[]):
            if len(q)>3 and 0<=q[2]<len(q[1]) and '❌' in q[3]:B.setdefault(k(q),(q[3],f[len(R):]))
c=collections.Counter();s=[]
for f in glob.glob(R+'jsol*.json'):
    d=json.load(open(f,encoding='utf8'));ch=0
    for x in d['docs']:
        for q in x.get('pk',[]):
            if len(q)<6 or '❌' in q[3] or not 0<=q[2]<len(q[1]):continue
            b=B.get(k(q))
            if b:q[3]=b[0];ch=1;c[q[5]]+=1;src[b[1].split('-')[0]]+=1;s.append(q)
    if ch and W:json.dump(d,open(f,'w',encoding='utf8'),ensure_ascii=False,separators=(',',':'))
print(dict(c),dict(src))
bad=[q[0][:50] for q in s if not all(n(o) in n(q[3]) for o in q[1])];print('অপশন মেলে না',len(bad),bad[:8])
for q in s[::max(1,len(s)//3)][:3]:print('\n#',q[0],q[1],q[2],'\n',q[3][:900])
