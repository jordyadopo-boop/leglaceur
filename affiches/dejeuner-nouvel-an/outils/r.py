import json,urllib.request,sys
pts={"Yopougon":(-4.0730,5.3450),"Plateau":(-4.0190,5.3230),"Adjame":(-4.0230,5.3550),"Abobo":(-4.0200,5.4190),"Cocody":(-3.9950,5.3480),"Palmeraie":(-3.9605,5.3662)}
dst=(-3.9246,5.3554)
for k,(x,y) in pts.items():
  u=f"https://router.project-osrm.org/route/v1/driving/{x},{y};{dst[0]},{dst[1]}?steps=true&overview=false"
  r=json.load(urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'poster-map-client'})))
  rt=r['routes'][0];print("==",k,round(rt['distance']/1000,1),"km",round(rt['duration']/60),"min")
  seen=[]
  for s in rt['legs'][0]['steps']:
    n=s['name'] or s.get('ref','') ;m=s['maneuver']
    if n and (not seen or seen[-1]!=n): seen.append(n); print("  ",m['type'],m.get('modifier',''),'|',n,round(s['distance']),'m',m['location'][::-1])
