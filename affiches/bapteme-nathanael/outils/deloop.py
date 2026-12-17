import json,math
def dm(a,b):return math.hypot((a[0]-b[0])*111320*math.cos(math.radians(5.43)),(a[1]-b[1])*110570)
def deloop(g,near=45,minlen=250):
  out=[];i=0
  while i<len(g):
    out.append(g[i]);best=None;acc=0
    for j in range(i+1,len(g)):
      acc+=dm(g[j-1],g[j])
      if acc>minlen and dm(g[i],g[j])<near:best=j
    i=best if best else i+1
  return out
d=json.load(open('raw.json'))
for k,g in d['R'].items():
  h=deloop(g);L=sum(dm(h[i],h[i+1]) for i in range(len(h)-1));d['R'][k]=h;d['km'][k]=round(L/1000,1);print(k,len(g),'->',len(h),round(L/1000,1),'km')
json.dump(d,open('routes.json','w'))
