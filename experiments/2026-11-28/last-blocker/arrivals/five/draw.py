"""Draw the two closed slow gaps in the same ten-runner race."""
from fractions import Fraction as F
from math import ceil,floor
from pathlib import Path
from sharp import exact_windows

speeds=(1,2,4,5,324,325,338,410,479)
d=F(1,10)
out=['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 850 384" role="img" aria-labelledby="title desc">',
     '<title id="title">Both ends are blocked on two laps, but the second interval opens inside</title>',
     '<desc id="desc">Speed 479 guards both ends of speed 324’s first safe interval. The three other fast runners fill its middle. On the next lap speed 410 guards both ends but leaves an opening inside.</desc>',
     '<rect width="850" height="384" rx="12" fill="#fbfaf7"/>','<g font-family="DejaVu Sans,sans-serif" fill="#1d3543">']
def text(x,y,label,size=14,weight=400):
    out.append(f'<text x="{x:.2f}" y="{y}" font-size="{size}" font-weight="{weight}">{label}</text>')
text(25,31,'Who is close to zero while speed 324 is clear?',22,650)
text(25,56,'The two panels use the same time scale. Colored bars mark times strictly below 1/10.',14)
for i in range(2):
    k=104+i
    A=(k+d)/324;B=(k+1-d)/324
    x0=106+i*385; width=309
    x=lambda t:x0+width*float((t-A)/(B-A))
    text(x0,94,f'Lap {k}: '+('covered throughout' if i==0 else 'opens inside'),16,650)
    for l,r in exact_windows(speeds,d,A,B):
        out.append(f'<rect x="{x(l):.2f}" y="113" width="{x(r)-x(l):.2f}" height="151" fill="#d7eada"/>')
    for t in (A,B):out.append(f'<path d="M{x(t):.2f},114 v152" stroke="#617378" stroke-dasharray="4 4"/>')
    for row,(v,color) in enumerate([(479,'#7b508c'),(410,'#147765'),(338,'#2a6ca3'),(325,'#945425')]):
        y=139+34*row
        if not i:text(25,y+4,f'Speed {v}',14)
        for lap in range(ceil(v*A-d),floor(v*B+d)+1):
            l,r=(lap-d)/v,(lap+d)/v
            ll,rr=max(l,A),min(r,B)
            out.append(f'<path d="M{x(ll):.2f},{y} H{x(rr):.2f}" stroke="{color}" stroke-width="9"/>')
            for t in (l,r):
                if A<=t<=B:out.append(f'<circle cx="{x(t):.2f}" cy="{y}" r="3.5" fill="#fbfaf7" stroke="{color}" stroke-width="1.4"/>')
    text(x0,285,f'Start {A}',12)
    text(x0+width-97,285,f'End {B}',12)
text(25,324,'The green spans are times when every opponent is clear. The first starts at 1331/4100.',15,600)
text(25,353,'Circles mark exact equality. The four slower opponents stay clear throughout both panels.',14)
Path(__file__).with_name('two-laps.svg').write_text('\n'.join([*out,'</g></svg>','']))
