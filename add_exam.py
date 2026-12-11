import json,sys,re
SJ={'I':'ইংরেজি','B':'বাংলা','M':'গণিত','BD':'বাংলাদেশ বিষয়াবলি','IN':'আন্তর্জাতিক বিষয়াবলি','S':'সাধারণ বিজ্ঞান','IT':'কম্পিউটার ও তথ্যপ্রযুক্তি','MS':'মানসিক দক্ষতা'}
def build(path,out,docid,name,date,org,post):
    pk=[]
    for ln in open(path,encoding='utf-8'):
        ln=ln.rstrip('\n')
        if not ln.strip() or ln.startswith('#'):continue
        a=[x.strip() for x in ln.split('|')]
        sj,tp,q=a[0],a[1],a[2];ans=int(a[-2])-1;ex=a[-1];opts=a[3:-2]
        assert 2<=len(opts)<=5 and 0<=ans<len(opts),ln
        pk.append([q,opts,ans,ex,"",SJ.get(sj,sj),tp])
    d={"id":docid,"s":"jsol","ch":name,"lv":3,"packer":0,"date":date,"org":org,"post":post,"pk":pk}
    try:o=json.load(open(out))
    except Exception:o={"docs":[]}
    o['docs']=[x for x in o['docs'] if x['id']!=docid]+[d]
    json.dump(o,open(out,'w'),ensure_ascii=False,separators=(',',':'))
    print(docid,len(pk))
if __name__=='__main__':
    build(*sys.argv[1:8])
