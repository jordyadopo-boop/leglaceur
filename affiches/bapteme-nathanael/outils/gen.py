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
  return (f'<circle cx="{x}" cy="{y}" r="{r*1.9}" fill="{GOLD2}" fill-opacity=".35"/><circle cx="{x}" cy="{y}" r="{r}" fill="{NAVY}" stroke="{GOLD2}" stroke-width="{r*.2}"/>'
   f'<path d="M{x} {y-r*.55}V{y+r*.55}M{x-r*.38} {y-r*.18}H{x+r*.38}" stroke="{GOLD2}" stroke-width="{r*.17}" stroke-linecap="round"/>')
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
x,y=P['dest'];s.append(dest(x,y,26));s.append(txt(x+10,y+72,'Réception',34,'middle',700))
s.append(f'<g transform="translate(1810,95)"><circle r="44" fill="#fff" fill-opacity=".9" stroke="{GOLD}" stroke-width="3"/><path d="M0 -32L13 10L0 2L-13 10Z" fill="{NAVY}"/><text y="30" font-size="22" font-weight="700" text-anchor="middle" fill="{NAVY}">N</text></g>')
s.append('</svg>');main=''.join(s)
I=d['ins'];Q=d['insP']
s=[f'<svg viewBox="150 60 1000 1000" xmlns="http://www.w3.org/2000/svg" font-family="Montserrat,sans-serif">{DEFS}<image href="fond-arrivee.jpg" width="1400" height="1100"/>']
for k in '4321':s.append(route(I[k],20))
s.append(txt(640,190,'Voie Y4',40,'middle',700,'#6b5a2a'))
x,y=Q['exit'];s.append(dot(x,y,16));s.append(txt(x+30,y+14,'Sortir de la Y4 ici',38))
x,y=Q['jct'];s.append(dot(x,y,16));s.append(txt(x+90,y+70,'Tourner à gauche',38,'middle'))
x,y=Q['hotel'];s.append(dot(x,y,16));s.append(txt(x+25,y-40,'Hôtel le Fromager',38,'end'))
x,y=Q['dest'];s.append(dest(x,y,40));s.append(txt(x,y+105,'Réception',44,'middle',700))
s.append(txt(170,1030,'← depuis Agora d’Abobo (trajet 1)',30,'start',600))
s.append('</svg>');ins=''.join(s)
t=open('tpl.html').read().replace('%%MAIN%%',main).replace('%%INSET%%',ins)
for k,v in d['km'].items():t=t.replace(f'%%KM{k}%%',str(v).replace('.',','))
t=t.replace('fond-','fond-')
open('../index.html','w').write(t)
