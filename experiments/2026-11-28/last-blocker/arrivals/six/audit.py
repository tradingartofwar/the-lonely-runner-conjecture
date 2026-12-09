"""Reproduce the bridge classification, independently certified period boxes, and exit budgets."""
import csv
from fractions import Fraction as F
from math import floor
from pathlib import Path
from classify import counts,order_rows
from consecutive import envelopes,solve,system

BOTH={'ebfdce','ecfdbe','fbedcf','fcedbf'}
def main():
    with Path('bridge-audit.csv').open('w',newline='') as f:
        out=csv.writer(f,lineterminator='\n')
        out.writerow(['n','first_order','two_gaps','three_gaps_if_two'])
        for n in (12,13):
            words=Path(f'orders-{n}.txt').read_text().split()
            assert len(words)==(550 if n==12 else 18)
            single=[F(1)]*5;double=[F(1)]*5
            passed=set()
            for w in words:
                box=envelopes(n,counts(w),tuple(sorted(set(order_rows(w,n)))))
                lows=[box[v][0] for v in 'bcdef']
                single=list(map(min,single,lows))
                two=solve(system(n,w,2))
                assert two in ('sat','unsat')
                three=''
                if two=='sat':
                    passed.add(w)
                    # Record that the independently checked raw-phase box covers this class.
                    low,high=([95,92,85,66,57],[100,100,100,76,76]) if w[0]=='e' else ([89,85,78,66,49],[100,100,100,100,81])
                    assert all(box[v][0]>=F(l,100) and box[v][1]<=F(h,100) for v,l,h in zip('bcdef',low,high))
                    double=list(map(min,double,lows))
                    three=solve(system(n,w,3))
                    assert three=='unsat'
                out.writerow((n,w,two,three))
            assert passed==(BOTH if n==12 else set())
            if n==12:
                for m,L,lows in [(2,F(17,6),single),(3,F(23,6),double)]:
                    per=[1+floor(L/p) for p in lows]
                    print(m,'slow blocks; lower periods',lows,'fast exits',per,'total',m+sum(per))
                    assert m+sum(per)<=63
            else:
                assert all(p>=F(k,100) for p,k in zip(single,[96,95,91,62,51]))
            print('n',n,'two-gap orders',sorted(passed))
    assert not Path('orders-14.txt').read_text().strip()

if __name__=='__main__':main()
