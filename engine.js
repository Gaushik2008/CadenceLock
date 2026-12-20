'use strict';
const Engine=(()=>{
 const mean=a=>a.reduce((s,x)=>s+x,0)/a.length;
 const intervals=t=>t.slice(1).map((x,i)=>x-t[i]);
 const average=s=>s[0].map((_,i)=>mean(s.map(a=>a[i])));
 const norm=a=>{const m=Math.max(mean(a),.001);return a.map(x=>x/m)};
 function score(e,a,mode='strict'){if(!e.length||e.length!==a.length||[...e,...a].some(x=>!Number.isFinite(x)||x<0))return null;
 if(mode==='normalized'){e=norm(e);a=norm(a)}
 const deviation=100*mean(e.map((x,i)=>Math.abs(a[i]-x)/Math.max(x,mode==='normalized'?.001:1)));
 return {deviation,similarity:Math.max(0,100-deviation)}}
 return {intervals,average,score};
})();if(typeof module!=='undefined')module.exports=Engine;
