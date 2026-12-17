import json,math,os,time,subprocess,sys
from PIL import Image
def get(u):
  for i in range(5):
    o=subprocess.run(["curl","-s","-f","-A","poster-map-client/1.0",u],capture_output=True).stdout
    if o:return o
    time.sleep(3)
  raise SystemExit("échec "+u)
def px(lat,lon,z):
  n=256*2**z;x=(lon+180)/360*n;s=math.sin(math.radians(lat));return x,(0.5-math.log((1+s)/(1-s))/(4*math.pi))*n
def basemap(name,c_lat,c_lon,z,W,H):
  cx,cy=px(c_lat,c_lon,z);x0,y0=cx-W/2,cy-H/2
  img=Image.new('RGB',(W,H))
  for tx in range(int(x0//256),int((x0+W)//256)+1):
    for ty in range(int(y0//256),int((y0+H)//256)+1):
      f=f"tiles/{z}_{tx}_{ty}.png"
      if not os.path.exists(f):open(f,'wb').write(get(f"https://tile.openstreetmap.org/{z}/{tx}/{ty}.png"));time.sleep(.15)
      img.paste(Image.open(f).convert('RGB'),(int(tx*256-x0),int(ty*256-y0)))
  p=img.load();out=Image.new('RGB',img.size);q=out.load()
  def mix(a,b,t):return tuple(int(a[i]+(b[i]-a[i])*t) for i in range(3))
  dark=(120,150,205);light=(255,255,255);land=(234,242,252);water=(176,206,242)
  for y in range(H):
    for x in range(W):
      r,g,b=p[x,y]
      if b>r+25 and b>=g and abs(r-170)<30 and abs(b-223)<25:q[x,y]=water;continue
      L=(0.3*r+0.59*g+0.11*b)/255
      if L>0.975:q[x,y]=light;continue
      t=max(0,min(1,(L-0.55)/0.4))**1.4
      q[x,y]=mix(dark,land,t)
  out.save(f"../{name}.png")
  return lambda lat,lon:tuple(round(v,1) for v in (px(lat,lon,z)[0]-x0,px(lat,lon,z)[1]-y0))
def route(*pts):
  c=";".join(f"{b},{a}" for a,b in pts)
  r=json.loads(get(f"https://router.project-osrm.org/route/v1/driving/{c}?overview=full&geometries=geojson"))['routes'][0]
  time.sleep(1);return r['geometry']['coordinates'],r['distance'],r['duration']
P=dict(dest=(5.453826,-3.989204),hotel=(5.4535,-3.9908),jct=(5.4536,-3.9946),exit=(5.4589,-3.9935),
 gend=(5.4267,-4.0207),carake=(5.4383,-4.0147),station=(5.4445,-4.0142),agora=(5.4502,-4.0103),
 comm=(5.4205,-3.9905),belle=(5.4322,-3.9888),biabou=(5.4394,-3.9856),alepe=(5.4522,-3.9753),
 chu=(5.3999,-3.9562),clem=(5.4047,-3.9557),ramp=(5.4133,-3.9575),chateau=(5.4123,-3.9817))
R={1:['gend','carake','agora','hotel','dest'],2:['comm','belle','biabou','alepe','exit','jct','dest'],
   3:['chu','clem','ramp','alepe','exit','jct','dest'],4:['chateau','alepe','exit','jct','dest']}
geo={k:route(*[P[n] for n in v]) for k,v in R.items()}
for k,(g,d,t) in geo.items():print(k,round(d/1000,1),'km',round(t/60),'min',len(g))
json.dump({'P':P,'R':{k:v[0] for k,v in geo.items()},'km':{k:round(v[1]/1000,1) for k,v in geo.items()}},open('raw.json','w'))
