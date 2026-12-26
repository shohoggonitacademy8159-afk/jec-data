 
import re
def parse(p):
    d={}
    for b in re.split(r'^#(?=\d+$)',open(p,encoding='utf8').read(),flags=re.M)[1:]:
        L=[x for x in b.strip().split('\n') if x.strip()];o={};t=[]
        for x in L[1:]:
            m=re.match(r'([1-5])=(.+)',x)
            if m:o[int(m[1])]=m[2].strip()
            else:
                assert not o,(L[0],x);t.append(x.strip())
        for i,x in enumerate(t[1:]): assert x[:2]=='• ' or (x[-1]==':' and len(x)<70),(L[0],x)
        # শিরোনামের আগে ফাঁকা লাইন
        d[int(L[0])]=('\n'.join(('\n' if i and x[-1]==':' and x[:2]!='• ' else '')+x for i,x in enumerate(t)),o)
    return d
rows=[l.rstrip('\n').split('|') for l in open('/home/claude/jec-data/gen/bd9/bdleft.txt',encoding='utf8')]
R={int(r[0]):r for r in rows}
