// node make_bank.js <microDir> <out>
const path=require("path");const [dir,out]=process.argv.slice(2).map(p=>path.resolve(p));
global.window={};require(dir+"/micro-question-bank.js");require(dir+"/micro-competencies.js");
/* backfill cards (written for the game, reviewed) live in ../source/backfill/backfill-XX.json */
const fs=require("fs");const bfDir=dir+"/source/backfill";const BF={};
if(fs.existsSync(bfDir)) fs.readdirSync(bfDir).filter(f=>/^backfill2?-\d\d\.json$/.test(f)).forEach(f=>JSON.parse(fs.readFileSync(bfDir+"/"+f,"utf8")).competencies.forEach(c=>{BF[c.competencyId]=(BF[c.competencyId]||[]).concat(c.cards);}));
const comps={};window.MICRO_COMPETENCIES.forEach(c=>comps[c.id]=c);
const mods={};window.MICRO_MODULES.forEach(m=>mods[m.n]=m.title);
const TAG={scc:"Solano only",arc:"ARC only",both:""};
let n=0;
const bank={modules:window.BANK.map(m=>({n:m.module,title:mods[m.module],topics:m.competencies.map(c=>{const k=comps[c.competencyId];if(!k)throw "no comp "+c.competencyId;
  return {id:c.competencyId,title:k.name,tag:TAG[k.src]||"",cards:c.cards.concat(BF[c.competencyId]||[]).map(x=>{n++;if(x.options.length!==4||x.notes.length!==4)throw x.id;return {id:x.id,dok:x.dok,q:x.q,options:x.options,correctIndex:x.correctIndex,why:x.why,notes:x.notes};})};})}))};
const head="/* Gram Strike card bank. Built from the Principles of Microbiology competency practice bank\n   (Solano BIOL 014 + ARC BIOL 440 combined). One topic per competency, grouped by module.\n   DOK 1 cards are the Easy level, DOK 2 and 3 are Advanced. Mixed uses every card.\n   Format matches the Vital Strike card banks (see REUSE-GUIDE.md). */\n";
require("fs").writeFileSync(out,head+"window.MICRO_CARD_BANK = "+JSON.stringify(bank)+";\n");
console.log("cards",n,"modules",bank.modules.length,"topics",bank.modules.reduce((a,m)=>a+m.topics.length,0));
