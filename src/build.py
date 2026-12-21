# Builds index.html. With no arguments it uses data/base.json.
# To refresh from a new workbook: python3 src/build.py WORKBOOK.xlsx STATES.geojson
import collections,csv,json,math,re,sys,os
here=os.path.dirname(os.path.abspath(__file__)); root=os.path.dirname(here)
def load(XL,GEO):
  import openpyxl
  wb=openpyxl.load_workbook(XL)
  S={}
  def rows(n): return [[('' if v is None else str(v)).strip() for v in r] for r in wb[n].iter_rows(min_row=2,values_only=True)]
  C,ST=rows('Central Government'),rows('State Government')
  # practice tags, assigned by reading each scheme
  T={'awd':'S5 S8 S46 S83 S84 C15','dsr':'S30 S35 S71 S73 S83 S84 S85 S95 C19 C20 C27',
  'nat':'S2 S5 S13 S14 S23 S25 S26 S27 S29 S32 S36 S37 S47 S52 S57 S61 S67 S69 S78 S80 S81 S82 S88 S89 S93 S96 S98 S102 C1 C2 C3 C4',
  'wat':'S4 S15 S19 S28 S34 S35 S41 S51 S54 S58 S72 S75 S76 S79 S87 C9 C10 C12 C23','div':'S17 S31 S35 S68 S71 S74 C17 C14'}
  tags={}
  for k,v in T.items():
    for i in v.split(): tags.setdefault(i,[]).append(k)
  G={'Official':'o','Official, part to verify':'v','News / mixed':'n','Not confirmed':'x'}
  out=[];zero=[]
  for pre,rs in (('C',C),('S',ST)):
    for r in rs:
      if r[2]=='No scheme found': zero.append(r[1]);continue
      i=pre+r[0]
      out.append(dict(i=i,p=r[1],s=r[2],a=r[5],g=r[6],h=r[7],w=r[14],e=r[8],d=r[9],o=r[10],r=r[13],y=r[16],l=[u for u in r[15].split() if u.startswith('http')],q=G[r[17]],t=tags.get(i,['oth'])))
  assert len(out)==122,len(out)
  ids={o['i'] for o in out}; assert set(tags)<=ids,set(tags)-ids
  ss=[[('' if v is None else str(v)).strip() for v in r] for r in wb['Summary'].iter_rows(values_only=True)]
  h=next(i for i,r in enumerate(ss) if r[0]=='State / UT'); sm={}
  def st(t,awd=False):
    if t=='None found': return 0
    if awd: return 1
    return 2 if any(not re.search('verify|gazette|no fixed|not paddy',x) for x in t.split(';')) else 1
  for r in ss[h+1:h+37]:
    c=r[7:12]; sm[r[0]]=dict(u=r[1],n=sum(o['p']==r[0] and o['i'][0]=='S' for o in out),t=c,v=[st(x,k==0) for k,x in enumerate(c)],m=r[12:15])
  assert len(sm)==36 and sum(x['n'] for x in sm.values())==95
  # map
  fs=json.load(open(GEO))['features'];W=600;x0,x1,y1=68.0,97.5,37.3;k=math.cos(math.radians(23));sc=W/((x1-x0)*k)
  H=round((y1-6.5)*sc);P={}
  N={'Jammu and Kashmir':'Jammu & Kashmir','Andaman and Nicobar':'Andaman & Nicobar Islands','Dadra and Nagar Haveli and Daman and Diu':'Dadra & Nagar Haveli and Daman & Diu'}
  for f in fs:
    g=f['geometry'];ps=g['coordinates'] if g['type']=='MultiPolygon' else [g['coordinates']]
    d='';best=(0,0,0)
    for p in ps:
      for ring in p:
        q=[((x-x0)*k*sc,(y1-y)*sc) for x,y,*_ in ring]
        d+='M'+'L'.join('%.1f %.1f'%a for a in q)+'Z'
        a=abs(sum(q[j][0]*q[j-1][1]-q[j-1][0]*q[j][1] for j in range(len(q))))/2
        if a>best[0]: best=(a,sum(z[0] for z in q)/len(q),sum(z[1] for z in q)/len(q))
    n=f['properties']['NAME_1'];P[N.get(n,n)]=dict(d=d,c=[round(best[1]),round(best[2])],s=best[0]<60)
  assert set(P)==set(sm),set(P)^set(sm)
  return dict(schemes=out,states=sm,map=P,H=H)
if len(sys.argv)==3:
  data=load(*sys.argv[1:3])
  json.dump(data,open(root+'/data/base.json','w'),ensure_ascii=False,indent=0)
data=json.load(open(root+'/data/base.json'))
# later corrections to single schemes, kept apart from the workbook
for i,u in json.load(open(root+'/data/updates.json')).items():
  s=next(x for x in data['schemes'] if x['i']==i); s['l']=[x for x in s['l'] if x not in u.get('drop',[])]+u.pop('add',[]); u.pop('drop',0); s.update(u)
# state context: rice area, irrigation, groundwater
f=lambda v:float(v) if v else None
ctx={r['state']:[f(r['rice_area_mha']),f(r['rice_irrigated_pct_2023_24']),f(r['groundwater_extraction_pct_2025']),f(r['rice_yield_kg_ha']),r['rice_year']] for r in csv.DictReader(open(root+'/data/state_context.csv'))}
assert set(ctx)==set(data['states'])
data['ctx']=ctx
data['ev']=list(csv.DictReader(open(root+'/data/evidence.csv')))
# plain copy of the schemes for spreadsheets
K=dict(i='id',p='place',s='scheme',a='status',g='what_it_gives',h='how_it_helps',e='who_can_apply',d='documents',o='how_to_apply',r='results',w='watch',q='proof',y='data_as_of',t='practice_tags',l='sources')
Q=dict(o='Official',v='Official, part to verify',n='News or mixed',x='Not confirmed')
with open(root+'/data/schemes.csv','w',newline='') as h:
  w=csv.writer(h);w.writerow(K.values())
  for s in data['schemes']: w.writerow([Q[s[k]] if k=='q' else ' '.join(s[k]) if k in 'tl' else s[k] for k in K])
t=open(here+'/template.html').read().replace('/*DATA*/',json.dumps(data,ensure_ascii=False,separators=(',',':')).replace('</','<\\/'))
assert bytes([103,105,122]).decode() not in t.lower()  # partner name stays off the page
open(root+'/index.html','w').write(t)
print(len(t),'characters,',len(data['schemes']),'schemes,',dict(collections.Counter(s['q'] for s in data['schemes'])))
