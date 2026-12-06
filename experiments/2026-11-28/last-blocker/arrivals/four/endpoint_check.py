"""Independent exact-real encoding of the four coverage questions (requires Z3)."""
import ctypes as ct
import ctypes.util
from fractions import Fraction as F
from shutil import which
from subprocess import run


def numeral(x):
    x=F(x)
    return str(x.numerator) if x.denominator==1 else f'(/ {x.numerator} {x.denominator})'


def both(*parts):
    return '(and '+' '.join(parts)+')'


def either(parts):
    return '(or '+' '.join(parts)+')'


def inside(t,left,right):
    return both(f'(< {left} {t})',f'(< {t} {right})')


def problem(n,count,extra):
    d=F(1,n)
    lines=['(set-logic QF_LRA)']
    def require(s):
        lines.append(f'(assert {s})')
    bands=[]
    for name,limit in [('b',2),('c',2),('e',4)]:
        p,s='p'+name,'s'+name
        lines.extend([f'(declare-const {p} Real)',f'(declare-const {s} Real)'])
        require(both(f'(>= {p} (/ 1 {limit}))',f'(<= {p} 1)',f'(>= {s} 0)',f'(<= {s} {p})'))
        for k in range(limit*count+1):
            end,start=f'R{name}{k}',f'L{name}{k}'
            lines.extend([f'(define-fun {end} () Real (+ {s} (* {k} {p})))',
                          f'(define-fun {start} () Real (- {end} (* {numeral(2*d)} {p})))'])
            bands.append((start,end,name))
    require(both('(>= pb pc)','(>= pc pe)'))
    require(extra)
    for i in range(count):
        left,right=numeral(i+d),numeral(i+1-d)
        # Any uncovered piece starts at the left endpoint or a blocked interval's
        # right endpoint. A touching point must have another strict blocker.
        require(either(inside(left,u,v) for u,v,_ in bands))
        for _,t,name in bands:
            in_gap=both(f'(<= {left} {t})',f'(<= {t} {right})')
            other=either(inside(t,u,v) for u,v,j in bands if j!=name)
            require(f'(=> {in_gap} {other})')
    return '\n'.join([*lines,'(check-sat)'])


def solve(script):
    if which('z3'):
        return run(['z3','-in'],input=script,text=True,capture_output=True,check=True).stdout.strip()
    z=ct.CDLL(ctypes.util.find_library('z3') or 'libz3.so')
    signatures=[('Z3_mk_config',[],ct.c_void_p),('Z3_del_config',[ct.c_void_p],None),
                ('Z3_mk_context',[ct.c_void_p],ct.c_void_p),('Z3_del_context',[ct.c_void_p],None),
                ('Z3_eval_smtlib2_string',[ct.c_void_p,ct.c_char_p],ct.c_char_p)]
    for name,args,result in signatures:
        func=getattr(z,name)
        func.argtypes,func.restype=args,result
    cfg=z.Z3_mk_config()
    ctx=z.Z3_mk_context(cfg)
    try:
        return z.Z3_eval_smtlib2_string(ctx,script.encode()).decode().strip()
    finally:
        z.Z3_del_context(ctx)
        z.Z3_del_config(cfg)


if __name__=='__main__':
    for n,count,test,expected in [(8,1,'true','sat'),(8,1,'(<= pc (/ 3 4))','unsat'),
                                  (8,1,'(<= pe (/ 4 7))','unsat'),(8,2,'true','unsat'),
                                  (9,1,'true','unsat')]:
        outcome=solve(problem(n,count,test))
        assert outcome==expected
        print(n,count,test,outcome)
