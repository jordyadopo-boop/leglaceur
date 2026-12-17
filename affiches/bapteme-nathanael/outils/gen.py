import json
d=json.load(open('routes.json'))
NAVY='#14285e';GOLD='#c99a2e';GOLD2='#e8c766'
def pl(pts):return ' '.join(f'{x:.1f},{y:.1f}' for x,y in pts)
def route(pts,w):
  p=pl(pts);return (f'<polyline points="{p}" fill="none" stroke="{NAVY}" stroke-opacity=".22" stroke-width="{w*2.4}" stroke-linejoin="round" stroke-linecap="round"/>'
   f'<polyline points="{p}" fill="none" stroke="#fff" stroke-width="{w*1.7}" stroke-linejoin="round" stroke-linecap="round"/>'
   f'<polyline points="{p}" fill="none" stroke="url(#g)" stroke-width="{w}" stroke-linejoin="round" stroke-linecap="round"/>')
def txt(x,y,s,fs,anchor='start',w=600,col=NAVY):
  return f'<text x="{x}" y="{y}" font-size="{fs}" font-weight="{w}" text-anchor="{anchor}" fill="{col}" stroke="#fff" stroke-width="{fs*.28}" paint-order="stroke" stroke-linejoin="round">{s}</text>'
def dot(x,y,r):return f'<circle cx="{x}" cy="{y}" r="{r}" fill="#fff" stroke="{GOLD}" stroke-width="{r*.45}"/><circle cx="{x}" cy="{y}" r="{r*.4}" fill="{NAVY}"/>'
def badge(x,y,n,r):return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{NAVY}" stroke="{GOLD2}" stroke-width="{r*.22}"/><text x="{x}" y="{y+r*.36}" font-size="{r*1.05}" font-weight="700" text-anchor="middle" fill="#fff" font-family="Playfair Display,serif">{n}</text>'
def dest(x,y,r):
  h=r*1.75
  o=(f'<circle cx="{x}" cy="{y}" r="{r*1.5}" fill="{GOLD2}" fill-opacity=".45"/><circle cx="{x}" cy="{y}" r="{r*2.3}" fill="none" stroke="{GOLD}" stroke-width="{r*.1}" stroke-opacity=".8"/>'
     f'<circle cx="{x}" cy="{y}" r="{r*.32}" fill="{NAVY}" stroke="#fff" stroke-width="{r*.1}"/>'
     f'<path d="M{x} {y}C{x-r*.6} {y-h*.45} {x-r} {y-h*.7} {x-r} {y-h}A{r} {r} 0 1 1 {x+r} {y-h}C{x+r} {y-h*.7} {x+r*.6} {y-h*.45} {x} {y}Z" fill="{NAVY}" stroke="#fff" stroke-width="{r*.16}" stroke-linejoin="round"/>'
     f'<circle cx="{x}" cy="{y-h}" r="{r*.72}" fill="none" stroke="{GOLD2}" stroke-width="{r*.1}"/>'
     f'<path d="M{x} {y-h-r*.5}V{y-h+r*.5}M{x-r*.34} {y-h-r*.16}H{x+r*.34}" stroke="{GOLD2}" stroke-width="{r*.16}" stroke-linecap="round"/>')
  return o
def pill(x,y,s,fs):
  w=len(s)*fs*.66+fs*1.6;hh=fs*1.8
  return (f'<rect x="{x-w/2}" y="{y-hh/2}" width="{w}" height="{hh}" rx="{hh/2}" fill="{NAVY}" stroke="{GOLD2}" stroke-width="{fs*.12}"/>'
          f'<text x="{x}" y="{y+fs*.36}" font-size="{fs}" font-weight="800" text-anchor="middle" fill="{GOLD2}" letter-spacing="{fs*.06}">{s}</text>')
DEFS=f'<defs><linearGradient id="g" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{GOLD2}"/><stop offset=".5" stop-color="{GOLD}"/><stop offset="1" stop-color="#b3841f"/></linearGradient></defs>'
M=d['main'];P=d['mainP']
s=[f'<svg viewBox="0 0 1900 1640" xmlns="http://www.w3.org/2000/svg" font-family="Montserrat,sans-serif">{DEFS}<image href="fond-principal.jpg" width="1900" height="1640"/>']
for k in '4321':s.append(route(M[k],11))
s.append(txt(1090,150,"Bd de l'Émergence (Voie Y4)",27,'middle',700,'#6b5a2a'))
L=[('gend',"Gendarmerie d'Abobo",24,10),('carake','Carrefour Akeikoi',24,10),('station',"Station d'Akeikoi",24,10),('agora',"Agora d'Abobo",24,10),
   ('comm','Commissariat Abobo Baoulé',24,10),('belle','Belleville',24,10),('biabou','Voie de Biabou',24,10),
   ('alepe','Échangeur Y4',24,40),('clem','Carrefour Ph. Ste Clémentine',-24,10),('chu',"CHU d'Angré",-24,10),('chateau',"Château d'Angré · Grin du Z",24,10)]
for k,lab,dx,dy in L:
  x,y=P[k];s.append(dot(x,y,11));s.append(txt(x+dx,y+dy,lab,28,'start' if dx>0 else 'end'))
x,y=P['hotel'];s.append(dot(x,y,9));s.append(txt(x-18,y-24,'Hôtel le Fromager',26,'end'))
for k,dx,dy in [('1',-44,-6),('2',-46,8),('3',-4,52),('4',-8,48)]:
  x,y=M[k][0];s.append(badge(x+dx,y+dy,k,25))
x,y=P['dest'];s.append(dest(x,y,40));s.append(pill(x+10,y+108,'✝ RÉCEPTION ICI',32))
s.append(f'<g transform="translate(1810,95)"><circle r="44" fill="#fff" fill-opacity=".9" stroke="{GOLD}" stroke-width="3"/><path d="M0 -32L13 10L0 2L-13 10Z" fill="{NAVY}"/><text y="30" font-size="22" font-weight="700" text-anchor="middle" fill="{NAVY}">N</text></g>')
s.append('</svg>');main=''.join(s)
I=d['ins'];Q=d['insP']
s=[f'<svg viewBox="150 60 1000 1000" xmlns="http://www.w3.org/2000/svg" font-family="Montserrat,sans-serif">{DEFS}<image href="fond-arrivee.jpg" width="1400" height="1100"/>']
for k in '4321':s.append(route(I[k],20))
s.append(txt(640,190,'Voie Y4',40,'middle',700,'#6b5a2a'))
x,y=Q['exit'];s.append(dot(x,y,16));s.append(txt(x+30,y+14,'Sortir de la Y4 ici',38))
x,y=Q['jct'];s.append(dot(x,y,16));s.append(txt(x+90,y+70,'Tourner à gauche',38,'middle'))
x,y=Q['hotel'];s.append(dot(x,y,16));s.append(txt(x+25,y-40,'Hôtel le Fromager',38,'end'))
x,y=Q['dest'];s.append(dest(x,y,58));s.append(pill(x,y+165,'✝ RÉCEPTION ICI',44))
s.append(txt(170,1030,'← depuis Agora d’Abobo (trajet 1)',30,'start',600))
s.append('</svg>');ins=''.join(s)
t=open('tpl.html').read().replace('%%MAIN%%',main).replace('%%INSET%%',ins)
for k,v in d['km'].items():t=t.replace(f'%%KM{k}%%',str(v).replace('.',','))
t=t.replace('fond-','fond-')
open('../index.html','w').write(t)
# --- pages séparées : plan.html et trajets.html ---
full=open('../index.html').read()
head=full[:full.index('<div class="ttl">')]
tail=full[full.index('<div class="credit">'):]
items=full[full.index('<ol>')+4:full.index('<li class="foot">')]
CSS='''<style>.poster{height:auto;padding-bottom:84px}.leg{display:flex;justify-content:center;gap:14px;flex-wrap:wrap;margin:22px auto 0;width:1240px}
.leg span{display:flex;align-items:center;gap:10px;padding:8px 18px 8px 8px;border:1px solid rgba(201,154,46,.5);border-radius:30px;background:rgba(255,255,255,.85);font-weight:700;font-size:19px}
.leg .num{flex:0 0 34px;height:34px;font-size:18px}.grid{display:grid;grid-template-columns:1fr 1fr;gap:16px;width:1240px;margin:24px auto 0;text-align:left}
.grid li{height:100%}.foot{margin-top:22px}</style></head>'''
head=head.replace('</head>',CSS,1)
names=['Par Abobo',"Par Abobo Baoulé","Par le CHU d'Angré","Par le Château d'Angré"]
leg=''.join(f'<span><div class="num">{i+1}</div>{n}</span>' for i,n in enumerate(names))
plan=head+f'<div class="ttl"><i></i><h2>Plan d\'accès · 4 trajets</h2><i></i></div><div class="map">{main}</div><div class="leg">{leg}</div><div class="foot">Détail des trajets sur l\'image suivante ✦</div></div>'+tail
# encart élargi pour la page trajets
ins2=ins.replace('viewBox="150 60 1000 1000"','viewBox="120 130 1160 820"').replace('y="1030"','y="925"')
p2=I['2'];ex=[(x,y) for x,y in p2 if x<1270];xr,yr=max(ex)
p1=[(x,y) for x,y in I['1'] if x>130];xl,yl=min(p1)
b=badge(xr-30,yr-62,'2·3·4',34).replace('font-size="35.7"','font-size="20"')
b=f'<rect x="{xr-140}" y="{yr-100}" width="130" height="56" rx="28" fill="{NAVY}" stroke="{GOLD2}" stroke-width="6"/><text x="{xr-75}" y="{yr-62}" font-size="30" font-weight="700" text-anchor="middle" fill="#fff" font-family="Playfair Display,serif">2 · 3 · 4</text>'
b+=badge(xl+40,yl-62,'1',30)
ins2=ins2.replace('</svg>',b+'</svg>')
traj=head+f'<div class="ttl"><i></i><h2>Les 4 trajets · arrivée</h2><i></i></div><div class="map">{ins2}</div><ol class="grid">{items}</ol><div class="foot">Merci de confirmer votre présence ✦</div></div>'+tail
open('../plan.html','w').write(plan);open('../trajets.html','w').write(traj)
