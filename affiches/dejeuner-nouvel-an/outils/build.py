import json,math,os,time,urllib.request
from PIL import Image
UA={'User-Agent':'poster-map-client/1.0'}
def get(u):return urllib.request.urlopen(urllib.request.Request(u,headers=UA),timeout=60).read()
def px(lat,lon,z):
  n=256*2**z;x=(lon+180)/360*n;s=math.sin(math.radians(lat));y=(0.5-math.log((1+s)/(1-s))/(4*math.pi))*n;return x,y
def basemap(name,c_lat,c_lon,z,W,H):
  cx,cy=px(c_lat,c_lon,z);x0,y0=cx-W/2,cy-H/2
  img=Image.new('RGB',(W,H))
  for tx in range(int(x0//256),int((x0+W)//256)+1):
    for ty in range(int(y0//256),int((y0+H)//256)+1):
      f=f"tiles/{z}_{tx}_{ty}.png"
      if not os.path.exists(f):
        open(f,'wb').write(get(f"https://tile.openstreetmap.org/{z}/{tx}/{ty}.png"));time.sleep(.15)
      img.paste(Image.open(f).convert('RGB'),(int(tx*256-x0),int(ty*256-y0)))
  # recoloration "bleu mâtiné"
  W2,H2=img.size;p=img.load()
  out=Image.new('RGB',img.size);q=out.load()
  def mix(a,b,t):return tuple(int(a[i]+(b[i]-a[i])*t) for i in range(3))
  land_dark=(14,36,86);land_light=(70,110,190);water=(36,82,176)
  for y in range(H2):
    for x in range(W2):
      r,g,b=p[x,y]
      if b>r+25 and b>=g and abs(r-170)<30 and abs(b-223)<25: q[x,y]=water;continue
      L=(0.3*r+0.59*g+0.11*b)/255
      t=max(0,min(1,(L-0.78)/0.22))**1.6
      q[x,y]=mix(land_dark,land_light,t)
  out.save(f"{name}.png")
  return lambda lat,lon:tuple(round(v,1) for v in (px(lat,lon,z)[0]-x0,px(lat,lon,z)[1]-y0))
def route(a,b):
  r=json.loads(get(f"https://router.project-osrm.org/route/v1/driving/{a[1]},{a[0]};{b[1]},{b[0]}?overview=full&geometries=geojson"))['routes'][0]
  return r['geometry']['coordinates'],r['distance'],r['duration']
P=dict(palm=(5.3662,-3.9605),faya=(5.3701,-3.9386),ng=(5.3726,-3.9291),ab=(5.3579,-3.9250),drogba=(5.3554,-3.9246),camp=(5.3575,-3.9465),y4=(5.3659,-3.9481))
COM=dict(Yopougon=(5.3450,-4.0730),Plateau=(5.3230,-4.0190),Adjamé=(5.3550,-4.0230),Abobo=(5.4190,-4.0200),Cocody=(5.3480,-3.9950))
data={'communes':{},'pts':{},'inset':{}}
# carte générale : z14, 2250x1200, affichée à 50 %
f=basemap('base_main',5.369,-4.000,14,2250,1200)
for k,v in COM.items():
  g,d,t=route(v,P['drogba']);data['communes'][k]={'p':f(*v),'km':round(d/1000,1),'min':round(t/60),'line':[f(la,lo) for lo,la in g[::3]]};time.sleep(1)
for k,v in P.items():data['pts'][k]=f(*v)
# encart arrivée : z16, 1880x1100
g=basemap('base_inset',5.3632,-3.9420,16,1880,1100)
data['inset']['pts']={k:g(*v) for k,v in P.items()}
gm,_,_=route(P['palm'],P['drogba']);data['inset']['main']=[g(la,lo) for lo,la in gm]
gc,_,_=route(P['camp'],P['drogba']);data['inset']['camp']=[g(la,lo) for lo,la in gc]
gk,_,_=route(P['palm'],P['camp']);data['inset']['campin']=[g(la,lo) for lo,la in gk]
json.dump(data,open('geo.json','w'))
print({k:(v['km'],v['min']) for k,v in data['communes'].items()})
