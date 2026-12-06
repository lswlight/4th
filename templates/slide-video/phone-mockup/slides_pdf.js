const {chromium}=require('playwright');const fs=require('fs');
const pages=[...Array(13).keys()].map(i=>`<div class="p"><img src="data:image/png;base64,${fs.readFileSync('slides/'+String(i+1).padStart(2,'0')+'.png').toString('base64')}"></div>`).join('');
const html=`<html><head><style>@page{size:1920px 1080px;margin:0}body{margin:0}.p{width:1920px;height:1080px;page-break-after:always}.p:last-child{page-break-after:auto}img{width:1920px;height:1080px;display:block}</style></head><body>${pages}</body></html>`;
(async()=>{const b=await chromium.launch();const p=await b.newPage();await p.setContent(html,{waitUntil:'load'});
await p.pdf({path:'gateway_slides.pdf',width:'1920px',height:'1080px',printBackground:true,margin:{top:0,bottom:0,left:0,right:0}});await b.close()})();
