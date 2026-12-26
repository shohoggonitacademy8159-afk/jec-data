import re
def parse(p):
    d={}
    for b in re.split(r'^#(?=\d+$)',open(p,encoding='utf8').read(),flags=re.M)[1:]:
        L=[x for x in b.strip().split('\n') if x.strip()]
        o={}
        for x in L[2:]:
            m=re.match(r'([1-5])=(.+)',x); assert m,(L[0],x); o[int(m[1])]=m[2].strip()
        d[int(L[0])]=(L[1].strip(),o)
    return d
rows=[l.rstrip('\n').split('|') for l in open('/tmp/bdleft.txt',encoding='utf8')]
R={int(r[0]):r for r in rows}
