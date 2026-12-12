exec(open('match.py').read().split("print('-----')")[0])
def state(h): return bool(re.search(r'state|education|new york',h['Erected By'],re.I)) or h['Erected By']==''
acc={}
for m,b in res:
  if not b or m['n'].lower().startswith('arrow'): continue
  s,h,d,score,namehit=b
  strong = namehit>=0.99 and score>=0.99
  good = namehit>=0.6 and score>=0.6 and d<12000 and state(h)
  if strong or good: acc[m['id']]=(h,d)
# one-to-one: an HMdb entry claimed by markers with different names -> keep the closest-named only
claims=collections.defaultdict(list)
for k,(h,d) in acc.items(): claims[h['MarkerID']].append(k)
for hid,ks in claims.items():
  names={M[k]['n'].lower().replace(',','') for k in ks}
  if len(names)>1:
    keep=min(ks,key=lambda k:acc[k][1])
    for k in ks:
      if k!=keep: del acc[k]
print('matched',len(acc))
used={h['MarkerID'] for h,d in acc.values()}
out=[]
for m in M:
  m=dict(m)
  if m['id'] in acc:
    h,d=acc[m['id']]
    m['lat'],m['lon'],m['ap']=round(h['lat'],6),round(h['lon'],6),False
    m['hm']=h['MarkerID']
    if h['Missing']: m['miss']=h['Missing']
    if m['a']=='' and h['Location']: m['a']=h['Location'].strip()
  out.append(m)
extra=0
for h in H:
  if h['MarkerID'] in used or h['Missing']=='Confirmed Missing': continue
  t=h['Title'].strip().strip('"')
  sub=' '.join(x for x in [h['Subtitle'],h["Add'l Subtitle"]] if x)
  ST={'Massachusetts':'MA','Connecticut':'CT','Maine':'ME','Vermont':'VT','Rhode Island':'RI','New Hampshire':'NH'}
  o=dict(id=len(out),n=t,a=(h['Location'] or h['Street Address']).strip(),m=h['City or Town'],d=sub,c=h['c'],lat=round(h['lat'],6),lon=round(h['lon'],6),hm=h['MarkerID'],x=1,by=h['Erected By'],yr=h['Year Erected'],miss=h['Missing'],st=ST.get(h['st'],''))
  out.append({k:v for k,v in o.items() if v not in ('',None)})
  extra+=1
print('extra hmdb',extra,'total',len(out),'exact now',sum(1 for o in out if not o.get('ap') and not o.get('x')),'approx left',sum(bool(o.get('ap')) for o in out))
print(collections.Counter(o['c'] for o in out if o.get('ap')))
with open('/home/user/marker_alert/markers.json','w') as f:
  f.write('[\n'+',\n'.join(json.dumps(x,ensure_ascii=False,separators=(',',':')) for x in out)+'\n]\n')
