// Reproduce with node src/migration-pilot.js from project root.
const fs=require('node:fs');
function pilot(sep,dec,sepP,target,censor){
 const cols=sep.columns, norm=a=>{const s=a.reduce((a,b)=>a+b,0);return a.map(v=>v/s)};
 const prior=sep.rows.map(r=>norm(r[1].map(v=>v==="<1"?censor:v)));
 let weights=Array(prior.length).fill(1/prior.length);
 for(let i=0;i<2000;i++){const pred=cols.map((_,j)=>weights.reduce((s,w,k)=>s+w*prior[k][j],0));weights=norm(weights.map((w,k)=>w*prior[k].reduce((s,v,j)=>s+v*sepP[j]/Math.max(pred[j],1e-12),0)))}
 const newMass=target.reduce((s,v,j)=>s+(cols.includes(dec.columns[j])?0:v),0);
 const seed=prior.map((r,i)=>dec.columns.map((n,j)=>weights[i]*(cols.includes(n)?r[cols.indexOf(n)]*(1-newMass):target[j])));
 const fitted=seed.map(r=>r.slice());
 for(let i=0;i<1000;i++){for(let j=0;j<target.length;j++){let v=fitted.reduce((s,r)=>s+r[j],0);for(const r of fitted)r[j]*=target[j]/v}for(let k=0;k<weights.length;k++){let v=fitted[k].reduce((a,b)=>a+b,0);fitted[k]=fitted[k].map(x=>x*weights[k]/v)}}
 const predicted=fitted.map(r=>norm(r).map(v=>v*100)),baseline=prior.map(r=>dec.columns.map((n,j)=>100*(cols.includes(n)?r[cols.indexOf(n)]*(1-newMass):target[j])));
 function error(mat){let diffs=[];for(let i=0;i<prior.length;i++)for(let j=0;j<target.length;j++){const v=dec.rows[i][1][j],p=mat[i][j];diffs.push(typeof v==="number"?Math.max(0,Math.abs(p-v)-.5):Math.max(0,p-1))}return {mae:diffs.reduce((a,b)=>a+b,0)/diffs.length,rmse:Math.sqrt(diffs.reduce((a,b)=>a+b*b,0)/diffs.length),max:Math.max(...diffs)}}
 return {censor,weights,metrics:error(predicted),baseline:error(baseline),residual:Math.max(...target.map((v,j)=>Math.abs(v-fitted.reduce((s,r)=>s+r[j],0))))};
}
const sep=JSON.parse(fs.readFileSync('data/migration/enef-2026-w3-A.json')).data;
const D=JSON.parse(fs.readFileSync('data/dashboard-v03.json'));
const dec=D.trans.matrix2022;
const sepP=[0.005,0.155,0.025,0.04,0.115,0.06,0.14,0.07,0.02,0.33,0.04];
const target=dec.columns.map(n=>D.poll.candidates.find(r=>r[0]===n)[1][0]/100);
console.log(JSON.stringify([.1,.5,.9].map(v=>pilot(sep,dec,sepP,target,v)),null,2));
