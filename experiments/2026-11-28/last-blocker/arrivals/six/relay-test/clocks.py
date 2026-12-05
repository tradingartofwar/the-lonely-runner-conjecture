"""Decide specified two-lap orders exactly in rational linear arithmetic."""
from fractions import Fraction as F
from pathlib import Path
import re
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[2]/'four'))
from endpoint_check import solve,numeral

def disjunction(terms):return '(or '+' '.join(terms)+')'

def system(first,second,greedy=False):
    q=len(first);letters=sorted(set(first))
    if (q<6 or len(letters)!=q-1 or first[0]!=first[-1] or len(second)!=q
            or sorted(second[1:])!=letters or second[0]!=second[-1]):
        raise ValueError('Expected q>=6, one doubled endpoint letter per word, and the same clocks')
    script=['(set-logic QF_LRA)']
    def require(c):script.append(f'(assert {c})')
    def interval_end(v,k):return f'(+ x{v} (* {k*q} p{v}))'
    for v in letters:
        script.extend(f'(declare-const {name}{v} Real)' for name in ('p','x'))
        require(f'(and (> p{v} {numeral(F(2,q-1))}) (< p{v} 1) (> x{v} 0) (< x{v} {q}))')
    for a,b in zip(letters,letters[1:]):require(f'(> p{a} p{b})')
    for lap,word in enumerate((first,second)):
        prev=str(lap*q);offset=lap*q+q-1
        for i,v in enumerate(word):
            end=f't{lap}_{i}'
            script.append(f'(declare-const {end} Real)')
            require(f'(and (< {prev} {end}) (< {end} (+ {prev} p{v})))')
            require(f'({">" if i==q-1 else "<="} {end} {offset})')
            if lap==0:
                k=1 if i==q-1 else 0
                require(f'(= {end} {interval_end(v,k)})')
            else:
                require(disjunction(f'(= {end} {interval_end(v,k)})' for k in range(1,q)))
            if greedy:
                for u in letters:
                    if u==v:continue
                    for k in range(-(q//2),q):
                        other=interval_end(u,k)
                        require(f'(=> (and (< (- {other} p{u}) {prev}) (< {prev} {other})) '
                                f'({"<" if u<v else "<="} {other} {end}))')
            prev=end
    return '\n'.join(script)

def status(first,second,greedy=False):
    return solve(system(first,second,greedy)+'\n(check-sat)')

def witness(first,second,greedy=False):
    prefix=system(first,second,greedy)
    assert solve(prefix+'\n(check-sat)')=='sat'
    names=['p'+v for v in sorted(set(first))]+['x'+v for v in sorted(set(first))]
    result=solve(prefix+'\n(check-sat)\n(get-value ('+' '.join(names)+'))')
    vals={name:F(int(a),int(b)) for name,a,b in re.findall(r'\(([px]\w) \(/ (\d+)\.0 (\d+)\.0\)\)',result)}
    vals.update({name:F(int(a)) for name,a in re.findall(r'\(([px]\w) (\d+)\.0\)',result)})
    assert set(vals)==set(names),result
    return vals

if __name__=='__main__':
    import csv
    from forecast import emit
    def scored():
        with open('predictions.csv',newline='') as f:
            for row in csv.DictReader(f):
                w,u=row['first'],row['second']
                overlap=status(w,u)
                greedy=status(w,u,True) if overlap=='sat' else overlap
                assert {overlap,greedy}<={'sat','unsat'}
                yield dict(**row,overlap_chain=overlap,latest_exit=greedy)
    emit(scored())
