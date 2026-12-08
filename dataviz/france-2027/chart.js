// Node.js 18+, no external dependencies.
const fs = require('node:fs');
const path = require('node:path');
function render(d){
 const out=[]; const esc=s=>String(s).replace(/&/g,"&amp;").replace(/</g,"&lt;").replace(/>/g,"&gt;");
 const n=v=>v===null?"—":String(v).replace(".",",");
 const t=(x,y,s,size=16,fill="#283747",anchor="start",weight="400")=>out.push(`<text x="${x}" y="${y}" font-size="${size}" fill="${fill}" text-anchor="${anchor}" font-weight="${weight}">${esc(s)}</text>`);
 const rect=(x,y,w,h,fill,stroke="none",rx=0)=>out.push(`<rect x="${x}" y="${y}" width="${w}" height="${h}" fill="${fill}" stroke="${stroke}" rx="${rx}"/>`);
 const line=(x,y,x2,y2,stroke="#d4dce4",width=1,dash="")=>out.push(`<line x1="${x}" y1="${y}" x2="${x2}" y2="${y2}" stroke="${stroke}" stroke-width="${width}" ${dash?`stroke-dasharray="${dash}"`:""}/>`);
 const col={ "Mélenchon":"#ad4248","Glucksmann":"#be688b","Philippe":"#a68b4f","Lisnard":"#34809e","Le Pen":"#525d94"};
 out.push('<svg xmlns="http://www.w3.org/2000/svg" width="1600" height="1010" viewBox="0 0 1600 1010" font-family="DejaVu Sans, Arial, sans-serif"><title>France 2027 — Electoral landscape</title><desc>Five polling scenarios, demographic contrasts, Lisnard score decomposition and voter stability. Not a forecast.</desc><defs><pattern id="na" width="6" height="6" patternUnits="userSpaceOnUse"><rect width="6" height="6" fill="#f3f5f7"/><path d="M0 6L6 0" stroke="#d4dce4" stroke-width="1"/></pattern></defs>');
 rect(0,0,1600,1010,"#ffffff");t(45,52,"FRANCE 2027",40,"#152b42","start","700");t(45,88,"Electoral landscape | ENEF wave 4 · 26 Nov – 3 Dec 2026",22);t(1550,52,"12,490 registered voters",20,"#152b42","end","600");t(1550,82,"Scenario A: 9,376 certain, expressing a choice",15,"#5b6774","end");
 line(45,110,1555,110);t(45,143,"01 / Candidate field and scenario sensitivity",23,"#152b42","start","700");
 t(45,170,"Vote intention (%) · five different candidate lists · not five independent polls",14,"#5b6774");
 const rows=[...d.candidates].sort((a,b)=>b[1][0]-a[1][0]||a[0].localeCompare(b[0]));
 const sx=215, cw=67, sy=210,rh=31;
 ["A","B","C","D","E","Sept.","Δ A"].forEach((v,i)=>t(i<5?sx+i*cw+cw/2:i===5?590:665,195,v,15,"#33495d","middle","700"));
 rows.forEach((r,i)=>{
  const y=sy+i*rh;t(45,y+20,r[0],15);
  r[1].forEach((v,j)=>{const a=v===null?0:Math.min(v/34,1);const fill=v===null?"url(#na)":`rgb(${Math.round(239-153*a)},${Math.round(246-118*a)},${Math.round(250-75*a)})`;rect(sx+j*cw,y,cw-3,rh-3,fill,"none",3);t(sx+j*cw+(cw-3)/2,y+20,n(v),14,a>.73?"#ffffff":"#23384a","middle","600")});
  t(590,y+20,n(r[2]),14,"#5b6774","middle");const diff=r[2]===null?null:r[1][0]-r[2];t(665,y+20,diff===null?"—":(diff>0?"+":"")+n(diff),14,"#33495d","middle");
 });
 t(45,695,"A: all four · B: Philippe/Lisnard · C: Attal/Lisnard",13,"#5b6774");t(45,717,"D: Philippe/Retailleau · E: Attal/Retailleau",13,"#5b6774");
 t(45,739,"Hatching = not tested; September lists differ; Δ in percentage points.",13,"#5b6774");
 line(735,130,735,750);t(765,143,"02 / Where support differs by group",23,"#152b42","start","700");
 t(765,170,"Scenario A · five candidates at or above 5% · bubble area = vote intention",14,"#5b6774");
 const x0=820,y0=215,w=685,h=450;const X=x=>x0+(x+20)/65*w,Y=y=>y0+(40-y)/55*h;
 for(const x of [-20,-10,0,10,20,30,40]){line(X(x),y0,X(x),y0+h,x===0?"#8593a0":"#e4e9ed",x===0?1.5:1,x===0?"5 5":"");t(X(x),y0+h+21,x,12,"#5b6774","middle")}
 for(const y of [-10,0,10,20,30,40]){line(x0,Y(y),x0+w,Y(y),y===0?"#8593a0":"#e4e9ed",y===0?1.5:1,y===0?"5 5":"");t(x0-10,Y(y)+4,y,12,"#5b6774","end")}
 const labels={"Mélenchon":[-32,-32,"end"],"Glucksmann":[-24,-36,"end"],"Philippe":[-35,-52,"end"],"Lisnard":[40,-16,"start"],"Le Pen":[35,1,"start"]};
 d.profiles.forEach(([name,young,old,workers,cadres])=>{const x=X(young-old),y=Y(workers-cadres),v=d.candidates.find(r=>r[0]===name)[1][0],r=Math.sqrt(v)*4.3;out.push(`<circle cx="${x}" cy="${y}" r="${r}" fill="${col[name]}" fill-opacity=".72" stroke="${col[name]}" stroke-width="1.5"/>`);const [dx,dy,a]=labels[name];line(x,y,x+dx*.75,y+dy*.75,col[name],1);t(x+dx,y+dy,`${name} ${n(v)}%`,15,col[name],a,"700")});
 t(1162,709,"18–24 minus 70+ vote intention (pp) →",15,"#33495d","middle");
 out.push(`<text transform="translate(775 445) rotate(-90)" text-anchor="middle" font-size="15" fill="#33495d">Manual workers minus cadres (pp) →</text>`);
 t(765,739,"Group-level contrasts, not candidate ideology or composition of supporters.",13,"#5b6774");
 line(45,765,1555,765);t(45,797,"03 / Lisnard: source of 13.5 percentage points",21,"#152b42","start","700");t(820,797,"04 / Stability between waves",21,"#152b42","start","700");
 const bx=45,by=815,bw=700;let acc=0; const c=["#6b8295","#8399a8","#9aafbc","#b1c0c9","#c2cdd5","#d0dbe2","#34809e"];
 d.lisnard.forEach(([name,v],i)=>{rect(bx+acc/13.5*bw,by,v/13.5*bw,32,c[i],"#ffffff");acc+=v});
 d.lisnard.forEach(([name,v],i)=>{let x=45+(i%4)*177,y=867+Math.floor(i/4)*24;rect(x,y-11,10,10,c[i]);t(x+16,y,`${name}: ${n(v)}`,13)});
 t(45,928,"September: not tested. Transfers 11 pp + mobilisation 2.5 pp.",13,"#5b6774");
 let a=0;const cs=["#536f87","#b5c5d0","#c39b67","#8ca49b","#a9a0ab"];
 d.stability.forEach(([name,v],i)=>{rect(820+a*7.3,815,v*7.3,32,cs[i],"#fff");if(v>=15)t(820+(a+v/2)*7.3,837,`${v}%`,15,i===0?"#fff":"#26394a","middle","700");a+=v;const x=820+(i%2)*360,y=867+Math.floor(i/2)*24;rect(x,y-11,10,10,cs[i]);t(x+16,y,`${name}: ${v}%`,13)});
 line(45,950,1555,950);t(45,974,"Source: Ipsos bva / CESI / CEVIPOF / FJJ / Le Monde / Institut Montaigne · ENEF 2026 wave 4, pp. 27–30, 50, 53.",13,"#5b6774");
 t(45,993,"Descriptive survey results · no election forecast · v0.1 · 8 Dec 2026",12,"#5b6774");out.push("</svg>");return out.join("\n");
}
const d=JSON.parse(fs.readFileSync(path.join(__dirname,'data','enef-wave4.json'),'utf8'));
for(let i=0;i<d.scenarios.length;i++){const sum=d.candidates.reduce((s,r)=>s+(r[1][i]??0),0);if(Math.abs(sum-100)>.01)throw new Error('Scenario total '+sum);}
if(d.lisnard.reduce((s,r)=>s+r[1],0)!==13.5||d.stability.reduce((s,r)=>s+r[1],0)!==100)throw new Error('Component total mismatch');
fs.mkdirSync(path.join(__dirname,'output'),{recursive:true});fs.writeFileSync(path.join(__dirname,'output','electoral-landscape.svg'),render(d));
