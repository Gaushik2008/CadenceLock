'use strict';
const Engine=(()=>{
 const mean=a=>a.reduce((s,x)=>s+x/a.length,0);
 const usable=a=>Array.isArray(a)&&a.length>0&&a.length<=63&&a.every(x=>Number.isFinite(x)&&x>=0&&x<=3600000);
 const intervals=t=>t.slice(1).map((x,i)=>x-t[i]);
 const average=s=>s[0].map((_,i)=>mean(s.map(a=>a[i])));
 const norm=a=>{const m=Math.max(mean(a),.001);return a.map(x=>x/m)};
 function validProfile(p){return !!p&&typeof p.salt==='string'&&/^[a-f0-9]{32}$/.test(p.salt)&&typeof p.hash==='string'&&/^[a-f0-9]{64}$/.test(p.hash)&&Array.isArray(p.gaps)&&p.gaps.length>=3&&p.gaps.length<=63&&usable(p.gaps)}
 function score(e,a,mode='strict'){if(!usable(e)||!usable(a)||e.length!==a.length||!["strict","normalized"].includes(mode))return null;
 if(mode==='normalized'){e=norm(e);a=norm(a)}
 const deviation=100*mean(e.map((x,i)=>Math.abs(a[i]-x)/Math.max(x,mode==='normalized'?.001:1)));
 return {deviation,similarity:Math.max(0,100-deviation)}}
 return {intervals,average,score,validProfile,usable};
})();if(typeof module!=='undefined')module.exports=Engine;
