import json,glob
n=0;ex=[]
for f in glob.glob('qx/qbj-*.json')+glob.glob('qx/jsol-*.json'):
    j=json.load(open(f,encoding='utf8'));t=0
    for d in j['docs']:
        for q in d['pk']:
            if not('gkbd' in d['id'] or (len(q)>5 and q[5]=='বাংলাদেশ বিষয়াবলি')) or not isinstance(q[2],int): continue
            a=q[1][q[2]];h=f"✅ {a}: "
            for s in '; ',', ',': ':
                p=h+a+s
                if q[3].startswith(p) and len(q[3].split('\n')[0])>len(p)+6:
                    q[3]=h+q[3][len(p):];t=1;n+=1;ex.append(q[3].split('\n')[0]);break
    if t: json.dump(j,open(f,'w',encoding='utf8'),ensure_ascii=False,separators=(',',':'))
print(n);print('\n'.join(ex[::9]))
