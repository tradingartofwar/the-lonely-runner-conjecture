"""Hand-off orders that could cover a whole safe gap. All arithmetic is rational."""
from fractions import Fraction as F
from itertools import product

LETTERS = 'bce'
PAIR_SEGMENTS = ('','c','e','ce','ec','ece')


def constraints(word,n):
    # Coordinates are (1, b/c, b/e). Each returned row must be strictly positive.
    def counts(s):
        return [2*s.count(v) for v in LETTERS]
    cover = counts(word)
    cover[0] -= n-2
    yield cover
    for i,v in enumerate(word):
        occurrences = 0
        for j in range(i+1,len(word)):
            if word[j]==v:
                occurrences+=1
                row=counts(word[i+1:j])
                row[LETTERS.index(v)]-=n*occurrences-2
                yield row


def clip(poly,coeff):
    def value(point):
        return coeff[0]+coeff[1]*point[0]+coeff[2]*point[1]
    out=[]
    for a,b in zip(poly,poly[1:]+poly[:1]):
        x,y=value(a),value(b)
        if x>=0:
            out.append(a)
        if x*y<0:
            out.append(tuple((y*k-x*l)/(y-x) for k,l in zip(a,b)))
    return out


def possible(n):
    words=set(PAIR_SEGMENTS)|{l+'b'+r for l,r in product(PAIR_SEGMENTS,repeat=2)}
    words.remove('')
    assert len(words)==41
    ans=[]
    for word in sorted(words):
        poly=[(F(0),F(0)),(F(1),F(0)),(F(1),F(1))]
        for row in constraints(word,n):
            if not any(row):
                poly=[]    # The strict inequality 0>0 is impossible.
                break
            poly=clip(poly,row)
        area2=sum(x*v-y*u for (x,y),(u,v) in zip(poly,poly[1:]+poly[:1]))
        if area2>0:
            ans.append(word)
    return ans


if __name__=='__main__':
    assert possible(8)==['ebce','ecbe']
    assert possible(9)==[]
    for n in (8,9):
        print(n,'possible words out of 41:',possible(n))
