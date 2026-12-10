from pathlib import Path
p=Path(__file__).parent
s=(p/'construct.py').read_text()
s=s.replace('def row(i,tag,*fields):','MAX_CONSTANT=0\ndef row(i,tag,*fields):\n    global MAX_CONSTANT')
s=s.replace('    packed=fields[-1]\n    for x in reversed(fields[:-1]): packed=add(x,mul(H,packed))\n    return AND(*(lt(x,H) for x in fields),beta(B,C,i,packed))','''    # Closed field constants need only one common upper-bound condition.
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
    return AND(*bounds,beta(B,C,i,packed))''')
s=s.replace('    template=neg(EXISTS([B,C,H,k,j,t,g,h],AND(local,goal)))','    template=neg(EXISTS([B,C,H,k,j,t,g,h],AND(lt(num(MAX_CONSTANT),H),local,goal)))')
s=s.replace('    global nextvar\n    nextvar=4','    global nextvar,MAX_CONSTANT\n    MAX_CONSTANT=0\n    nextvar=4')
(p/'packed.py').write_text(s)
# Parameterised diagonal numeral: same PA language, no added symbols.
for base in [4,8,16]:
    t=s.replace('def construct():',f'''BASE={base}
DIAG_PREFIX='!va>=va'+'s'*BASE+'z'+'!v>=v'
def diag_num(n):
    digits=[]
    while n>=BASE:
        n,r=divmod(n,BASE)
        digits.append('s'*r+'*va')
    return ''.join(digits)+'s'*n+'z'

def construct():''')
    t=t.replace("for r in range(4)),*(rule(2,lambda m,t: AND(neg(eq(m,'z')),M(m,t),eq(a,'s'*r+mul(num(4),m)),pattern(b,L('s'*r+'*ssssz'),t))) for r in range(4))", "for r in range(BASE)),*(rule(2,lambda m,t: AND(neg(eq(m,'z')),M(m,t),eq(a,'s'*r+mul(num(BASE),m)),pattern(b,L('s'*r+'*va'),t))) for r in range(BASE))")
    # base cases of numeral must use unary n, not closed base4 num(n)
    t=t.replace('eq(b,L(num(r)))','eq(b,L(\'s\'*r+\'z\'))')
    t=t.replace("L('!v>=v'),t,'v',direct=True", "L(DIAG_PREFIX),t,'v',direct=True")
    t=t.replace("sentence='!v>=v'+num(n)+template", "sentence=DIAG_PREFIX+diag_num(n)+template")
    (p/f'base{base}.py').write_text(t)
