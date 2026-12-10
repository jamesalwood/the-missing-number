#!/usr/bin/env python3
"""Independent structural verification. Does not import the generator."""
from pathlib import Path
import hashlib,sys
p=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).parent
f=(p/'template.pa').read_text().strip(); g=(p/'sentence.pa').read_text().strip()
h=(p/'integer.hex').read_text().strip(); d=(p/'integer.txt').read_text().strip()
enc=str.maketrans('!~>=sz+*vab','0123456789a')
assert h=='1'+g.translate(enc)
assert len(f)==52274 and len(g)==456161 and len(d)==549273
assert d.isascii() and d.isdecimal() and d[0]!='0'
assert hashlib.sha256(d.encode()).hexdigest()=='21bde3c07b1a1e5048aff9ab95dde6da2f5d653db2cc5ca4d56554b6ad9a1199'
# Independently decode the diagonal term as a base-eight Horner expression.
prefix='!va>=va'+'s'*8+'z'+'!v>=v'
assert g.startswith(prefix) and g.endswith(f)
t=g[len(prefix):-len(f)]; pos=0; digits=[]
while True:
    r=0
    while pos<len(t) and t[pos]=='s': pos+=1; r+=1
    assert 0<=r<8
    digits.append(r)
    if t[pos:]=='z': break
    assert t[pos:pos+3]=='*va'; pos+=3
assert digits[-1]>0
n=0
for digit in reversed(digits): n=8*n+digit
assert n==int('1'+f.translate(enc),16)
# Independent iterative parser and binding-insensitive fingerprint.
def parse(s):
    pending=['F']; pos=0; binders=[]; scope={}; free=set(); trace=hashlib.sha256()
    def var():
        nonlocal pos
        assert s[pos]=='v'; start=pos; pos+=1
        while pos<len(s) and s[pos] in 'ab': pos+=1
        return s[start:pos]
    while pending:
        kind=pending.pop()
        if isinstance(kind,tuple):
            name=kind[0]; assert binders.pop()==name; scope[name].pop(); continue
        ch=s[pos]
        if kind=='T' and ch=='v':
            name=var()
            if scope.get(name): trace.update(('B'+str(len(binders)-1-scope[name][-1])+';').encode())
            else: free.add(name); trace.update(('F'+name+';').encode())
            continue
        pos+=1; trace.update(ch.encode())
        if kind=='F' and ch=='!':
            name=var(); scope.setdefault(name,[]).append(len(binders)); binders.append(name)
            pending.extend([(name,),'F'])
        elif kind=='F' and ch=='~': pending.append('F')
        elif kind=='F' and ch=='>': pending.extend(['F','F'])
        elif kind=='F' and ch=='=': pending.extend(['T','T'])
        elif kind=='T' and ch=='z': pass
        elif kind=='T' and ch=='s': pending.append('T')
        elif kind=='T' and ch in '+*': pending.extend(['T','T'])
        else: raise ValueError((pos,kind,ch))
    assert pos==len(s)
    return free,trace.hexdigest()
assert parse(f)[0]=={'v'} and parse(g)[0]==set()
for q in [1000000007,1000000009,998244353,2305843009213693951]:
    def rem(s,base):
        r=0
        for i in range(0,len(s),12):
            t=s[i:i+12]; r=(r*pow(base,len(t),q)+int(t,base))%q
        return r
    assert rem(h,16)==rem(d,10)
    print('radix check mod',q,':',rem(d,10))
print('PASS: grammar, closedness, diagonal term, encoding, decimal digest and modular radix checks.')
