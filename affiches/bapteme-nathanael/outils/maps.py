import json
exec(''.join(open('build.py').readlines()[:35]))
d=json.load(open('routes.json'))
fm=basemap('fond-principal',5.4305,-3.9915,15,1900,1640)
fi=basemap('fond-arrivee',5.4560,-3.9910,17,1400,1100)
d['main']={k:[fm(la,lo) for lo,la in g] for k,g in d['R'].items()}
d['mainP']={k:fm(*v) for k,v in d['P'].items()}
d['ins']={k:[fi(la,lo) for lo,la in g] for k,g in d['R'].items()}
d['insP']={k:fi(*v) for k,v in d['P'].items()}
json.dump(d,open('routes.json','w'))
print(d['mainP'])
