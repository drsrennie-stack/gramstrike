import re,sys
src=open(sys.argv[1],encoding="utf-8").read()
out=sys.argv[2]
lines=src.split("\n")
# drop the neuro starter BANK (lines 654-1638, 1-based) and the expert set line
def idx(pred,start=0):
    for i in range(start,len(lines)):
        if pred(lines[i]): return i
    raise SystemExit("not found")
b0=idx(lambda l:l.startswith("/* ====================================================================="))
b1=idx(lambda l:l.startswith("]}};"),b0)
lines[b0:b1+1]=["/* Questions come from gram-strike-card-bank.js, which sits next to this page. */"]
s="\n".join(lines)
s=re.sub(r'\nconst EXPERT_SETS=\[\n.*?\n\];',"\nconst EXPERT_SETS=[];",s,flags=re.S)
n_ok=0
def R(old,new,count=1):
    global s,n_ok
    c=s.count(old)
    if c!=count: raise SystemExit("count %d != %d for: %s"%(c,count,old[:90]))
    s=s.replace(old,new); n_ok+=1
# ---- head ----
R('<title>Vital Strike</title>','<title>Gram Strike</title>')
R('content="Answer anatomy and physiology questions to sink the enemy fleet."','content="Answer microbiology questions to sink the enemy fleet."',2)
R('<meta property="og:title" content="Vital Strike">','<meta property="og:title" content="Gram Strike">')
R('https://drsrennie-stack.github.io/battleship-neuro/anatomy-armada.html','https://drsrennie-stack.github.io/gram-strike/')
R('https://drsrennie-stack.github.io/battleship-neuro/anatomy-armada-share.jpg','https://drsrennie-stack.github.io/gram-strike/gram-strike-share.jpg')
# ---- palette: PRIMARY teaching palette on a navy sea ----
R('--ink:#141416; --deep:#1C1C1F; --sea:#0B1118; --sea2:#16212C;','--ink:#142a36; --deep:#1E3D4C; --sea:#0F2430; --sea2:#1E3D4C;')
R('--gold:#E0B861; --red:#EE7A8B; --hit:#D8374F; --maroon:#8A3324;','--gold:#B8924A; --red:#EE7A8B; --hit:#D8374F; --maroon:#A0522D; --terra:#C2734D; --terra-dark:#A0522D;')
s=s.replace("#141416","#142a36").replace("rgba(20,20,22,","rgba(20,42,54,").replace("rgba(18,18,20,","rgba(20,42,54,").replace("rgba(8,8,9,","rgba(12,28,37,")
s=s.replace("#0B1118","#0F2430")
s=s.replace("#E0B861","#B8924A").replace("rgba(224,184,97,","rgba(184,146,74,")
s=s.replace("h1 span{color:#8A3324}","h1 span{color:#C2734D}")
s=s.replace("color:#8A3324","color:#C2734D")      # big numerals and red words: terra on navy (large text)
s=s.replace("#D2604E","#C2734D")
s=s.replace("#A94A37","#A85A34").replace("#742819","#8A4526").replace("#4E1A10","#5E2F18").replace("#8A3324","#A0522D")
s=s.replace("#C8321F","#C2734D").replace("rgba(200,50,31,","rgba(194,115,77,")
s=s.replace("0x8a3324","0xa0522d").replace("new THREE.Color(0x0a1118)","new THREE.Color(0x0f2430)")
# ---- hero / titles ----
R('<p class="eyebrow">Anatomy and Physiology Review</p>\n      <h1>Vital <span>Strike</span></h1>','<p class="eyebrow">Principles of Microbiology Review</p>\n      <h1>Gram <span>Strike</span></h1>')
R('<p class="poptitle" id="popT">Vital <span>Strike</span></p>','<p class="poptitle" id="popT">Gram <span>Strike</span></p>')
R('aria-label="Vital Strike intro"','aria-label="Gram Strike intro"')
R('el("p",{class:"eyebrow",text:"Anatomy and Physiology Review"}),el("b",null,["Vital ",el("span",{text:"Strike"})])','el("p",{class:"eyebrow",text:"Principles of Microbiology Review"}),el("b",null,["Gram ",el("span",{text:"Strike"})])')
# ---- setup form: one subject (kept checked, row hidden), module/competency topics, three levels ----
R('''<div class="subjrow" role="group" aria-label="Subject">
          <span class="flabel" aria-hidden="true"><b>01</b> Subject</span>
          <label class="chip"><input type="checkbox" id="sb_anatomy" value="anatomy"><span>Anatomy</span></label>
          <label class="chip"><input type="checkbox" id="sb_physiology" value="physiology"><span>Physiology</span></label>
        </div>''','''<div class="subjrow" role="group" aria-label="Subject" hidden>
          <label class="chip"><input type="checkbox" id="sb_micro" value="micro" checked><span>Microbiology</span></label>
        </div>''')
R('<span class="flabel" aria-hidden="true"><b>02</b> Topic</span>','<span class="flabel" aria-hidden="true"><b>01</b> Modules</span>')
R('aria-controls="topicMenu">Topic</button>','aria-controls="topicMenu">Choose modules</button>')
R('<div class="ddmenu" id="topicMenu" role="group" aria-label="Topics"','<div class="ddmenu" id="topicMenu" role="group" aria-label="Modules and competencies"')
R('<label class="flabel" for="levelSel"><b>03</b> Level</label>','<label class="flabel" for="levelSel"><b>02</b> Level</label>')
R('''<option value="advanced">Advanced: college level</option>''','''<option value="advanced">Advanced: apply and analyze</option>
              <option value="all">Mixed: every question</option>''')
R('<label class="flabel" for="modeSel"><b>04</b> How to play</label>','<label class="flabel" for="modeSel"><b>03</b> How to play</label>')
R('<li><strong>Choose</strong> <span>your topic and level.</span></li>','<li><strong>Choose</strong> <span>your modules and level.</span></li>')
# ---- subjects, groups, topics ----
s=re.sub(r'const SUBJECTS=\{.*?\n\};\nconst GROUPS=\[.*?\n\];',
'''const SUBJECTS={
  micro:{name:"Microbiology",global:"MICRO_CARD_BANK",state:"new",
    urls:["gram-strike-card-bank.js"]}
};
/* One group per module, filled in from the card bank (module title), so the Modules menu always matches the bank. */
const GROUPS=[];''',s,count=1,flags=re.S)
R('''const TOPICS=[
  {key:"anatomy",name:"Neuroanatomy starter set",group:"Starter sets",subject:"anatomy",sets:BANK.anatomy},
  {key:"physiology",name:"Neurophysiology starter set",group:"Starter sets",subject:"physiology",sets:BANK.physiology}
];''','const TOPICS=[];')
R('''let g=GROUPS.find(x=>x.ids.indexOf(tp.id)>-1); if(!g){ g=GROUPS.find(x=>x.name==="More topics"); g.ids.push(tp.id); }''',
'''const gname=m.title?"Module "+m.n+". "+m.title:"More topics"; let g=GROUPS.find(x=>x.name===gname); if(!g){ g={name:gname,ids:[]}; GROUPS.push(g); } g.ids.push(tp.id);''')
R('''const cards=(tp.cards||[]).concat(((window.VS_ADDED_CARDS||{})[subject]||{})[tp.id]||[]);''','''const cards=tp.cards||[];''')
R('''TOPICS.push({key:tp.id,name:tp.title,group:g.name,subject,sets:{easy:cards.filter(c=>c.dok===1).map(convCard).filter(Boolean),advanced:cards.filter(c=>c.dok!==1).map(convCard).filter(Boolean),expert:[]}}); }));''',
'''TOPICS.push({key:tp.id,name:tp.title,tag:tp.tag||"",group:g.name,subject,sets:{easy:cards.filter(c=>c.dok===1).map(convCard).filter(Boolean),advanced:cards.filter(c=>c.dok!==1).map(convCard).filter(Boolean),all:cards.map(convCard).filter(Boolean),expert:[]}}); }));''')
R('<script src="vital-strike-added-cards.js"></script>\n','')
# topic list rows: show the campus tag only when a competency is on one outline
R('''list.appendChild(el("label",{for:"tp_"+x.key},[b,el("span",{text:x.name}),el("span",{class:"tag",text:SUBJECTS[x.subject].name})]));''',
'''list.appendChild(el("label",{for:"tp_"+x.key},[b,el("span",{text:x.name})].concat(x.tag?[el("span",{class:"tag",text:x.tag})]:[])));''')
R('''"aria-label":"Show the topics in "+g.name''','''"aria-label":"Show the competencies in "+g.name''')
R('''menu.appendChild(el("p",{class:"ddempty",text:"Check Anatomy or Physiology first."}))''','''menu.appendChild(el("p",{class:"ddempty",text:"The question cards are not loaded yet."}))''')
R('''menu.appendChild(el("p",{class:"ddempty",text:"Loading the topics."}))''','''menu.appendChild(el("p",{class:"ddempty",text:"Loading the modules."}))''')
R('''b.textContent=!tp.length?"Topic":tp.length===1?TOPICS.find(x=>x.key===tp[0]).name:(!partial&&whole.length===1)?whole[0].name:(!partial&&whole.length>1)?whole.length+" body systems":tp.length+" topics";
  b.setAttribute("aria-label",tp.length?"Topic: "+b.textContent:"Topic, none chosen");''',
'''b.textContent=!tp.length?"Choose modules":tp.length===1?TOPICS.find(x=>x.key===tp[0]).name:(!partial&&whole.length===1)?whole[0].name:(!partial&&whole.length>1)?whole.length+" modules":tp.length+" competencies";
  b.setAttribute("aria-label",tp.length?"Modules: "+b.textContent:"Modules, none chosen");''')
R('''(tp.length&&lv&&!n)?"The topics you checked have no questions at this level yet. Course topics have Easy and Advanced questions. Expert is ready for Cardiovascular (check Physiology) and the starter sets.":
    ask===true&&!(sb.length&&tp.length&&lv)?(!sb.length?"Check Anatomy or Physiology to start.":!tp.length?"Choose a topic to start.":"Choose a level to start."):
    missing.length?"The "+missing.join(" and ")+" course cards could not be loaded here, so only the starter set is listed.":
    (tp.length&&lv&&n)?n.toLocaleString()+" questions in this set.":"";''',
'''(tp.length&&lv&&!n)?"The competencies you checked have no questions at this level. Try Mixed, or add more competencies.":
    ask===true&&!(sb.length&&tp.length&&lv)?(!sb.length?"The question cards are not loaded yet.":!tp.length?"Choose at least one module to start.":"Choose a level to start."):
    missing.length?"The question cards could not be loaded. Keep gram-strike-card-bank.js in the same folder as this page.":
    (tp.length&&lv&&n)?n.toLocaleString()+(n===1?" question":" questions")+" in this set."+(n<15?" A small set repeats questions. Add modules or choose Mixed for more variety.":""):"";''')
R('''if(!sb.length){ $("sb_anatomy").focus(); return; }''','''if(!sb.length){ $("topicBtn").focus(); return; }''')
R('''const subjBoxes=[$("sb_anatomy"),$("sb_physiology")];''','''const subjBoxes=[$("sb_micro")];''')
R('''$("sb_anatomy").focus({preventScroll:true});''','''$("topicBtn").focus({preventScroll:true});''')
R('''buildMenu();
$("topicBtn").addEventListener''','''buildMenu();
/* The one subject is always on, so its cards load as soon as the page opens. */
loadBank("micro").then(()=>{ buildMenu(); refreshPick(); });
$("topicBtn").addEventListener''')
R('mpMsg("First close this box and choose a subject, topic and level. The other player gets the same questions.")','mpMsg("First close this box and choose your modules and level. The other player gets the same questions.")')
# ---- story ----
R('''    ["Somewhere in the body, an ","enemy fleet"," has slipped into the water."],
    ["You are ","in command"," of the fleet that defends it."],
    ["Your knowledge of anatomy and physiology is your ","ammunition","."],''','''    ["A fleet of ","pathogens"," has slipped past the body's first line of defense."],
    ["You are ","in command"," of the response."],
    ["Your knowledge of microbiology is your ","ammunition","."],''')
R('["Choose your topic and level, then ","sink"," all four enemy ships to win."]','["Choose your modules and level, then ","sink"," all four enemy ships to win."]')
# ---- names, storage keys, channels, leaderboard, iframe ----
R('const text="Play me in Vital Strike.','const text="Play me in Gram Strike.')
R('navigator.share({title:"Vital Strike",text,url})','navigator.share({title:"Gram Strike",text,url})')
R('new BroadcastChannel("vs-"+code)','new BroadcastChannel("gs-"+code)')
R('client.channel("vs-"+code,','client.channel("gs-"+code,')
R('game:"vital-strike"};','game:"gram-strike"};')
R('id:"vital-strike",top:','id:"gram-strike",top:')
R('var ID="vital-strike", last=0;','var ID="gram-strike", last=0;')
for k in ["vsBest","vsCine","vsCorrect","vsTag","vsClass"]:
    s=s.replace('"%s"'%k,'"gs%s"'%k[2:])
R('const THEME_FILE="vital-strike-theme.mp3"','const THEME_FILE="gram-strike-theme.mp3"')
R('Build 1206-14','Build 1207-01')
# footer: byline per student-facing rule already "Created by Dr. Sharilyn Rennie"
assert "—" not in s.replace(src[0:0],""), "em dash found"
open(out,"w",encoding="utf-8").write(s)
print("replacements",n_ok,"bytes",len(s))
