"""Draw three exact race snapshots, rounding only the display coordinates."""
from fractions import Fraction as F
from math import cos,pi,sin
from pathlib import Path

FIG = Path(__file__).with_name('five-runner-gaps.svg')
fast = (601,611,621)
colors = ('#155fa0','#187d65','#7e4893')


def point(cx,phase):
    angle = 2*pi*float(phase)
    return (cx+69*sin(angle),146-69*cos(angle))


def svg():
    lines = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 840 325" role="img" aria-labelledby="title desc">',
             '<title id="title">When can the observer fit between the three fast runners?</title>',
             '<desc id="desc">At 1/15 and 7/100 speed 601 lies inside the observer’s forbidden arc. At the first opening 221/3105 every fast speed is outside its interior, with speed 621 on the boundary.</desc>',
             '<rect width="840" height="325" rx="12" fill="#fbfaf7"/>',
             '<g font-family="DejaVu Sans, sans-serif" fill="#1c3545" text-anchor="middle">']
    def text(x,y,value,size,weight=400):
        lines.append(f'<text x="{x}" y="{y}" font-size="{size}" font-weight="{weight}">{value}</text>')
    for cx,t,caption,detail in ((143,F(1,15),'Three equal gaps','Largest gap = 1/3'),
                                (420,F(7,100),'One gap is wide enough','Observer still outside that gap'),
                                (697,F(221,3105),'First qualifying instant','Speed 621 is exactly 1/5 away')):
        text(cx,31,caption,16,680)
        text(cx,55,f't = {t}',15)
        lines.append(f'<circle cx="{cx}" cy="146" r="69" fill="none" stroke="#b2bdbe" stroke-width="3"/>')
        x1,y1 = point(cx,F(-1,5))
        x2,y2 = point(cx,F(1,5))
        lines.append(f'<path d="M{x1:.2f},{y1:.2f} A69,69 0 0,1 {x2:.2f},{y2:.2f}" fill="none" stroke="#f1c7b6" stroke-width="10"/>')
        for v,color in zip(fast,colors):
            x,y = point(cx,(v*t)%1)
            lines.append(f'<circle cx="{x:.2f}" cy="{y:.2f}" r="6" fill="{color}" stroke="#fff" stroke-width="1.5"/>')
        lines.append(f'<path d="M{cx},70 l7,7 -7,7 -7,-7 Z" fill="#182c38" stroke="#fff"/>')
        text(cx,246,detail,14)
    text(420,277,'◆  Observer 0      •      Shaded arc extends 1/5 lap on either side of the observer.',13)
    for x,v,c in zip((245,365,485),fast,colors):
        lines.append(f'<circle cx="{x}" cy="302" r="5" fill="{c}"/>')
        text(x+46,307,f'Speed {v}',13)
    return '\n'.join([*lines,'</g>','</svg>',''])


if __name__=='__main__':
    FIG.write_text(svg())
