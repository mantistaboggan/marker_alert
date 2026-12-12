import csv,json,re,math,collections,sys
import glob
_seen=set();H=[]
for _f in sorted(glob.glob('hm/hm*.csv')):
  for h in csv.DictReader(open(_f,encoding='utf-8-sig')):
    if h.get('Title') and h.get('Latitude (minus=S)') and h['MarkerID'] not in _seen:
      _seen.add(h['MarkerID']);H.append(h)
for h in H:
  for k in h: h[k]=h[k] or ''
M=json.load(open('/home/user/marker-alert/markers.json'))
print('missing col',collections.Counter(h['Missing'] for h in H))
STOP=set('the of a an and in on at to by for this here site was is from with as near it its first home built'.split())
def toks(s): return [w for w in re.findall(r"[a-z0-9]+",s.lower().replace("'","")) if w not in STOP and len(w)>1]
def dist(a,b,c,d):
  p=math.radians;h=math.sin(p(c-a)/2)**2+math.cos(p(a))*math.cos(p(c))*math.sin(p(d-b)/2)**2;return 12742e3*math.asin(math.sqrt(h))
for h in H:
  h['lat']=float(h['Latitude (minus=S)'] or 0);h['lon']=float(h['Longitude (minus=W)'] or 0)
  h['T']=set(toks(h['Title']+' '+h['Subtitle']+' '+h["Add'l Subtitle"]))
  h['c']=(h['County or Parish'] or '').replace(' County','')
  h['st']=h['State or Prov.']
byc=collections.defaultdict(list)
for h in H:
  if h['st']=='New York': byc[h['c']].append(h)
res=[]
for m in M:
  if m['c'] not in byc: continue
  nt=set(toks(m['n'])); dt=toks(m['d'])[:12]; full=nt|set(dt)
  best=None
  for h in byc[m['c']]:
    if not h['T']: continue
    inter=h['T']&full
    if not inter: continue
    score=len(inter)/len(h['T'])  # how much of HMdb title is covered by our name+text start
    namehit=len(h['T']&nt)/max(1,len(nt)) if nt else 0
    d=dist(m['lat'],m['lon'],h['lat'],h['lon'])
    if d>(25000 if m['ap'] else 3000): continue
    s=score+0.5*namehit-(d/40000)
    if best is None or s>best[0]: best=(s,h,d,score,namehit)
  res.append((m,best))
ok=[r for r in res if r[1] and r[1][3]>=0.6]
print('candidates in hm counties',len(res),'matched',len(ok))
for m,b in res[:40]:
  print(f"{m['n'][:30]:30} | {(b[1]['Title'][:40] if b else '-'):40} | {b[3]:.2f} {b[4]:.2f} {b[2]/1000:.1f}km" if b else m['n'])
json.dump([(m['id'],b[1]['MarkerID'],round(b[3],2),round(b[4],2),round(b[2])) for m,b in res if b],open('matches.json','w'))
print('-----')
def state(h): return bool(re.search(r'state|education|new york',h['Erected By'],re.I)) or h['Erected By']==''
acc={}
for m,b in res:
  if not b: continue
  s,h,d,score,namehit=b
  nt=set(toks(m['n']))
  strong = namehit>=0.99 and score>=0.99            # same title words
  good = namehit>=0.6 and score>=0.6 and len(h['T'])>=1 and d<12000
  textual = score>=0.99 and len(h['T'])>=2 and d<8000 and state(h)
  if strong or good or textual: acc[m['id']]=(h,d,'strong' if strong else 'good' if good else 'textual')
print('accepted',len(acc),collections.Counter(v[2] for v in acc.values()))
for k,(h,d,t) in list(acc.items()):
  if t!='strong': print(t,'|',M[k]['n'][:30],'|',h['Title'][:40],'|',h['Erected By'][:25],f'{d/1000:.1f}')
json.dump({k:dict(lat=float(h['lat']),lon=float(h['lon']),hm=h['MarkerID'],miss=h['Missing'],loc=h['Location']) for k,(h,d,t) in acc.items()},open('acc.json','w'))
