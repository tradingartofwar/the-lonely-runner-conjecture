"""Draw the exact blockage intervals at the speed-111 gap."""
from fractions import Fraction as F
from math import ceil,floor
from pathlib import Path

d=F(1,8)
right=F(6,5)
x=lambda u:108+688*float(u/right)
low=F(51,111)
high=(51+right)/111
svg=['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 840 335" role="img" aria-labelledby="title desc">',
     '<title id="title">One complete safe interval of speed 111 is covered by three faster runners</title>',
     '<desc id="desc">During speed 111’s safe gap, the overlapping blockages pass from 180 to 121 to 114 and back to 180. Replacing 180 by 179 leaves the opening at the start of the gap clear.</desc>',
     '<rect width="840" height="335" rx="12" fill="#fbfaf7"/>','<g font-family="DejaVu Sans, sans-serif" fill="#233947">']


def text(xpos,y,s,size=14,anchor='start',weight=400):
    svg.append(f'<text x="{xpos:.2f}" y="{y}" font-size="{size}" text-anchor="{anchor}" font-weight="{weight}">{s}</text>')


text(24,30,'Who covers the interval while speed 111 stays clear?',20,weight=650)
xa,xb=x(d),x(1-d)
svg.append(f'<rect x="{xa:.2f}" y="68" width="{xb-xa:.2f}" height="202" fill="#eaf2eb"/>')
text((xa+xb)/2,58,'Speed 111 is clear from 409/888 through 415/888',14,'middle')
for xx in [xa,xb]:
    svg.append(f'<path d="M{xx:.2f},68 v204" stroke="#667a75" stroke-dasharray="4 4"/>')
for row,(v,color) in enumerate([(111,'#38566a'),(180,'#80538e'),(121,'#286baf'),(114,'#197960'),(179,'#ae592a')]):
    y=(88,124,160,196,250)[row]
    text(22,y+4,f'Speed {v}',14)
    for k in range(ceil(v*low-d),floor(v*high+d)+1):
        left=111*(k-d)/v-51
        end=111*(k+d)/v-51
        u,z=max(0,left),min(right,end)
        svg.append(f'<line x1="{x(u):.2f}" y1="{y}" x2="{x(z):.2f}" y2="{y}" stroke="{color}" stroke-width="8"/>')
        for t in (left,end):
            if 0<=t<=right:
                svg.append(f'<circle cx="{x(t):.2f}" cy="{y}" r="3.5" fill="#fff" stroke="{color}" stroke-width="1.5"/>')
text(22,226,'One-speed change',12,weight=650)
text(24,292,'Each bar marks a blockage. An open circle marks exact equality, which counts as clear.',14)
text(24,315,'The last row replaces speed 180. The other three rows stay the same.',14)
Path(__file__).with_name('covered-gap.svg').write_text('\n'.join([*svg,'</g></svg>','']))
