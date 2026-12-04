#!/usr/bin/env python3
"""Draws the seven module header illustrations as small animated SVGs in the course colors (navy, gold, cream).
Run: python3 art/make_art.py   (writes art/<module-id>.svg)"""
from pathlib import Path
OUT = Path(__file__).resolve().parent
NAVY, GOLD, CREAM, SOFT, MIST = "#0f2245", "#b8944a", "#fbfaf7", "#f3f0ea", "#c9d1e0"

def wrap(body, css=""):
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1600 420" role="img" aria-hidden="true" preserveAspectRatio="xMidYMid slice">
<style>
.f{{animation:float 6s ease-in-out infinite}}.p{{transform-box:fill-box;transform-origin:center;animation:pulse 3s ease-in-out infinite}}
@keyframes float{{50%{{transform:translateY(-8px)}}}}@keyframes pulse{{50%{{transform:scale(1.18);opacity:.75}}}}
{css}
@media (prefers-reduced-motion:reduce){{*{{animation:none!important}}}}
</style>
<rect width="1600" height="420" fill="{SOFT}"/>
<g fill="{MIST}" opacity=".55">{''.join(f'<circle cx="{x}" cy="{y}" r="2.4"/>' for x in range(40,1600,80) for y in range(30,420,80))}</g>
{body}
</svg>'''

def window(x, y, w, h, inner, title_gold=False):
    return f'''<g><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="18" fill="{CREAM}" stroke="{NAVY}" stroke-width="3"/>
<path d="M{x} {y+44}H{x+w}" stroke="{NAVY}" stroke-width="3"/>
<circle cx="{x+26}" cy="{y+22}" r="6" fill="{GOLD}"/><circle cx="{x+48}" cy="{y+22}" r="6" fill="{MIST}"/><circle cx="{x+70}" cy="{y+22}" r="6" fill="{MIST}"/>{inner}</g>'''

art = {}
# 0: marketing app <-> sales CRM
bars = "".join(f'<rect x="{1010+i*58}" y="{300-h}" width="36" height="{h}" rx="5" fill="{GOLD if i==2 else NAVY}"/>' for i, h in enumerate([60, 100, 150, 90]))
mega = f'<path d="M370 205l90-45v110l-90-45z" fill="{NAVY}"/><rect x="340" y="190" width="40" height="30" rx="6" fill="{GOLD}"/><path d="M475 190q22 15 0 30" stroke="{GOLD}" stroke-width="5" fill="none" stroke-linecap="round"/>'
leads = "".join(f'<rect x="{360}" y="{285+i*18}" width="{[170,130,150][i]}" height="8" rx="4" fill="{MIST}"/>' for i in range(3))
art["how-b2b-works"] = wrap(
    window(300, 80, 360, 260, mega + leads) + window(940, 80, 360, 260, bars) +
    f'''<g stroke-linecap="round"><path d="M690 190H910" stroke="{GOLD}" stroke-width="5"/><path d="M890 172l24 18-24 18" fill="none" stroke="{GOLD}" stroke-width="5"/>
<path d="M910 250H690" stroke="{NAVY}" stroke-width="5"/><path d="M710 232l-24 18 24 18" fill="none" stroke="{NAVY}" stroke-width="5"/></g>
<circle class="go" cx="690" cy="190" r="9" fill="{GOLD}"/><circle class="back" cx="910" cy="250" r="9" fill="{NAVY}"/>''',
    ".go{animation:go 3s ease-in-out infinite}.back{animation:back 3s ease-in-out infinite}@keyframes go{0%{transform:translateX(0);opacity:0}15%{opacity:1}85%{opacity:1}100%{transform:translateX(220px);opacity:0}}@keyframes back{0%{transform:translateX(0);opacity:0}15%{opacity:1}85%{opacity:1}100%{transform:translateX(-220px);opacity:0}}")
# 1: team network
nodes = [(380,150),(380,290),(620,90),(620,210),(620,330),(860,150),(860,290),(1100,90),(1100,210),(1100,330),(1250,210)]
edges = [(0,2),(0,3),(1,3),(1,4),(2,5),(3,5),(3,6),(4,6),(5,7),(5,8),(6,8),(6,9),(8,10),(7,10),(9,10)]
art["teams-and-roles"] = wrap(
    "".join(f'<path d="M{nodes[a][0]} {nodes[a][1]}L{nodes[b][0]} {nodes[b][1]}" stroke="{MIST}" stroke-width="4"/>' for a,b in edges) +
    "".join(f'<circle cx="{x}" cy="{y}" r="{30 if i==5 else 24}" fill="{GOLD if i==5 else CREAM}" stroke="{NAVY}" stroke-width="3" class="{"p" if i==5 else ""}"/>' for i,(x,y) in enumerate(nodes)) +
    f'<g fill="{NAVY}">' + "".join(f'<circle cx="{x}" cy="{y}" r="7" opacity="{0 if i==5 else 1}"/>' for i,(x,y) in enumerate(nodes)) + "</g>"
    + f'<circle class="hop" r="8" fill="{GOLD}" cx="380" cy="150"/>',
    f".hop{{animation:hop 7s linear infinite}}@keyframes hop{{0%{{transform:translate(0,0)}}14%{{transform:translate(240px,60px)}}28%{{transform:translate(480px,0)}}42%{{transform:translate(720px,0)}}57%{{transform:translate(720px,-60px)}}71%{{transform:translate(870px,60px)}}85%{{transform:translate(870px,60px)}}100%{{transform:translate(0,0)}}}}")
# 2: funnel
tiers = [("540,80 1060,80 985,165 615,165", CREAM), ("625,175 975,175 915,255 685,255", MIST), ("695,265 905,265 860,340 740,340", GOLD)]
drops = "".join(f'<circle class="d" cx="{x}" cy="40" r="9" fill="{c}" style="animation-delay:{i*0.55}s"/>' for i,(x,c) in enumerate([(640,GOLD),(720,NAVY),(800,GOLD),(880,NAVY),(960,GOLD)]))
art["pick-the-channels"] = wrap(
    "".join(f'<polygon points="{p}" fill="{c}" stroke="{NAVY}" stroke-width="3" stroke-linejoin="round"/>' for p,c in tiers) + drops +
    f'<g fill="{NAVY}"><rect x="400" y="120" width="80" height="80" rx="16" fill="{CREAM}" stroke="{NAVY}" stroke-width="3"/><path d="M425 160h30M440 145v30" stroke="{NAVY}" stroke-width="5" stroke-linecap="round"/><circle cx="1180" cy="160" r="42" fill="{CREAM}" stroke="{NAVY}" stroke-width="3"/><circle cx="1172" cy="152" r="14" fill="none" stroke="{NAVY}" stroke-width="5"/><path d="M1182 162l16 16" stroke="{NAVY}" stroke-width="5" stroke-linecap="round"/></g>',
    ".d{animation:drop 3.2s ease-in infinite;opacity:0}@keyframes drop{0%{transform:translateY(0);opacity:0}15%{opacity:1}70%{opacity:1}100%{transform:translateY(300px) scale(.5);opacity:0}}")
# 3: gauge and sliders
import math
def arc(cx, cy, r, a0, a1):
    x0, y0 = cx + r*math.cos(math.radians(a0)), cy + r*math.sin(math.radians(a0)); x1, y1 = cx + r*math.cos(math.radians(a1)), cy + r*math.sin(math.radians(a1))
    return f"M{x0:.1f} {y0:.1f}A{r} {r} 0 0 1 {x1:.1f} {y1:.1f}"
sl = "".join(f'<g><rect x="{x}" y="{y}" width="300" height="10" rx="5" fill="{MIST}"/><rect x="{x}" y="{y}" width="{w}" height="10" rx="5" fill="{NAVY}"/><circle cx="{x+w}" cy="{y+5}" r="16" fill="{CREAM}" stroke="{NAVY}" stroke-width="3"/></g>' for x,y,w in [(180,120,90),(180,200,210),(180,280,150),(1120,120,200),(1120,200,110),(1120,280,250)])
art["tools-and-automation"] = wrap(
    sl + f'<path d="{arc(800,330,190,180,360)}" stroke="{MIST}" stroke-width="26" fill="none" stroke-linecap="round"/><path d="{arc(800,330,190,180,300)}" stroke="{GOLD}" stroke-width="26" fill="none" stroke-linecap="round"/>'
    f'<g class="needle"><path d="M800 330L800 170" stroke="{NAVY}" stroke-width="7" stroke-linecap="round"/></g><circle cx="800" cy="330" r="20" fill="{NAVY}"/><circle cx="800" cy="330" r="8" fill="{GOLD}"/>',
    ".needle{transform-origin:800px 330px;animation:sweep 5s ease-in-out infinite}@keyframes sweep{0%,100%{transform:rotate(-70deg)}50%{transform:rotate(40deg)}}")
# 4: chain with token
links = "".join(f'<ellipse cx="{300+i*200}" cy="210" rx="{95 if i%2==0 else 55}" ry="{50 if i%2==0 else 80}" fill="none" stroke="{NAVY if i!=3 else GOLD}" stroke-width="12"/>' for i in range(6))
art["measure-and-attribute"] = wrap(
    links + f'<circle class="coin" cx="300" cy="210" r="16" fill="{GOLD}" stroke="{NAVY}" stroke-width="3"/>' +
    "".join(f'<rect x="{1180+i*46}" y="{330-h}" width="30" height="{h}" rx="4" fill="{GOLD if i==3 else NAVY}" class="bar" style="animation-delay:{i*.25}s"/>' for i,h in enumerate([50,80,110,160])),
    ".coin{animation:coin 6s ease-in-out infinite}@keyframes coin{0%{transform:translateX(0)}100%{transform:translateX(1000px)}}.bar{transform-box:fill-box;transform-origin:bottom;animation:rise 3s ease-out infinite}@keyframes rise{0%{transform:scaleY(.2)}60%,100%{transform:scaleY(1)}}")
# 5: overlapping circles (team)
art["run-the-team"] = wrap(
    f'<g class="f"><circle cx="680" cy="210" r="115" fill="{NAVY}" opacity=".9"/><circle cx="800" cy="210" r="115" fill="{GOLD}" opacity=".85"/><circle cx="920" cy="210" r="115" fill="{MIST}" opacity=".9"/></g>'
    f'<g fill="none" stroke="{NAVY}" stroke-width="3"><circle cx="680" cy="210" r="115"/><circle cx="800" cy="210" r="115"/><circle cx="920" cy="210" r="115"/></g>'
    f'<g fill="{CREAM}"><circle cx="800" cy="210" r="14" class="p"/></g>' + "".join(f'<circle cx="{x}" cy="{y}" r="9" fill="{GOLD if i%2 else NAVY}" class="p" style="animation-delay:{i*.4}s"/>' for i,(x,y) in enumerate([(380,120),(430,300),(1180,110),(1230,290),(1010,60),(590,360)])))
# 6: 30-day grid
cells = "".join(f'<rect x="{480+c*100}" y="{50+r*62}" width="82" height="48" rx="10" fill="{GOLD if (r*7+c)%3==0 else NAVY}" class="day" style="animation-delay:{(r*7+c)*.12}s"/>' for r in range(5) for c in range(7))
art["thirty-day-plan"] = wrap(cells, ".day{opacity:.15;animation:fill 8s ease-in-out infinite}@keyframes fill{0%{opacity:.15}8%,70%{opacity:1}100%{opacity:.15}}")
# 7: content funnel (three tiers, dots falling through)
tiers = "".join(f'<rect x="{800-w//2}" y="{60+i*100}" width="{w}" height="78" rx="12" fill="{c}" opacity=".95"/>' for i,(w,c) in enumerate([(620,MIST),(440,GOLD),(260,NAVY)]))
drops = "".join(f'<circle cx="{x}" cy="40" r="9" fill="{NAVY if i%2 else GOLD}" class="drop" style="animation-delay:{i*.7}s"/>' for i,x in enumerate([700,760,800,840,900]))
art["content-strategy"] = wrap(tiers + drops, ".drop{animation:fall 4s ease-in infinite}@keyframes fall{0%{transform:translateY(0);opacity:0}15%{opacity:1}100%{transform:translateY(330px);opacity:0}}")
# 8: ABM target (concentric rings, accounts as dots, one arrow in)
rings = "".join(f'<circle cx="800" cy="210" r="{r}" fill="none" stroke="{NAVY if i==0 else MIST}" stroke-width="{6 if i==0 else 4}"/>' for i,r in enumerate([170,120,70]))
pts = "".join(f'<circle cx="{x}" cy="{y}" r="11" fill="{GOLD if i%2==0 else NAVY}" class="p" style="animation-delay:{i*.5}s"/>' for i,(x,y) in enumerate([(700,160),(880,170),(760,270),(850,260),(800,210)]))
art["account-based-marketing"] = wrap(rings + pts + f'<g class="aim"><path d="M360 60L790 205" stroke="{NAVY}" stroke-width="6" stroke-linecap="round"/><path d="M776 188l22 18-26 8z" fill="{NAVY}"/></g>', ".aim{animation:aim 5s ease-in-out infinite}@keyframes aim{0%,100%{transform:translate(-40px,-20px);opacity:.3}50%{transform:translate(0,0);opacity:1}}")
for k, v in art.items():
    (OUT / f"{k}.svg").write_text(v, encoding="utf-8")
print("wrote", len(art), "illustrations")
