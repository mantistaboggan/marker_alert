import json,re,collections,sys
P='markers.json'
M=json.load(open(P))
def rx(*w): return re.compile(r'\b(?:'+'|'.join(w)+r')',re.I)
FI=rx(r'french (?:and|&) indian',r'seven years.? war','montcalm','dieskau','abercromb','lord howe','bloody morning scout',r'rogers.? rangers',r'robert rogers','fort carillon','fort william henry','fort george','fort edward','fort ann',r'baron dieskau','king george.?s war','queen anne.?s war','king william.?s war','braddock','amherst',r'battle of lake george')
REV=rx('revolution','british (?:retreat|camp|redoubt|entrench|battery|line|position)','redoubt','breymann','general stark','morgan','learned','glover','nixon','jane mccrea','furnival','breastwork','died that the united states','washington (?:stayed|slept|visited|headquarter)','fort neilson','bemis','freeman.?s farm','american period','continental','burgoyne','hessian','tory','tories','loyalist','patriot','minute ?m[ae]n','st\\.? leger','oriskany','gen(?:eral|\\.)? gates','benedict arnold','lafayette','sullivan.clinton','sullivan expedition','knox','brant','butler.?s rangers','tryon','bennington battle','battle of bennington','saratoga battle','battles of saratoga','british (?:army|troops|forces|soldiers|raid)','redcoat','american army','militia','declaration of independence','valley forge','green mountain boys','ethan allen','paul revere','lexington','bunker hill','concord fight','dorchester heights','mutiny','whig','committee of safety','sons of liberty','stamp act','tea party','yorktown','cornwallis','schuyler','herkimer','gansevoort','morgan.?s riflemen','kosciuszko','von steuben','steuben','mohawk valley raid','cherry valley massacre','wyoming massacre','johnstown battle')
CW=rx('civil war','confedera','union army','union soldier','union navy','grand army','g\\.a\\.r','gettysburg','antietam','fort sumter','appomattox','abraham lincoln','president lincoln','lincoln funeral','lincoln.?s funeral','rebellion','soldiers.? (?:and|&) sailors','regiment.{0,40}186[1-5]','186[1-5].{0,40}regiment','zouave','draft riot','emancipation','u\\.?s\\.? colored troops','ulysses (?:s\\. )?grant','sherman','monitor','ironclad')
WW1=rx('world war (?:i|1|one)\\b(?!i)','world war i(?!i)','great war','doughboy','armistice','(?:war|served|soldiers?|honor roll|enlist|service|overseas|veterans?).{0,40}191[4-9]','191[4-9].{0,40}(?:war|served|soldiers?|honor roll|enlist|service|overseas|veterans?)','wwi\\b','first world war','argonne','marne','lusitania')
WW2=rx('world war (?:ii|2|two)','wwii','ww ?2','second world war','pearl harbor','d-day','normandy','iwo jima','okinawa','(?:war|served|soldiers?|honor roll|enlist|service|overseas|veterans?).{0,40}194[1-5]','194[1-5].{0,40}(?:war|served|soldiers?|honor roll|enlist|service|overseas|veterans?)','holocaust','u-boat','prisoner of war camp','pow camp','liberty ship','manhattan project','battle of the bulge','guadalcanal','midway')
CH=rx('church','chapel','meeting ?house','parish','congregation','synagogue','cathedral','methodist','baptist','lutheran','presbyterian','episcopal','quaker','friends meeting','catholic','reformed (?:dutch|protestant)','dutch reformed','shaker','parsonage','manse','rectory','minister','pastor','reverend','rev\\. ','bishop','priest','shrine','abbey','convent','monastery','camp meeting','universalist','unitarian','mormon','latter.day','mennonite','moravian','huguenot','seminary')
INT=rx('disaster','flood','great fire','destroyed by fire','burned','explosion','explod','tornado','hurricane','blizzard','earthquake','meteor','wreck','shipwreck','crash','accident','murder','killed','duel','hanged','hanging','execut','kidnap','robbery','robbed','spy','treason','legend','ghost','haunt','sea serpent','hermit','witch','invent','patent','discover','world.?s first','first in (?:the|america|the world|the nation|the united states)','first (?:successful|public|practical|free|woman|women|female|black|african)','birthplace','born here','record','balloon','aviat','airplane','first flight','riot','strike','underground railroad','fugitive slave','abolition','suffrag','women.?s rights','famous','visited here','slept here','circus','epidemic','smallpox','cholera','eclipse','ice storm','avalanche','landslide','dam (?:broke|burst|failure)','last ','oldest','largest','only ')
NAT=rx('indian','native people','native american','mohawk river carry','sir william johnson','indian trail','indian castle','algonk','iroquois','mohican','mahican','native american','wigwam','archaic','prehistoric','patroon','dutch (?:settle|trad|colon|explor|famil)','new netherland','colonial','manor of','fort orange','fort nassau','palatine','first settle','settled (?:in )?1[67]','early settler')
LOC=rx('home of','homestead','family','families','settler','settled','founder','farm','cemetery','burying ground','burial','grave','buried','physician','doctor','lived','resided','residence','born','birthplace','native of','son of','daughter of','wife of','widow','descendant','ancestral','estate','genealog','pioneer','supervisor','justice of (?:the )?peace','postmaster','merchant','lawyer','judge','sheriff','teacher')
TOWN=rx(r'(?<!block )(?<!court )(?<!meeting )(?<!light)(?<!custom )(?<!state )(?<!guard)(?<!powder )house\b','town of','city of','village of','hamlet','incorporated','chartered','named (?:for|after|in honor|from)','name (?:means|derived|comes)','formerly (?:called|known)','downtown','main street','historic district','business district','commercial','building','block\b','hall\b','court ?house','opera house','theat(?:er|re)','bank\b','hotel','post office','fire (?:company|house|station|department)','firehouse','library','armory','depot','station\b','mansion','store\b','tavern','inn\b','mill\b','mills\b','school','academy','college','tollgate','toll gate','blacksmith','tannery','factory','foundry','forge\b','bridge','ferry','neighborhood','streetscape','square\b','common\b','green\b','industry','industrial','manufactur','railroad','trolley','turnpike','first settle','founded','founder','settled','early settle','boundary','county seat','town line','county line','incorporat')
ERIE=rx('erie canal','erie barge','enlarged erie','clinton.?s ditch','barge canal','towpath','tow path','canal (?:lock|boat|basin|aqueduct|era|days|town|port)','lock\\s?(?:no\\.?\\s?)?\\d+','aqueduct','packet boat','canawler','canaller','canal')
OTHERCANAL=rx('delaware aqueduct','roebling','lakes to locks','champlain canal','delaware (?:&|and) hudson','d (?:&|and) h canal','chenango canal','black river canal','oswego canal','cayuga.seneca','genesee valley canal','crooked lake canal','chemung canal','morris canal','farmington canal','blackstone canal','middlesex canal','cumberland and oxford','hampshire (?:&|and) hampden','windsor locks','connecticut river','south hadley','enfield','glens falls feeder','feeder canal','junction canal','delaware (?:&|and) raritan','union canal')
MEM=rx('memorial','monument','honor roll','roll of honor','veterans?','statue','in memory','in memoriam','dedicated to (?:the )?(?:memory|men|those)','cenotaph','obelisk','bust of','commemorat','tablet','plaque','who (?:served|died|gave|fell)','gold star','fallen')
NATR=rx(r'lakes?\b',r'river\b',r'creek\b',r'brook\b',r'falls\b','waterfall','cascade',r'mountains?\b',r'mount\b',r'mt\.',r'peak\b','summit','gorge','ravine','chasm','canyon',r'caves?\b','cavern','mineral spring','sulphur spring','geyser',r'forests?\b',r'woods\b','woodland',r'trees?\b',r'elms?\b',r'oaks?\b',r'pines?\b',r'maples?\b','hemlock','chestnut','geolog','glaci','ice age',r'boulder','fossil','rock formation',r'ledges?\b',r'cliffs?\b','wildlife',r'birds?\b','eagle','beaver','moose',r'bears?\b',r'deer\b','fish hatchery',r'nature\b','natural','preserve','sanctuary',r'swamp\b',r'marsh\b','wetland','bog\b',r'islands?\b',r'notch\b',r'ponds?\b','hiking','conservation','botan','naturalist','wildflower','arboretum',r'garden\b','scenic','vista','overlook','landscape','watershed','aquifer','reservoir',r'beach\b','dune','tidal','earthquake','meteor','adirondack','catskill','state forest','forest preserve','environment','ecolog')
TRANS=rx('king.?s (?:highway|road)','post road','military road','old road','plank road','stage ?road','wagon road','toll road','turnpike','toll ?gate','highway','route \\d','stage ?coach','stage (?:line|route|stop)','railroad','railway','rail\b','rails\b','railyard','depot','train','locomotive','station\b','trolley','streetcar','street railway','interurban','subway','ferry','ferries','bridge','covered bridge','causeway','tunnel','canal','towpath','aqueduct','lock\b','packet boat','steamboat','steamship','steamer','sloop','schooner','wharf','wharves','dock\b','landing\b','harbor','harbour','port of','lighthouse','shipyard','boat ?building','carriage','wagon','automobile','motor','bus\b','airport','airfield','air field','aviation','airplane','aircraft','flight','blimp','dirigible','balloon','trail\b','portage','carry\b','ford\b','crossroads','tavern stand')
YEAR=re.compile(r'\b(1[5-9]\d\d|20[0-2]\d)\b')
def classify(m):
  text=' '.join(str(m.get(k,'')) for k in ('n','d'))
  full=text+' '+str(m.get('a',''))
  k=set()
  if FI.search(text): k.add('F')
  if REV.search(text) or m.get('r'): k.add('R')
  if CW.search(text): k.add('C')
  if WW1.search(text): k.add('1')
  if WW2.search(text): k.add('2')
  # war memorials without a named war: use the year the memorial went up
  if re.search(r'world war memorial|war memorial|veterans? memorial|soldiers.? monument|honor roll',text,re.I) and not k&set('C12'):
    yr=int(m['yr']) if str(m.get('yr','')).isdigit() else 0
    if re.search(r'world war',text,re.I) and 1919<=yr<=1938: k.add('1')
    elif re.search(r'soldiers',text,re.I) and 1865<=yr<=1915: k.add('C')
  if CH.search(text): k.add('H')
  if NAT.search(text) and not k&set('FRC12'): k.add('P')
  if not k and re.search(r'turnpike|toll ?gate|stage ?coach|immigrant|plank road',text,re.I): k.add('O')
  if re.search(r'saratoga national historical park',str(m.get('by','')),re.I): k.add('R')
  years=[int(y) for y in YEAR.findall(text) if 1500<=int(y)<=2026]
  if not k&set('FRC12') and years:
    y=min(years)
    if 1775<=y<=1783: k.add('R')
    elif 1754<=y<=1763 and re.search(r'fort|battle|war|soldier|troops|army|camp|block ?house|massacre|raid|scout|attack',text,re.I): k.add('F')
    elif y<1775: k.add('P')
    elif 1861<=y<=1865 and re.search(r'war|soldier|regiment|army|battle|camp',text,re.I): k.add('C')
    else: k.add('O')
  if INT.search(text): k.add('I')
  if LOC.search(text): k.add('L')
  if TOWN.search(text): k.add('T')
  if ERIE.search(text) and m.get('st','NY')=='NY' and not OTHERCANAL.search(text): k.add('E')
  if MEM.search(text): k.add('M')
  if TRANS.search(re.sub(r'underground rail\w*','',text,flags=re.I)): k.add('V')
  if re.search(r'(?:war|veterans?|soldiers?|sailors|honor roll|roll of honor|in memory|memorial bench)',text,re.I) and re.search(r'memorial|monument|honor roll|roll of honor|in memory',text,re.I):
    k.discard('T');k.discard('N');k.discard('L');k.discard('V')
    if not k: k.add('M')
  if NATR.search(text) and not k&set('C12H') and not re.search(r'memorial|monument|honor roll|veteran|u\.?s\.?s\.? |church|regiment|soldier',text,re.I): k.add('N')
  # Underground Railroad: always Interesting events + Civil War
  if re.search(r'underground rail',text,re.I): k|={'I','C'};k.discard('U')
  if not k: k.add('U')
  return ''.join(sorted(k))
import os
OV=json.load(open('tools/overrides.json')) if os.path.exists('tools/overrides.json') else {}
for m in M:
  m['k']=classify(m)
  o=OV.get('hm'+str(m.get('hm',''))) or OV.get('id'+str(m['id']))
  if o: m['k']=o['k']
names={'P':'Pre-Revolution','F':'French & Indian War','R':'Revolution','O':'Post-Revolution','C':'Civil War','1':'WWI','2':'WWII','I':'Interesting','H':'Churches','L':'Local & family history','N':'Nature','T':'Town & city history','E':'Erie Canal','M':'Memorials & monuments','V':'Transportation','U':'Uncategorized'}
for grp,sel in (('yours',[m for m in M if not m.get('x')]),('hmdb',[m for m in M if m.get('x')])):
  c=collections.Counter(ch for m in sel for ch in m['k'])
  print(grp,len(sel),{names[k]:v for k,v in sorted(c.items(),key=lambda x:-x[1])})
if len(sys.argv)>1:
  with open(P,'w') as f: f.write('[\n'+',\n'.join(json.dumps(x,ensure_ascii=False,separators=(',',':')) for x in M)+'\n]\n')
  print('written')
import random;random.seed(5)
for m in random.sample([m for m in M if not m.get('x')],25): print(m['k'].ljust(4),m['n'][:28].ljust(28),'|',m['d'][:90])
