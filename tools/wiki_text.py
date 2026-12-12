# Attach sign text from Wikipedia's county lists of NYS historic markers to HMdb-only markers.
import json,re,collections,sys
M=json.load(open('markers.json'))
W=json.load(open('tools/wikimarkers.json'))
STOP=set('the of a an and in on at to by for this here site was is from with as near it its'.split())
def toks(s): return {w for w in re.findall(r"[a-z0-9]+",s.lower().replace("'","").replace("’","")) if w not in STOP and len(w)>1}
def town(s): return re.sub(r',.*|\(.*','',s).strip().lower()
byc=collections.defaultdict(list)
for i,w in enumerate(W):
  w['N']=toks(w['n']);w['F']=w['N']|set(list(toks(w['txt']))[:0])|toks(' '.join(w['txt'].split()[:14]));w['tw']=town(w['town']);w['i']=i
  byc[w['c']].append(w)
best={}
for m in M:
  if not m.get('x') or m.get('st'): continue
  T=toks(m['n']+' '+m.get('d',''))
  if not T: continue
  mt=town(m.get('m',''))
  for w in byc.get(m.get('c'),[]):
    inter=T&w['F']
    if not inter: continue
    score=len(inter)/len(T); namehit=len(T&w['N'])/max(1,len(w['N']))
    same=mt and (mt==w['tw'] or mt in w['tw'] or w['tw'] in mt)
    ok=(score>=0.99 and namehit>=0.99 and (same or len(T)>=2)) or (score>=0.75 and namehit>=0.6 and same)
    if not ok: continue
    s=score+namehit+(0.5 if same else 0)
    if w['i'] not in best or s>best[w['i']][0]: best[w['i']]=(s,m['id'])
# one HMdb marker per wiki row and vice versa
used={};n=0
for wi,(s,mid) in sorted(best.items(),key=lambda x:-x[1][0]):
  if mid in used: continue
  used[mid]=wi
for mid,wi in used.items():
  m=M[mid];w=W[wi]
  if len(w['txt'])>len(m.get('d','')): m['d']=w['txt'];m['wt']=1;n+=1
print('HMdb markers given Wikipedia text:',n)
if len(sys.argv)>1:
  with open('markers.json','w') as f: f.write('[\n'+',\n'.join(json.dumps(x,ensure_ascii=False,separators=(',',':')) for x in M)+'\n]\n')
  print('written')
import random;random.seed(3)
for mid in random.sample(list(used),15): m=M[mid];print(' ',m['n'][:35].ljust(35),'|',m['m'][:15].ljust(15),'|',W[used[mid]]['n'][:30],'|',m['d'][:60])
