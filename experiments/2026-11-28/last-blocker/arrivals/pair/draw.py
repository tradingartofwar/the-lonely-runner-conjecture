"""Draw the exact handoffs in the (22, 72) example using SVG coordinates."""
from fractions import Fraction as F
from pathlib import Path
from xml.etree import ElementTree as ET

A, B = F(4,49), F(3,28)
FIRST = F(25,252)
LEFT, RIGHT = F(79,1000), F(109,1000)


def x(t):
    return round(150+760*float((t-LEFT)/(RIGHT-LEFT)),2)


def draw():
    svg = ET.Element('svg',xmlns='http://www.w3.org/2000/svg',width='950',height='326',
                     viewBox='0 0 950 326',role='img',attrib={'aria-labelledby':'title desc','font-family':'sans-serif'})
    ET.SubElement(svg,'title',id='title').text='Three exits before the first safe time'
    ET.SubElement(svg,'desc',id='desc').text=('The fixed runners first leave room at 4/49. Red intervals for speeds 72, 22 and 72 overlap in succession. The shared safe window opens at 25/252 and closes at 3/28. Equality at each unfilled endpoint counts.')
    def node(tag,**attrs):
        return ET.SubElement(svg,tag,{k.replace('_','-'):str(v) for k,v in attrs.items()})
    def text(px,py,s,size=16,anchor='start',weight=400,color='#253e4b'):
        node('text',x=px,y=py,font_size=size,text_anchor=anchor,font_weight=weight,fill=color).text=s
    node('rect',x=0,y=0,width=950,height=326,fill='white')
    text(24,35,'Three exits before the first safe time',27,weight=700)
    text(24,61,'Seven runners, observer at zero. A red bar marks times when that speed is too close.',17)
    for a,b,y,h,color in [(A,B,102,26,'#c5dce9'),(FIRST,B,137,99,'#d4ebdc')]:
        node('rect',x=x(a),y=y,width=x(b)-x(a),height=h,fill=color)
    text(23,122,'Fixed runners',16,weight=700)
    text((x(A)+x(B))/2,121,'all four allow this interval',15,anchor='middle')
    for v,y in ((72,160),(22,213)):
        text(23,y+5,'Speed '+str(v),17,weight=700)
        node('line',x1=x(LEFT),y1=y,x2=x(RIGHT),y2=y,stroke='#bdc8cb')
        for k in range(v+1):
            start,end=F(7*k-1,7*v),F(7*k+1,7*v)
            if start<LEFT or end>RIGHT: continue
            node('line',x1=x(start),y1=y,x2=x(end),y2=y,stroke='#a63e32',stroke_width=7)
            for t in (start,end):node('circle',cx=x(t),cy=y,r=4,fill='white',stroke='#a63e32',stroke_width=2)
            text((x(start)+x(end))/2,y-11,'lap '+str(k),14,anchor='middle')
    for t,name in [(A,'4/49'),(F(43,504),'43/504'),(F(15,154),'15/154'),(FIRST,'25/252'),(B,'3/28')]:
        px=x(t);node('line',x1=px,y1=235,x2=px,y2=247,stroke='#788a90')
        text(px,268,name,15,anchor='middle') if t!=F(15,154) and t!=FIRST else text(px,268,name,15,anchor='end' if t<FIRST else 'start')
    text((x(FIRST)+x(B))/2,194,'All clear',18,anchor='middle',weight=700,color='#205d43')
    text(24,309,'Open circles mark equality. The first common opening starts as speed 72 clears its seventh meeting.',16)
    ET.indent(svg)
    ET.ElementTree(svg).write(Path(__file__).with_name('three-exits.svg'),encoding='utf-8',xml_declaration=True)


if __name__=='__main__':
    draw()
