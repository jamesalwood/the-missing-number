#!/usr/bin/env python3
"""Generate a literal self-referential PA sentence, its hexadecimal and decimal code.
Only the 11 tokens in ALPHABET occur in the output sentence. No external libraries
are needed except optional system libgmp for rapid decimal conversion.
"""
from pathlib import Path
import sys, hashlib, ctypes, ctypes.util
from functools import reduce
ALPHABET='!~>=sz+*vab'  # digit 0 through A in this exact order
DIGITS='0123456789a'
TRANS=str.maketrans(ALPHABET,DIGITS)

def code(s): return int('1'+s.translate(TRANS),16)
def num(n):
    if n==0: return 'z'
    digits=[]
    while n>=4:
        n,r=divmod(n,4)
        digits.append('s'*r+'*ssssz')
    return ''.join(digits)+'s'*n+'z'
# All expressions below are strings of primitive prefix tokens. Fresh names
# are globally unique (except deliberately shared free variables).
nextvar=0
def fresh():
    global nextvar
    nextvar+=1
    return 'v'+bin(nextvar)[2:].translate(str.maketrans('01','ab'))
def vs(n): return [fresh() for _ in range(n)]
def eq(a,b): return '='+a+b
def add(a,b): return '+'+a+b
def mul(a,b): return '*'+a+b
def neg(a): return '~'+a
def imp(a,b): return '>'+a+b
def fa(v,a): return '!'+v+a
def ex(v,a): return neg(fa(v,neg(a)))
def AND(*args):
    return reduce(lambda a,b: neg(imp(a,neg(b))),args) if args else eq('z','z')
def OR(*args):
    return reduce(lambda a,b: imp(neg(a),b),args) if args else neg(eq('z','z'))
def EXISTS(vs,a):
    for v in reversed(vs): a=ex(v,a)
    return a
def le(a,b):
    d=fresh(); return ex(d,eq(add(a,d),b))
def lt(a,b):
    d=fresh(); return ex(d,eq(add('s'+a,d),b))
def const(s): return num(code(s))
def pow2(k):
    d,q,h=vs(3)
    # All divisors d>1 are even; the search is bounded by k.
    return AND(neg(eq(k,'z')),fa(d,fa(q,imp(AND(le(d,k),le(q,k),eq(mul(d,q),k)),OR(eq(d,'sz'),ex(h,AND(le(h,k),eq(d,add(h,h)))))))))
def cat(a,b,c):
    k=fresh()
    return ex(k,AND(pow2(k),le(k,b),lt(b,add(k,k)),eq(add(c,k),add(mul(a,k),b))))
# Constructor pattern: literal token fragments are integers, other parts are
# arithmetic terms for codes. Relation concatenates in order.
def L(s): return const(s)
def pattern(out,*parts,direct=False):
    if len(parts)==1: return eq(out,parts[0])
    mids=vs(len(parts)-2)
    vals=[parts[0]]+mids+[out]
    return EXISTS(mids,AND(*((cat if direct else K)(vals[i],parts[i+1],vals[i+1]) for i in range(len(parts)-1))))
def beta(b,c,j,r):
    q=fresh(); m='s'+mul('s'+j,c)
    return ex(q,AND(eq(b,add(mul(q,m),r)),lt(r,m)))
# Row tags: variable, term, formula, not-free, substitution, numeral, theorem, concatenation.
VAR,TERM,FORM,NF,SUB,NUM,THM,CAT=range(1,9)
B,C,I,H=vs(4)
MAX_CONSTANT=0
def row(i,tag,*fields):
    global MAX_CONSTANT
    fields=[tag]+list(fields)+['z']*(4-len(fields))
    # Closed field constants need only one common upper-bound condition.
    def value(t):
        # Closed term as reverse prefix stack.
        stack=[]
        for op in reversed(t):
            if op=='z': stack.append(0)
            elif op=='s': stack.append(stack.pop()+1)
            elif op in '+*':
                a,b=stack.pop(),stack.pop(); stack.append(a+b if op=='+' else a*b)
            else: raise ValueError(op)
        assert len(stack)==1
        return stack[0]
    bounds=[]
    for x in dict.fromkeys(fields):
        if 'v' in x: bounds.append(lt(x,H))
        else: MAX_CONSTANT=max(MAX_CONSTANT,value(x))
    while len(fields)>1 and fields[-1]=='z': fields.pop()
    packed=fields[-1]
    for x in reversed(fields[:-1]): packed=add(x,mul(H,packed))
    return AND(*bounds,beta(B,C,i,packed))
def prev(tag,*fields):
    j=fresh(); return ex(j,AND(lt(j,I),row(j,num(tag),*fields)))
def V(a): return prev(VAR,a)
def T(a): return prev(TERM,a)
def F(a): return prev(FORM,a)
def E(a): return OR(T(a),F(a))
def N(v,a): return prev(NF,v,a)
def U(v,t,a,b): return prev(SUB,v,t,a,b)
def M(n,t): return prev(NUM,n,t)
def P(a): return prev(THM,a)
def K(a,b,c): return prev(CAT,a,b,c)

def rule(n,fn):
    vv=vs(n); return EXISTS(vv,fn(*vv))

def valid(tag,a,b,c,d):
    def branch(k,arity,body):
        return AND(eq(tag,num(k)),*(eq(x,'z') for x in [a,b,c,d][arity:]),body)
    var=OR(eq(a,L('v')),*(rule(1,lambda u: AND(V(u),pattern(a,u,L(bit)))) for bit in 'ab'))
    term=OR(eq(a,L('z')),V(a),rule(1,lambda u: AND(T(u),pattern(a,L('s'),u))),*(rule(2,lambda u,w: AND(T(u),T(w),pattern(a,L(op),u,w))) for op in '+*'))
    form=OR(rule(2,lambda u,w: AND(T(u),T(w),pattern(a,L('='),u,w))),rule(1,lambda u: AND(F(u),pattern(a,L('~'),u))),rule(2,lambda u,w: AND(F(u),F(w),pattern(a,L('>'),u,w))),rule(2,lambda v,u: AND(V(v),F(u),pattern(a,L('!'),v,u))))
    # NF(v,expr): v is not free in expr. Require a well-formed expression.
    nf=AND(V(a),E(b),OR(eq(b,L('z')),AND(V(b),neg(eq(a,b))),*(rule(1,lambda u: AND(N(a,u),pattern(b,L(op),u))) for op in 's~'),*(rule(2,lambda u,w: AND(N(a,u),N(a,w),pattern(b,L(op),u,w))) for op in '+*=>'),rule(2,lambda v,u: AND(V(v),F(u),pattern(b,L('!'),v,u),OR(eq(a,v),N(a,u))))))
    # SUB(v,t,expr,result): ordinary free, capture-avoiding substitution.
    sub=AND(V(a),T(b),E(c),E(d),OR(AND(N(a,c),eq(c,d)),AND(eq(c,a),eq(d,b)),*(rule(2,lambda u,r: AND(U(a,b,u,r),pattern(c,L(op),u),pattern(d,L(op),r))) for op in 's~'),*(rule(4,lambda u,w,r,s: AND(U(a,b,u,r),U(a,b,w,s),pattern(c,L(op),u,w),pattern(d,L(op),r,s))) for op in '+*=>'),rule(3,lambda v,u,r: AND(V(v),neg(eq(a,v)),N(v,b),U(a,b,u,r),pattern(c,L('!'),v,u),pattern(d,L('!'),v,r)))))
    numeral=OR(*(AND(eq(a,num(r)),eq(b,L('s'*r+'z'))) for r in range(BASE)),*(rule(2,lambda m,t: AND(neg(eq(m,'z')),M(m,t),eq(a,'s'*r+mul(num(BASE),m)),pattern(b,L('s'*r+'*va'),t))) for r in range(BASE)))
    # Theorem rows: Hilbert calculus. All displayed formulas must be well formed.
    th=[]
    # Propositional axioms (metavariables are formula codes).
    th.append(rule(3,lambda u,w,r: AND(F(u),F(w),pattern(r,L('>'),w,u),pattern(a,L('>'),u,r))))
    th.append(rule(6,lambda u,w,r,p,q,t: AND(F(u),F(w),F(r),pattern(p,L('>'),u,L('>'),w,r),pattern(q,L('>'),u,w),pattern(t,L('>'),u,r),pattern(a,L('>'),p,L('>'),q,t))))
    th.append(rule(2,lambda u,w: AND(F(u),F(w),pattern(a,L('>>~'),u,L('~'),w,L('>'),w,u))))
    # Universal instantiation and distribution (with free-variable restriction).
    th.append(rule(4,lambda v,t,u,r: AND(V(v),T(t),F(u),U(v,t,u,r),pattern(a,L('>!'),v,u,r))))
    th.append(rule(3,lambda v,u,w: AND(V(v),F(u),F(w),N(v,u),pattern(a,L('>!'),v,L('>'),u,w,L('>'),u,L('!'),v,w))))
    # Equality reflexivity and substitutivity.
    th.append(rule(1,lambda t: AND(T(t),pattern(a,L('='),t,t))))
    th.append(rule(6,lambda v,t,s,u,r,w: AND(V(v),T(t),T(s),F(u),U(v,t,u,r),U(v,s,u,w),pattern(a,L('>='),t,s,L('>'),r,w))))
    # Six basic arithmetic axioms. Open instances are universally generalizable.
    x,y='v','va'
    axioms=['~ = s v z','> = s v s va = v va','= + v z v','= + v s va s + v va','= * v z z','= * v s va + * v va v']
    th.extend(eq(a,L(s.replace(' ',''))) for s in axioms)
    # Full induction: A(0) -> ((forall v (A(v)->A(Sv))) -> forall v A(v)).
    th.append(rule(4,lambda v,u,r,w: AND(V(v),F(u),U(v,L('z'),u,r),rule(1,lambda t: AND(T(t),pattern(t,L('s'),v),U(v,t,u,w))),pattern(a,L('>'),r,L('>!'),v,L('>'),u,w,L('!'),v,u))))
    # Modus ponens and unrestricted universal generalization (no assumptions).
    th.append(rule(2,lambda u,r: AND(P(u),P(r),pattern(r,L('>'),u,a))))
    th.append(rule(2,lambda v,u: AND(V(v),P(u),pattern(a,L('!'),v,u))))
    theorem=AND(F(a),OR(*th))
    return OR(branch(VAR,1,var),branch(TERM,1,term),branch(FORM,1,form),branch(NF,2,nf),branch(SUB,4,sub),branch(NUM,2,numeral),branch(THM,1,theorem),branch(CAT,3,cat(a,b,c)))

def rename(s):
    # Alpha-convert bound names only; v is reserved for the free variable.
    pool=['v'+bin(i)[3:].translate(str.maketrans('01','ab')) for i in range(2,4096)]
    used={'v'}; scopes={}; out=[]; pos=0; todo=['F']
    def var():
        nonlocal pos
        assert s[pos]=='v'; start=pos; pos+=1
        while pos<len(s) and s[pos] in 'ab': pos+=1
        return s[start:pos]
    while todo:
        k=todo.pop()
        if isinstance(k,tuple):
            old,new=k; scopes[old].pop(); used.remove(new); continue
        op=s[pos]
        if k=='T' and op=='v':
            old=var(); out.append(scopes[old][-1] if scopes.get(old) else old); continue
        pos+=1; out.append(op)
        if k=='F' and op=='!':
            old=var(); new=next(x for x in pool if x not in used)
            used.add(new); scopes.setdefault(old,[]).append(new); out.append(new)
            todo.extend([(old,new),'F'])
        elif k=='F' and op=='~': todo.append('F')
        elif k=='F' and op=='>': todo.extend(['F','F'])
        elif k=='F' and op=='=': todo.extend(['T','T'])
        elif k=='T' and op=='s': todo.append('T')
        elif k=='T' and op in '+*': todo.extend(['T','T'])
        elif k=='T' and op=='z': pass
        else: raise ValueError((pos,k,op))
    assert pos==len(s)
    return ''.join(out)

BASE=8
DIAG_PREFIX='!va>=va'+'s'*BASE+'z'+'!v>=v'
def diag_num(n):
    digits=[]
    while n>=BASE:
        n,r=divmod(n,BASE)
        digits.append('s'*r+'*va')
    return ''.join(digits)+'s'*n+'z'

def construct():
    global nextvar,MAX_CONSTANT
    MAX_CONSTANT=0
    nextvar=4  # B, C, I, H occupy the first four names.
    # F(v) says there is no certificate proving D(v), where D(n) is the
    # string DIAG_PREFIX + diag_num(n) + the string of code n.
    # Certificate length is k; rows 0,...,k-1 are validated.
    k,j,t,g,h=vs(5); tag,a,b,c,d=vs(5)
    local=fa(I,imp(lt(I,k),EXISTS([tag,a,b,c,d],AND(row(I,tag,a,b,c,d),valid(tag,a,b,c,d)))))
    goal=AND(lt(j,k),row(j,num(NUM),'v',t),pattern(g,L(DIAG_PREFIX),t,'v',direct=True),lt(h,k),row(h,num(THM),g))
    template=neg(EXISTS([B,C,H,k,j,t,g,h],AND(lt(num(MAX_CONSTANT),H),local,goal)))
    template=rename(template)
    n=code(template)
    sentence=DIAG_PREFIX+diag_num(n)+template
    return template,sentence

# Independent syntax parser: iterative stack of pending categories and bound
# variable events; it does not call the construction helpers above.
def check(s):
    i=0; pending=[('F',None)]; bound={}; free=set()
    def variable():
        nonlocal i
        assert s[i]=='v',(i,s[i:i+20]); j=i; i+=1
        while i<len(s) and s[i] in 'ab': i+=1
        return s[j:i]
    while pending:
        kind,name=pending.pop()
        if kind=='END':
            bound[name]-=1; continue
        op=s[i]; i+=1
        if kind=='F':
            if op=='!':
                name=variable(); bound[name]=bound.get(name,0)+1
                pending.extend([('END',name),('F',None)])
            elif op=='~': pending.append(('F',None))
            elif op=='>': pending.extend([('F',None)]*2)
            elif op=='=': pending.extend([('T',None)]*2)
            else: raise ValueError((i,kind,op))
        else:
            if op=='v':
                i-=1; name=variable()
                if not bound.get(name,0): free.add(name)
            elif op=='z': pass
            elif op=='s': pending.append(('T',None))
            elif op in '+*': pending.extend([('T',None)]*2)
            else: raise ValueError((i,kind,op))
    assert i==len(s),(i,len(s))
    return free

def decimal(h):
    # libgmp gives fast exact conversion even for millions of digits.
    libname=ctypes.util.find_library('gmp')
    if not libname:
        sys.set_int_max_str_digits(0); return str(int(h,16))
    lib=ctypes.CDLL(libname)
    class MPZ(ctypes.Structure):
        _fields_=[('alloc',ctypes.c_int),('size',ctypes.c_int),('limbs',ctypes.c_void_p)]
    x=MPZ(); ptr=ctypes.byref(x)
    init=lib.__gmpz_init; init.argtypes=[ctypes.POINTER(MPZ)]; init(ptr)
    f=lib.__gmpz_set_str; f.argtypes=[ctypes.POINTER(MPZ),ctypes.c_char_p,ctypes.c_int]; f.restype=ctypes.c_int
    assert f(ptr,h.encode(),16)==0
    out=ctypes.create_string_buffer(len(h)*2+4)
    get=lib.__gmpz_get_str; get.argtypes=[ctypes.c_void_p,ctypes.c_int,ctypes.POINTER(MPZ)]; get.restype=ctypes.c_void_p
    get(out,10,ptr); result=out.value.decode()
    # Independently round-trip decimal back to hexadecimal using GMP.
    assert f(ptr,result.encode(),10)==0
    get(out,16,ptr); assert out.value.decode()==h
    clear=lib.__gmpz_clear; clear.argtypes=[ctypes.POINTER(MPZ)]; clear(ptr)
    return result

def main():
    out=Path(sys.argv[1]) if len(sys.argv)>1 else Path('.')
    out.mkdir(parents=True,exist_ok=True)
    template,sentence=construct()
    assert check(template)=={'v'}
    assert check(sentence)==set()
    h='1'+sentence.translate(TRANS)
    assert all(ch in '0123456789a' for ch in h)
    d=decimal(h)
    for name,s in [('template.pa',template),('sentence.pa',sentence),('integer.hex',h),('integer.txt',d)]:
        (out/name).write_text(s+'\n',encoding='ascii')
        print(name,len(s),'SHA256',hashlib.sha256(s.encode()).hexdigest())
    print('decimal first/last 70:',d[:70],d[-70:])
    print('template bits',code(template).bit_length(),'sentence bits',int(h,16).bit_length())
if __name__=='__main__': main()
