from fractions import Fraction as F
from itertools import product

GRID=[(i,j) for i in range(6) for j in range(3) if (i,j)!=(5,2)]+[(6,2)]
def search():
    candidates=[]
    for d in range(2,33):
        for x in range(d):
            for y in range(d):
                margins=[]
                for i,j in GRID:
                    ratios=[]
                    for k,l in GRID:
                        if (i,j)==(k,l):continue
                        v=((k-i)*x+(l-j)*y)%d
                        m=18*min(v,d-v)-d
                        if m<=0:break
                        ratios.append(F(m,18*d*(abs(k-i)+abs(l-j))))
                    else:
                        margins.append(min(ratios))
                        continue
                    margins.append(F(0))
                if max(margins):candidates.append((d,x,y,margins))
    optimal=min(max(c[3][i] for c in candidates) for i in range(18))
    print('optimal radius',optimal,'necessary height',1/(2*optimal))
    choices=set(range(18))
    while choices:
        column=max(candidates,key=lambda c:(sum(c[3][i]>=optimal for i in choices),-c[0]))
        inds=[i for i in choices if column[3][i]>=optimal]
        print(column[:3],[(GRID[i],str(column[3][i])) for i in inds])
        choices.difference_update(inds)
if __name__=='__main__':search()
