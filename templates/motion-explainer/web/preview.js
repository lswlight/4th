const {chromium}=require('playwright');const fs=require('fs');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1920,height:1080}});
const spec=JSON.parse(fs.readFileSync('spec.json'));fs.mkdirSync('pv',{recursive:true});
const only=process.argv[2]?process.argv[2].split(','):null;
for(const s of spec){ if(only&&!only.includes(s.id))continue;
 await p.goto('file://'+__dirname+'/s/'+s.id+'.html');await p.evaluate(()=>document.fonts.ready);
 const n=s.cues.length; const ks=process.env.ALL?[...Array(n).keys()]:[n-1];
 for(const k of ks){await p.evaluate(k=>setState(k,1),k);await p.screenshot({path:`pv/${s.id}_${k}.jpg`,quality:70});}}
await b.close();})();
