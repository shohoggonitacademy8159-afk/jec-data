// node gen/bump.js "<অ্যাডমিন বিবরণ>" : qx/manifest.json-এর v বাড়ায় ও প্রতিটি ফাইলের হ্যাশ (h) লেখে; "" দিলে বিবরণ একই থাকে
// v49+ অ্যাপের জন্য jsol-*.json ভেঙে প্রতি পরীক্ষার আলাদা ফাইল qx/js/<আইডি>.json ও সূচি qx/js/index.json বানায় (যেটা খোলে সেটাই নামে)।
// পুরোনো অ্যাপ (v48-) আগের মতো files থেকে jsol-*.json নেয়, তাই সেগুলো files-এ থাকবে।
const fs=require('fs'),p='qx/manifest.json',m=JSON.parse(fs.readFileSync(p,'utf8'));
function hs(t){let h=2166136261;for(let i=0;i<t.length;i++){h^=t.charCodeAt(i);h=Math.imul(h,16777619)}return(h>>>0).toString(16)+'-'+t.length}
const all=[...m.files,...(m.files5||[])],seen={},ex={};
for(const f of all){if(!/^jsol/.test(f))continue;for(const d of JSON.parse(fs.readFileSync('qx/'+f,'utf8')).docs){
 if(d.s!=='jsol')throw Error('jsol ফাইলে অন্য বিষয়: '+f+' '+d.id);if(!d.id||seen[d.id]||d.hide||!d.pk||!d.ch)continue;seen[d.id]=1;
 const e=ex[d.ch]||(ex[d.ch]={n:d.ch,d:'',o:'',c:0,i:{},q:[]});if(d.date&&d.date>e.d)e.d=d.date;if(d.org&&!e.o)e.o=d.org;const Q=d.pk.filter(q=>q&&q[0]);e.q.push([d.id,Q]);e.i[d.id]=Q.length;e.c+=Q.length}}
for(const f of all)if(!/^jsol/.test(f)&&JSON.parse(fs.readFileSync('qx/'+f,'utf8')).docs.some(d=>d.s==='jsol'))throw Error('jsol ডক অন্য ফাইলে: '+f);
fs.mkdirSync('qx/js',{recursive:true});const ix=[],keep={'index.json':1};
for(const k of Object.keys(ex)){const e=ex[k],id=hs(k).split('-')[0],t=JSON.stringify({n:e.n,q:e.q});if(keep[id+'.json'])throw Error('আইডি সংঘর্ষ '+k);keep[id+'.json']=1;fs.writeFileSync('qx/js/'+id+'.json',t);ix.push({f:id,n:e.n,d:e.d,o:e.o,c:e.c,i:e.i,h:hs(t)})}
for(const f of fs.readdirSync('qx/js'))if(!keep[f])fs.unlinkSync('qx/js/'+f);
fs.writeFileSync('qx/js/index.json',JSON.stringify({js:ix}));m.js='js/index.json';
m.v++;m.note='';if(process.argv[2])m.anote=process.argv[2];m.h={};
for(const f of [...all,...(m.xpf||[]),m.js])m.h[f]=hs(fs.readFileSync('qx/'+f,'utf8'));
m.hv=m.v;fs.writeFileSync(p,JSON.stringify(m));console.log(m.v,'পরীক্ষা',ix.length,'প্রশ্ন',ix.reduce((a,x)=>a+x.c,0));
