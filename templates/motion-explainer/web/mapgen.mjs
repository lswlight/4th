import fs from 'fs';
import {geoNaturalEarth1, geoMercator, geoPath} from 'd3-geo';
import {feature} from 'topojson-client';
const topo = JSON.parse(fs.readFileSync('node_modules/world-atlas/countries-50m.json'));
const all = feature(topo, topo.objects.countries).features;
function view(proj, bbox, W, H, ids){
  const pts=[];for(let i=0;i<=20;i++)for(let j=0;j<=10;j++)pts.push([bbox[0]+(bbox[2]-bbox[0])*i/20,bbox[1]+(bbox[3]-bbox[1])*j/10]);const box={type:'MultiPoint',coordinates:pts};
  proj.fitExtent([[0,0],[W,H]],box); const p=geoPath(proj);
  const out={base:[],hi:{},c:{}};
  for(const f of all){ const d=p(f); if(!d) continue; const id=String(+f.id);
    if(ids.includes(id)){out.hi[id]=d; out.c[id]=proj(geoCentroidFix(f,id));} else out.base.push(d);}
  return out;
}
const CEN={'410':[127.8,36.4],'392':[138.5,36.5],'840':[-98,39],'250':[2.4,46.6],'276':[10.4,51.1],'826':[-2,53.5]};
function geoCentroidFix(f,id){return CEN[id];}
const ids=['410','392','840','250','276','826'];
const world=view(geoNaturalEarth1(),[-128,12,148,62],1800,700,ids);
const eu=view(geoMercator(),[-11,42,22,59],1100,760,ids);
fs.writeFileSync('maps.json',JSON.stringify({world,eu}));
console.log(Object.keys(world.hi),world.c,eu.c);
