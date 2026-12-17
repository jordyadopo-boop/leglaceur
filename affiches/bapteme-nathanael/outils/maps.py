import json
exec(''.join(open('build.py').readlines()[:35]))
d=json.load(open('routes.json'))
_fm=basemap('fond-principal',5.4305,-3.9915,16,3800,3280);fm=lambda a,b:tuple(round(v/2,1) for v in _fm(a,b))
_fi=basemap('fond-arrivee',5.4560,-3.9910,18,2800,2200);fi=lambda a,b:tuple(round(v/2,1) for v in _fi(a,b))
d['main']={k:[fm(la,lo) for lo,la in g] for k,g in d['R'].items()}
d['mainP']={k:fm(*v) for k,v in d['P'].items()}
d['ins']={k:[fi(la,lo) for lo,la in g] for k,g in d['R'].items()}
d['insP']={k:fi(*v) for k,v in d['P'].items()}
json.dump(d,open('routes.json','w'))
from PIL import Image
import os
for n in ['fond-principal','fond-arrivee']:Image.open(f'../{n}.png').convert('RGB').save(f'../{n}.jpg',quality=90);os.remove(f'../{n}.png')
print(d['mainP']['dest'])
