"""Draw exact piecewise-linear clearances; use reflection to show half a period."""
from fractions import Fraction as F
from itertools import combinations
from pathlib import Path
from xml.etree import ElementTree as ET

HERE=Path(__file__).resolve().parent
CORE=(1,5,6,7,11,13)
D=F(1,8)

def vertices(s):
    # Opposing and equal-direction branches can both change the lower envelope.
    den={2*v for v in s}|{a+b for a,b in combinations(s,2)}|{abs(a-b) for a,b in combinations(s,2)}
    ts=sorted({F(i,k) for k in den for i in range(k//2+1)}|{F(1,2)})
    return [(t,min(min(v*t%1,-v*t%1) for v in s)) for t in ts]


def main():
    svg=ET.Element('svg',xmlns='http://www.w3.org/2000/svg',width='1020',height='485',viewBox='0 0 1020 485',role='img',attrib={'aria-labelledby':'title desc','font-family':'DejaVu Sans, sans-serif'})
    ET.SubElement(svg,'title',id='title').text='Same first opening, twice the best clearance'
    ET.SubElement(svg,'desc',id='desc').text='Two eight-runner races share the same six opponents. In both, the stationary observer first qualifies at an isolated 1/8. Changing speed 4 to 3 lets the observer reach 1/4 at time 1/4. Shaded bands show all opportunities for more than 1/8 left by the shared runners; the second half of the period is the reflection.'
    def node(tag,**attrs):return ET.SubElement(svg,tag,{k.replace('_','-'):str(v) for k,v in attrs.items()})
    def txt(x,y,s,size=16,color='#1e3643',weight=400,anchor='start'):
        node('text',x=x,y=y,fill=color,font_size=size,font_weight=weight,text_anchor=anchor).text=s
    def x(t):return round(106+1720*float(t),2)
    node('rect',x=0,y=0,width=1020,height=485,fill='white')
    txt(24,35,'Same first opening, twice the best clearance',26,weight=700)
    txt(25,63,'Stationary observer, eight runners. The six unchanged moving speeds are 1, 5, 6, 7, 11 and 13.',17)
    for speed,top,color in ((4,117,'#94452d'),(3,292,'#117269')):
        txt(25,top-16,f'With speed {speed}',18,weight=700,color=color)
        def y(v):return round(top+89-340*float(v),2)
        for a,b in ((F(25,104),F(23,88)),(F(49,104),F(23,48))):
            node('rect',x=x(a),y=top,width=x(b)-x(a),height=90,fill='#e4eaf2')
        for d,lbl in ((0,'0'),(D,'1/8'),(F(1,4),'1/4')):
            node('line',x1=x(0),x2=x(F(1,2)),y1=y(d),y2=y(d),stroke='#72808c' if d==D else '#d4dce0',stroke_dasharray='5 4' if d==D else 'none')
            txt(90,y(d)+5,lbl,14,anchor='end')
        xy=' '.join(f'{x(t)},{y(h)}' for t,h in vertices((*CORE,speed)))
        node('polyline',points=xy,fill='none',stroke=color,stroke_width=2.8,stroke_linejoin='round')
        for t in (D,F(1,4)):
            z=min(min(v*t%1,-v*t%1) for v in (*CORE,speed));node('circle',cx=x(t),cy=y(z),r=4.2,fill=color)
        for t in (F(0),D,F(1,4),F(3,8),F(1,2)):
            txt(x(t),top+111,str(t),14,anchor='middle')
        txt(x(D)+8,y(D)-8,'first qualifying instant',13,color)
        if speed==3:
            txt(x(F(1,4))+8,y(F(1,4))-8,'best clearance',13,color)
    txt(25,435,'Time runs horizontally from 0 to 1/2. Height gives the distance to the nearest runner.',15)
    txt(25,460,'Shading marks the only intervals where all six shared runners exceed 1/8. The other half-period mirrors this one.',15)
    ET.indent(svg);ET.ElementTree(svg).write(HERE/'same-opening.svg',encoding='utf-8',xml_declaration=True)

if __name__=='__main__':
    main()
