// node gen/bump.js "<অ্যাডমিন বিবরণ>" : qx/manifest.json-এর v বাড়ায় ও প্রতিটি ফাইলের হ্যাশ (h) লেখে; "" দিলে বিবরণ একই থাকে
const fs=require('fs'),p='qx/manifest.json',m=JSON.parse(fs.readFileSync(p,'utf8'));
function hs(t){let h=2166136261;for(let i=0;i<t.length;i++){h^=t.charCodeAt(i);h=Math.imul(h,16777619)}return(h>>>0).toString(16)+'-'+t.length}
m.v++;m.note='';if(process.argv[2])m.anote=process.argv[2];m.h={};
for(const f of [...m.files,...(m.files5||[]),...(m.xpf||[])])m.h[f]=hs(fs.readFileSync('qx/'+f,'utf8'));
m.hv=m.v;fs.writeFileSync(p,JSON.stringify(m));console.log(m.v);
