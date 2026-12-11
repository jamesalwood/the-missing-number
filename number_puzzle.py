#!/usr/bin/env python3
"""Numerical ledger puzzle, v0.1. No decoding of mathematical expressions.
Python 3.10+. Run with no arguments for small worked examples and tests.
Use check_history(rows) to check a proposed list of 5-field numerical rows.
"""
from itertools import product


def h(digits):
    return int('1' + digits, 16)


def join(a, b):
    if a <= 0 or b <= 0:
        raise ValueError('join requires positive integers')
    k = 1 << (b.bit_length() - 1)
    return a*k + b-k


def j(*parts):
    """Strings are hexadecimal constants with a leading 1; integers are values."""
    vals = [h(x) if isinstance(x, str) else x for x in parts]
    a = vals[0]
    for b in vals[1:]:
        a = join(a,b)
    return a


def pair(a,b):
    if min(a,b)<0:
        raise ValueError('nonnegative integers required')
    l=b.bit_length()
    return (2*((a<<l)+b)+1)<<l


def unpair(p):
    if p<=0:
        raise ValueError('positive pair required')
    l=(p & -p).bit_length()-1
    a,b=divmod(((p>>l)-1)//2,1<<l)
    if b.bit_length()!=l:
        raise ValueError('not a canonical pair')
    return a,b


def row(tag,*fields):
    if len(fields)>4: raise ValueError('too many fields')
    return (tag,*fields,*([0]*(4-len(fields))))


def pack_row(r):
    t,a,b,c,d=r
    return pair(t,pair(a,pair(b,pair(c,d))))


def unpack_row(r):
    t,x=unpair(r); a,x=unpair(x); b,x=unpair(x); c,d=unpair(x)
    return t,a,b,c,d


def pack_history(rows):
    n=0
    for r in rows: n=pair(n,pack_row(r))
    return n


def unpack_history(n):
    rows=[]
    while n:
        n,r=unpair(n); rows.append(unpack_row(r))
    return rows[::-1]


FIXED = tuple(h(x) for x in ('13485','23484893889','36858','36848946889','37855','378489678898'))
# The constants are hexadecimal payloads, NOT decimal digits.


def candidates(tag, previous):
    """Yield the finite set of possible rows of one type from earlier rows.
    Duplicate yields are harmless. Call only with previously validated rows.
    This is a transparent reference implementation, not a fast proof search.
    """
    V={a for t,a,b,c,d in previous if t==1}
    T={a for t,a,b,c,d in previous if t==2}
    F={a for t,a,b,c,d in previous if t==3}
    N={(a,b) for t,a,b,c,d in previous if t==4}
    U={(a,b,c,d) for t,a,b,c,d in previous if t==5}
    P={a for t,a,b,c,d in previous if t==7}
    E=T|F
    if tag==1:
        yield row(1,h('8'))
        for x in V:
            for s in ('9','a'): yield row(1,j(x,s))
    elif tag==2:
        yield row(2,h('5'))
        for x in V: yield row(2,x)
        for x in T: yield row(2,j('4',x))
        for x,y in product(T,repeat=2):
            for s in ('6','7'): yield row(2,j(s,x,y))
    elif tag==3:
        for x,y in product(T,repeat=2): yield row(3,j('3',x,y))
        for x in F: yield row(3,j('1',x))
        for x,y in product(F,repeat=2): yield row(3,j('2',x,y))
        for x,y in product(V,F): yield row(3,j('0',x,y))
    elif tag==4:
        for x in V:
            if h('5') in E: yield row(4,x,h('5'))
            for y in V & E:
                if x!=y: yield row(4,x,y)
            ns={a for v,a in N if v==x}
            for a in ns:
                for s in ('4','1'):
                    z=j(s,a)
                    if z in E: yield row(4,x,z)
            for a,b in product(ns,repeat=2):
                for s in ('6','7','3','2'):
                    z=j(s,a,b)
                    if z in E: yield row(4,x,z)
            for y,a in product(V,F):
                z=j('0',y,a)
                if z in E and (x==y or a in ns): yield row(4,x,z)
    elif tag==5:
        for x,t in product(V,T):
            for a in E:
                if (x,a) in N: yield row(5,x,t,a,a)
            if x in E and t in E: yield row(5,x,t,x,t)
            us={(a,b) for v,s,a,b in U if v==x and s==t}
            for a,b in us:
                for s in ('4','1'):
                    c,d=j(s,a),j(s,b)
                    if c in E and d in E: yield row(5,x,t,c,d)
            for (a,b),(c,d) in product(us,repeat=2):
                for s in ('6','7','3','2'):
                    m,n=j(s,a,c),j(s,b,d)
                    if m in E and n in E: yield row(5,x,t,m,n)
            for y in V:
                if y!=x and (y,t) in N:
                    for a,b in us:
                        c,d=j('0',y,a),j('0',y,b)
                        if c in E and d in E: yield row(5,x,t,c,d)
    elif tag==7:
        def raw():
            yield from FIXED
            for a,b in product(F,repeat=2):
                yield j('2',a,'2',b,a)
                yield j('221',a,'1',b,'2',b,a)
            for a,b,c in product(F,repeat=3):
                p=j('2',a,'2',b,c); q=j('2',a,b); r=j('2',a,c)
                yield j('2',p,'2',q,r)
            for x,t,a,b in U:
                if x in V and t in T and a in F: yield j('20',x,a,b)
            for x,a in N:
                if x in V and a in F:
                    for b in F: yield j('20',x,'2',a,b,'2',a,'0',x,b)
            for t in T: yield j('3',t,t)
            for (x,t,a,b),(y,s,c,d) in product(U,repeat=2):
                if x==y and a==c and x in V and t in T and s in T and a in F:
                    yield j('23',t,s,'2',b,d)
            for x,t,a,b in U:
                if x in V and t==h('5') and a in F:
                    s=j('4',x)
                    if s in T:
                        for y,u,c,d in U:
                            if (y,u,c)==(x,s,a): yield j('2',b,'20',x,'2',a,d,'0',x,a)
            for a in P:
                for b in F:
                    if j('2',a,b) in P: yield b
            for x,a in product(V,P): yield j('0',x,a)
        for n in raw():
            if n in F: yield row(7,n)


def allowed(r, previous):
    if len(r)!=5 or any(type(x)!=int or x<0 for x in r): return False
    return any(x==r for x in candidates(r[0], previous))


def check_history(rows):
    prior=[]
    for i,r in enumerate(rows):
        r=tuple(r)
        if not allowed(r,prior): return False,i
        prior.append(r)
    return True,None


def finish(rows,k):
    ok,i=check_history(rows)
    if not ok: raise ValueError(f'invalid row {i}')
    if not rows or rows[-1][0]!=7: raise ValueError('last row must have type 7')
    n=rows[-1][1]; m=10**k
    if not 0<n<m: raise ValueError('suffix out of range')
    return m*pack_history(rows)+n

if __name__=='__main__':
    # Small examples, not a verification of the missing number.
    assert h('8')==24 and h('5')==21
    assert join(24,25)==393 and j('3',21,21)==4949
    for a,b in product(range(30),repeat=2): assert unpair(pair(a,b))==(a,b)
    rows=[row(1,24),row(2,21),row(3,4949),row(7,4949)]
    assert check_history(rows)==(True,None)
    assert unpack_history(pack_history(rows))==rows
    assert check_history([row(7,4949)])==(False,0)
    assert check_history(rows[:-1]+[row(7,4950)])==(False,3)
    p=finish(rows,4)
    print('Initial coefficients:',pack_history(rows[:1]),pack_history(rows[1:2]))
    print('Example rows:',rows)
    print('Packed history:',pack_history(rows))
    print('Four-digit demonstration:',p)
    print('All example checks passed.')
