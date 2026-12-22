import random, datetime
# India time. Change the months below if you like.
month = (datetime.datetime.utcnow() + datetime.timedelta(hours=5, minutes=30)).month
if month in (3,4,5,6):      season = "summer"
elif month in (11,12,1,2):  season = "winter"
else:                       season = "monsoon"

random.seed(7)
W, H = 900, 300
themes = {
 # bg top, bg bottom, text, headline note
 "summer":  ("#0b1f44","#4f86c6","#ffffff","It is summer outside. In this repo, it is snowing."),
 "winter":  ("#3b0a1e","#e8590c","#fff4e0","It is winter outside. In this repo, it is 45°C."),
 "monsoon": ("#0f2a2e","#2f6f73","#e8fbf7","Monsoon season. Debugging in the rain."),
}
top, bottom, ink, note = themes[season]
parts = []
for i in range(70):
    x, d, delay = random.randint(0,W), random.uniform(4,9), -random.uniform(0,9)
    st = f'style="animation-duration:{d:.1f}s;animation-delay:{delay:.1f}s"'
    if season == "summer":
        parts.append(f'<circle class="fall" cx="{x}" cy="-10" r="{random.uniform(1.5,4):.1f}" fill="#fff" {st}/>')
    elif season == "winter":
        parts.append(f'<circle class="rise" cx="{x}" cy="{H+10}" r="{random.uniform(1.5,3.5):.1f}" fill="{random.choice(["#ffd43b","#ff922b","#ffe8a3"])}" {st}/>')
    else:
        parts.append(f'<rect class="fall fast" x="{x}" y="-20" width="1.5" height="14" fill="#bfeee8" {st}/>')
sun = '<circle class="pulse" cx="780" cy="80" r="46" fill="#ffd43b"/>' if season == "winter" else ""

svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}">
<style>
text{{font-family:Segoe UI,Helvetica,Arial,sans-serif;fill:{ink}}}
.fall{{animation:fall linear infinite;opacity:.8}} .fast{{animation-duration:1.4s!important}}
.rise{{animation:rise linear infinite}}
.pulse{{animation:pulse 3s ease-in-out infinite}}
@keyframes fall{{to{{transform:translateY({H+30}px)}}}}
@keyframes rise{{to{{transform:translateY(-{H+30}px);opacity:0}}}}
@keyframes pulse{{50%{{opacity:.6}}}}
</style>
<defs><linearGradient id="g" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{top}"/><stop offset="1" stop-color="{bottom}"/></linearGradient></defs>
<rect width="{W}" height="{H}" rx="16" fill="url(#g)"/>
{sun}{"".join(parts)}
<text x="48" y="125" font-size="58" font-weight="800">Sumit Kumar</text>
<text x="50" y="168" font-size="22">React developer, growing into full stack</text>
<text x="50" y="250" font-size="18">{note}</text>
</svg>'''
open("banner.svg","w",encoding="utf-8").write(svg)
print(season)
