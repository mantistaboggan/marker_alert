import re,glob,os,json,collections
def clean(x):
  x=re.sub(r'<!--.*?-->','',x,flags=re.S)
  x=re.sub(r'<ref[^>]*/>|<ref[^>]*>.*?</ref>','',x,flags=re.S)
  x=re.sub(r'\[\[(?:File|Image):[^\]]*\]\]','',x,flags=re.I)
  x=re.sub(r'\[\[(?:[^|\]]*\|)?([^\]]*)\]\]',r'\1',x)
  x=re.sub(r'\{\{[^{}]*\}\}','',x)
  x=re.sub(r'<[^>]+>',' ',x)
  x=re.sub(r"'{2,}",'',x)
  return re.sub(r'\s+',' ',x).strip(' |')
out=[]
for f in sorted(glob.glob('wiki2/*.txt')):
  c=os.path.basename(f)[:-4].replace('_',' ')
  if c in('titles','New York'):continue
  t=open(f).read()
  for tab in re.findall(r'\{\|(.*?)\n\|\}',t,flags=re.S):
    rows=re.split(r'\n\|-+[^\n]*',tab)
    lines=rows[0].split('\n')
    hdr=[clean(re.sub(r'^.*\|','',h)) for l in lines if l.startswith('!') for h in re.split(r'!!',l[1:])]
    H=[h.lower() for h in hdr]
    def col(*keys):
      for i,h in enumerate(H):
        if any(k in h for k in keys): return i
    ci=dict(n=col('marker name','name'),loc=col('location'),town=col('city','town'),txt=col('marker text','text','inscription'))
    for r in rows[1:]:
      cells=[]
      for l in r.split('\n'):
        if l.startswith('!'): cells+= [x for x in re.split(r'!!',l[1:])]
        elif l.startswith('|') and not l.startswith('|}'): cells+= re.split(r'\|\|',l[1:])
        elif cells: cells[-1]+=' '+l
      cells=[clean(re.sub(r'^\s*(?:style|class|width|align|rowspan|colspan)\s*=[^|]*\|','',x)) for x in cells]
      if len(cells)<len(hdr)-1 or ci['n'] is None: continue
      g=lambda k: cells[ci[k]] if ci[k] is not None and ci[k]<len(cells) else ''
      n,txt=g('n'),g('txt')
      if n and txt and len(txt)>15: out.append(dict(c=c,n=n,loc=g('loc'),town=g('town'),txt=txt))
json.dump(out,open('wikimarkers.json','w'))
print(len(out));print(collections.Counter(o['c'] for o in out).most_common(60))
import random;random.seed(1)
for o in random.sample(out,6): print(o)
