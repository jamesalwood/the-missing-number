from pathlib import Path
p=Path(__file__).parent
s=(p/'baseline.py').read_text()
s=s.replace('def num(n):\n', 'def binary_num(n):\n',1)
a=s.index('# All expressions below')
s=s[:a]+'''def num(n):
    if n==0: return 'z'
    digits=[]
    while n>=4:
        n,r=divmod(n,4)
        digits.append('s'*r+'*ssssz')
    return ''.join(digits)+'s'*n+'z'
'''+s[a:]
s=s.replace('def pattern(out,*parts):','def pattern(out,*parts,direct=False):').replace('cat(vals[i],parts[i+1],vals[i+1])','(cat if direct else K)(vals[i],parts[i+1],vals[i+1])')
s=s.replace('VAR,TERM,FORM,NF,SUB,NUM,THM=range(1,8)\nB,C,I=vs(3)','VAR,TERM,FORM,NF,SUB,NUM,THM,CAT=range(1,9)\nB,C,I,H=vs(4)')
a=s.index('def row('); b=s.index('def prev(',a)
s=s[:a]+'''def row(i,tag,*fields):
    fields=[tag]+list(fields)+['z']*(4-len(fields))
    packed=fields[-1]
    for x in reversed(fields[:-1]): packed=add(x,mul(H,packed))
    return AND(*(lt(x,H) for x in fields),beta(B,C,i,packed))
'''+s[b:]
s=s.replace('def P(a): return prev(THM,a)','def P(a): return prev(THM,a)\ndef K(a,b,c): return prev(CAT,a,b,c)')
a=s.index('    numeral=');b=s.index('    # Theorem rows',a)
s=s[:a]+'''    numeral=OR(*(AND(eq(a,num(r)),eq(b,L(num(r)))) for r in range(4)),*(rule(2,lambda m,t: AND(neg(eq(m,'z')),M(m,t),eq(a,'s'*r+mul(num(4),m)),pattern(b,L('s'*r+'*ssssz'),t))) for r in range(4)))
'''+s[b:]
s=s.replace('branch(THM,1,theorem))','branch(THM,1,theorem),branch(CAT,3,cat(a,b,c)))')
s=s.replace('nextvar=3  # B, C, I occupy the first three names.','nextvar=4  # B, C, I, H occupy the first four names.')
s=s.replace("pattern(g,L('!v>=v'),t,'v')","pattern(g,L('!v>=v'),t,'v',direct=True)")
s=s.replace('EXISTS([B,C,k,j,t,g,h],AND(local,goal))','EXISTS([B,C,H,k,j,t,g,h],AND(local,goal))')
s=s.replace('    n=code(template)','    template=rename(template)\n    n=code(template)')
a=s.index('def construct():')
s=s[:a]+'''def rename(s):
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

'''+s[a:]
(p/'construct.py').write_text(s)
