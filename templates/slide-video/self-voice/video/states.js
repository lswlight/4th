const {chromium}=require('playwright');const fs=require('fs');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1920,height:1080}});const meta={};
fs.mkdirSync('video/st',{recursive:true});
for(let i=1;i<=22;i++){const n=String(i).padStart(2,'0');await p.setContent(fs.readFileSync(`slides/${n}.html`,'utf8'),{waitUntil:'load'});
 const N=await p.$$eval('.a',e=>e.length);
 // group: max 7 steps
 const steps=Math.min(N,7);const grp=[];for(let k=0;k<N;k++)grp.push(k<2?0:Math.min(steps-1,1+Math.floor((k-2)*(steps-1)/Math.max(1,N-2))));
 const S=Math.max(...grp)+1;meta[i]=S;
 for(let s=0;s<S;s++){await p.$$eval('.a',(es,[g,s])=>es.forEach((e,k)=>e.style.opacity=g[k]<=s?1:0),[grp,s]);await p.screenshot({path:`video/st/${n}_${s}.png`});}
}
fs.writeFileSync('video/st/meta.json',JSON.stringify(meta));await b.close();console.log(meta);})();
