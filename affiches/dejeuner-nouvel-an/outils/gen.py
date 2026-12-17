import json,math
d=json.load(open('geo.json'))
def pl(pts,s=.5):return " ".join(f"{x*s:.1f},{y*s:.1f}" for x,y in pts)
# ---- carte générale
C=d['communes'];P={k:(v[0]/2,v[1]/2) for k,v in d['pts'].items()}
lines="".join(f'<polyline points="{pl(v["line"])}"/>' for v in C.values())
gold=[p for p in C['Yopougon']['line'] if p[0]>=d['pts']['palm'][0]-4]+[d['pts']['drogba']]
lab={'Yopougon':(0,-22,'middle'),'Adjamé':(0,-22,'middle'),'Abobo':(16,24,'start'),'Plateau':(18,6,'start'),'Cocody':(0,30,'middle')}
coms=""
for k,v in C.items():
  x,y=v['p'][0]/2,v['p'][1]/2;dx,dy,a=lab[k]
  coms+=f'<circle cx="{x}" cy="{y}" r="9" fill="#a9c8ff" stroke="#071533" stroke-width="3"/><text x="{x+dx}" y="{y+dy}" text-anchor="{a}" class="com">{k.upper()}<tspan class="km" dx="8">{str(v["km"]).replace(".",",")} km</tspan></text>'
# cadre de l'encart (z16 2250x1120 centré 5.3632,-3.9418 → z14 /4)
def px(lat,lon,z):
  n=256*2**z;x=(lon+180)/360*n;s=math.sin(math.radians(lat));return x,(0.5-math.log((1+s)/(1-s))/(4*math.pi))*n
cx,cy=px(5.371,-4.002,14);ix,iy=px(5.3632,-3.9418,14)
bx,by=(ix-cx+1125)/2,(iy-cy+500)/2;bw,bh=2250/8,1120/8
main=f'''<svg viewBox="0 0 1125 500" width="1125" height="500">
<image href="base_main.jpg" width="1125" height="500"/>
<rect width="1125" height="500" fill="#0b1f4a" opacity=".18"/>
<g fill="none" stroke="#a9c8ff" stroke-width="4" stroke-dasharray="1 9" stroke-linecap="round">{lines}</g>
<polyline points="{pl(gold)}" fill="none" stroke="#071533" stroke-width="13" stroke-linecap="round" opacity=".6"/>
<polyline points="{pl(gold)}" fill="none" stroke="#e6bf5c" stroke-width="7" stroke-linecap="round"/>
<rect x="{bx-bw/2:.1f}" y="{by-bh/2:.1f}" width="{bw:.1f}" height="{bh:.1f}" rx="10" fill="none" stroke="#f3d98c" stroke-width="2" stroke-dasharray="6 5"/>
<text x="{bx:.1f}" y="{by-bh/2-10:.1f}" text-anchor="middle" class="zoom">zoom ci-dessous ↓</text>
{coms}
<circle cx="{P['drogba'][0]}" cy="{P['drogba'][1]}" r="15" fill="#fff" stroke="#e6bf5c" stroke-width="4"/><text x="{P['drogba'][0]}" y="{P['drogba'][1]+6}" text-anchor="middle" font-size="16" fill="#173a86">♥</text>
<text x="{P['drogba'][0]+2}" y="{P['drogba'][1]+42}" text-anchor="middle" class="dest">Carrefour Drogba</text>
<text x="770" y="486" class="water">Lagune Ébrié</text>
<g transform="translate(18,18)"><rect width="300" height="70" rx="12" fill="#071533" opacity=".88"/>
<line x1="18" y1="24" x2="62" y2="24" stroke="#a9c8ff" stroke-width="4" stroke-dasharray="1 9" stroke-linecap="round"/><text x="76" y="30" class="lg">Depuis votre commune</text>
<line x1="18" y1="50" x2="62" y2="50" stroke="#e6bf5c" stroke-width="7" stroke-linecap="round"/><text x="76" y="56" class="lg">Bd Mitterrand → Abatta</text></g>
</svg>'''
# ---- encart arrivée
I={k:(v[0]/2,v[1]/2) for k,v in d['inset']['pts'].items()}
def node(k,n,cls=""):
  x,y=I[k];return f'<circle cx="{x}" cy="{y}" r="21" fill="#e6bf5c" stroke="#071533" stroke-width="4"/><text x="{x}" y="{y+7}" text-anchor="middle" class="n">{n}</text>'
m=pl(d['inset']['main']);c=pl(d['inset']['camp'])
inset=f'''<svg viewBox="0 0 1125 560" width="1125" height="560">
<image href="base_inset.jpg" width="1125" height="560"/>
<rect width="1125" height="560" fill="#0b1f4a" opacity=".22"/>
<polyline points="{c}" fill="none" stroke="#071533" stroke-width="14" stroke-linecap="round" stroke-linejoin="round" opacity=".55"/>
<polyline points="{c}" fill="none" stroke="#a9c8ff" stroke-width="7" stroke-dasharray="12 9" stroke-linecap="round" stroke-linejoin="round"/>
<polyline points="{m}" fill="none" stroke="#071533" stroke-width="20" stroke-linecap="round" stroke-linejoin="round" opacity=".6"/>
<polyline points="{m}" fill="none" stroke="#e6bf5c" stroke-width="12" stroke-linecap="round" stroke-linejoin="round"/>
<polyline points="{m}" fill="none" stroke="#fff6d6" stroke-width="2.5" stroke-dasharray="3 12" stroke-linecap="round"/>
<text x="20" y="468" class="arr">← Yopougon, Plateau,</text><text x="20" y="494" class="arr">Adjamé, Cocody</text>
<text x="{I['rpcamp'][0]-8}" y="40" class="arr" text-anchor="end">Abobo (par la Y4) ↓</text>
<line x1="{I['rpcamp'][0]}" y1="50" x2="{I['rpcamp'][0]}" y2="{I['rpcamp'][1]-14}" stroke="#a9c8ff" stroke-width="5" stroke-dasharray="1 9" stroke-linecap="round"/>
<circle cx="{I['rpcamp'][0]}" cy="{I['rpcamp'][1]}" r="8" fill="#a9c8ff" stroke="#071533" stroke-width="3"/><circle cx="{I['bdcamp'][0]}" cy="{I['bdcamp'][1]}" r="14" fill="#a9c8ff" stroke="#071533" stroke-width="3"/><text x="{I['bdcamp'][0]}" y="{I['bdcamp'][1]+6}" text-anchor="middle" class="na">A</text>
<text x="{I['rpcamp'][0]-6}" y="{I['rpcamp'][1]+44}" text-anchor="middle" class="sm">Rond-point de</text><text x="{I['rpcamp'][0]-6}" y="{I['rpcamp'][1]+66}" text-anchor="middle" class="sm">l'ancien camp d'Akouédo</text>
<text x="{I['camp'][0]-30}" y="{I['camp'][1]+44}" text-anchor="middle" class="var">Voie de l'ancien camp militaire d'Akouédo</text>
<text x="{I['camp'][0]-30}" y="{I['camp'][1]+68}" text-anchor="middle" class="vars">puis ancienne route de Bingerville jusqu'à AB Center</text>
{node('palm',1)}<text x="{I['palm'][0]+4}" y="{I['palm'][1]-60}" text-anchor="middle" class="lb">Rond-point</text><text x="{I['palm'][0]+4}" y="{I['palm'][1]-34}" text-anchor="middle" class="lb">de la Palmeraie</text>
{node('faya',2)}<text x="{I['faya'][0]}" y="{I['faya'][1]-34}" text-anchor="middle" class="lb">Carrefour Faya</text>
{node('ng',3)}<text x="{I['ng'][0]+32}" y="{I['ng'][1]-4}" class="lb">Carrefour</text><text x="{I['ng'][0]+32}" y="{I['ng'][1]+22}" class="lb">Nouveau Goudron</text>
<text x="{I['ng'][0]+40}" y="{I['ng'][1]+66}" class="turn">à droite → route d'Abatta</text>
{node('ab',4)}<text x="{I['ab'][0]-32}" y="{I['ab'][1]+4}" text-anchor="end" class="lb">Carrefour AB Center</text>
<circle cx="{I['drogba'][0]}" cy="{I['drogba'][1]}" r="48" fill="url(#glow)"/>
<circle cx="{I['drogba'][0]}" cy="{I['drogba'][1]}" r="24" fill="#fff" stroke="#e6bf5c" stroke-width="5"/><text x="{I['drogba'][0]}" y="{I['drogba'][1]+9}" text-anchor="middle" font-size="24" fill="#173a86">♥</text>
<text x="{I['drogba'][0]+36}" y="{I['drogba'][1]-4}" class="dest2">Carrefour</text><text x="{I['drogba'][0]+36}" y="{I['drogba'][1]+24}" class="dest2">Drogba</text>
<text x="{I['drogba'][0]-36}" y="{I['drogba'][1]+50}" text-anchor="end" class="addr">Rue 3939, 197 · rue Youa Hélène</text>
<g transform="translate(1078,46)"><circle r="26" fill="#071533" stroke="#e6bf5c" stroke-width="2" opacity=".9"/><path d="M0 -16 L7 9 L0 4 L-7 9Z" fill="#e6bf5c"/></g>
<defs><radialGradient id="glow"><stop offset="0" stop-color="#fff" stop-opacity=".6"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></radialGradient></defs>
</svg>'''
open('maps.json','w').write(json.dumps({'main':main,'inset':inset}))
