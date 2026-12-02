const fs=require('fs');
const {Document,Packer,Paragraph,TextRun,TabStopType,LevelFormat,BorderStyle}=require('docx');
const D=JSON.parse(fs.readFileSync('cv.json','utf8'));
const ACC='C05621',INK='222222',MUT='555555',F='Calibri';
const RIGHT=12240-900*2;
const r=(t,o={})=>new TextRun({text:t,font:F,size:21,color:INK,...o});
const H=t=>new Paragraph({children:[r(t.toUpperCase(),{bold:true,size:25,color:ACC})],spacing:{before:220,after:80},keepNext:true,
  border:{bottom:{style:BorderStyle.SINGLE,size:8,color:ACC,space:2}}});
const row=(left,right)=>new Paragraph({tabStops:[{type:TabStopType.RIGHT,position:RIGHT}],spacing:{before:60,after:20},keepNext:true,
  children:[...left,r('\t'),r(right,{color:MUT})]});
const bullet=t=>new Paragraph({numbering:{reference:'b',level:0},spacing:{after:20},children:[r(t)]});
const P=t=>new Paragraph({spacing:{after:80},children:[r(t)]});
const kids=[
 new Paragraph({children:[r(D.name.toUpperCase(),{bold:true,size:44,color:'1A1A1A'})]}),
 new Paragraph({spacing:{after:40},children:[r(D.title,{bold:true,size:26,color:ACC})]}),
 new Paragraph({children:[r(`${D.location} · ${D.phone} · ${D.email}`,{size:19,color:MUT})]}),
 new Paragraph({children:[r(D.links.join(' · '),{size:19,color:MUT})]}),
 H('Profile'), ...D.profile.map(P),
 H('Experience')];
for(const j of D.experience){
 kids.push(row([r(`${j.role} — ${j.org}`,{bold:true}),...(j.where?[r(` · ${j.where}`,{color:MUT})]:[])],j.dates));
 j.bullets.forEach(b=>kids.push(bullet(b)));
}
kids.push(H('Selected Projects'));
for(const p of D.projects){
 kids.push(row([r(p.name,{bold:true}),r(` · ${p.link}`,{color:MUT})],p.stack));
 kids.push(new Paragraph({spacing:{after:60},children:[r(p.text)]}));
}
kids.push(H('Technical Skills'));
D.skills.forEach(([k,v])=>kids.push(new Paragraph({spacing:{after:30},children:[r(k+': ',{bold:true}),r(v)]})));
kids.push(H('Education'));
D.education.forEach(([a,b,c])=>kids.push(row([r(a,{bold:true}),r(' — '+b,{color:MUT})],c)));
kids.push(H('Certifications'));
D.certifications.forEach(([a,b,c])=>kids.push(row([r(a,{bold:true}),r(' — '+b,{color:MUT})],c)));
kids.push(H('Languages'));
kids.push(P(D.languages.map(([a,b])=>`${a} (${b})`).join(' · ')));
const doc=new Document({creator:D.name,title:`${D.name} CV`,
 styles:{default:{document:{run:{font:F,size:21}}}},
 numbering:{config:[{reference:'b',levels:[{level:0,format:LevelFormat.BULLET,text:'•',alignment:'left',style:{paragraph:{indent:{left:300,hanging:220}}}}]}]},
 sections:[{properties:{page:{size:{width:12240,height:15840},margin:{top:720,bottom:720,left:900,right:900}}},children:kids}]});
Packer.toBuffer(doc).then(b=>{fs.writeFileSync('cv.docx',b);console.log('docx ok')});
