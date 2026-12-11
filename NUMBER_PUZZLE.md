# The terminal-digits puzzle

Version 0.1 — 10 December 2026. All numbers below are nonnegative integers. This is a stand-alone specification of a numerical generation problem. No knowledge of mathematical logic is needed to apply the rules. The construction is a provisional candidate offered for checking and improvement.

## 1. The target

Take the integer `g` supplied in [integer.txt](integer.txt) (549,273 decimal digits), and set `M = 10^549273`.

The digits begin `3887862270712156802058459445360489345189120256830194100107931861832530` and end `6036961373667183573457649866792498471930367723556737332384285986495114`.

SHA-256 of the ASCII decimal digits (no newline):
`21bde3c07b1a1e5048aff9ab95dde6da2f5d653db2cc5ca4d56554b6ad9a1199`.

**Question:** Can a finite sequence of the operations below, starting from the specified three integers, produce a number whose final 549,273 decimal digits are exactly `g`? Equivalently, can it produce `p` with `p mod M = g`?

## 2. Two numerical operations

For positive `a,b`, let `q` be the unique power of two with `q <= b < 2q`. Define

```
J(a,b) = aq + b - q.
```

For example, `J(24,25)=393`. For readability, a quoted hexadecimal digit string `s` stands for the integer with hexadecimal digits `1s`. Thus `'8'` means 24, `'5'` means 21, and `'3'` means 19. The notation `J('3',21,21)` means repeated application of `J` from left to right, and equals 4949. Every quoted string is just a fixed integer, not an unknown.

For nonnegative `a,b`, let `l` be the binary digit length of `b` (zero if `b=0`). Define the reversible pairing operation

```
P(a,b) = [2(a*2^l + b)+1]*2^l.
```

For example, `P(2,3)=92`. To reverse it, count the factors of two in the result to obtain `l`, divide them out, subtract 1, divide by 2, and take quotient and remainder on division by `2^l`. Check that the recovered remainder has binary length `l` (zero if it is zero). This rejects numbers not in the canonical range. These operations require only elementary integer arithmetic, comparison, and finite repetition.

## 3. Starting integers and the two moves

Start with the set

```
{0, 7996198380109824*M, 24155171084828672*M}.
```

The positive multiples of `M` are working integers; zero is also a working integer. A working integer `Mh` contains a list of five-field rows. A row `(t,a,b,c,d)` is packed as

```
R(t,a,b,c,d) = P(t,P(a,P(b,P(c,d)))).
```

A row with fewer than four fields after its first field is padded with zeros. For example `(1,24)` means `(1,24,0,0,0)`. The empty list has `h=0`; append a row of packed value `r` to a list of packed value `h` by replacing `h` with `P(h,r)`. Reversing the pairing recovers the rows from last to first, stopping at zero. The two nonzero starting integers contain the single rows `(1,24)` and `(2,21)`, respectively.

There are just two kinds of moves, applicable to any previously obtained working integer `Mh`:

1. **Extend:** Choose any row permitted by Section 4 using the earlier rows in `h`. Produce `M*P(h,R(t,a,b,c,d))`.
2. **Finish:** If the last row in `h` is `(7,n,0,0,0)` with `0<n<M`, produce `Mh+n`. This integer is an output, not a working integer, and cannot be extended. There is no other finishing move.

Keep any numbers obtained; you may return to any earlier working integer and choose a different extension. There are no other operations for producing new integers. In particular, unrestricted addition of two working integers is not permitted.

The factor `M` makes the terminal-digits question literal. Every starting or extended working integer ends in 549,273 zeros. The only other numbers that can be obtained are finishing outputs. Their remainder modulo `M` is exactly the last row's second field, with no accidental suffix matches.

## 4. The row rules (complete)

In the tables, `L_t(a,...)` means a row beginning with `t` and the displayed fields, padded with zeros. Every condition referring to an `L` row means that row must already occur in the current list, strictly earlier than the new row. All unquoted letters are integer placeholders. Write `E(a)` if `L_2(a)` or `L_3(a)` occurs earlier. In a rule with several placeholders, choose any values satisfying ALL the conditions. A choice of a quoted digit from a list means a separate rule for each indicated digit. No rule other than the following is permitted.

### Types 1, 2, and 3

| Earlier rows | New row |
|---|---|
| None | `L_1(24)` |
| `L_1(x)`, `s` is `'9'` or `'a'` | `L_1(J(x,s))` |
| None | `L_2(21)` |
| `L_1(x)` | `L_2(x)` |
| `L_2(x)` | `L_2(J('4',x))` |
| `L_2(x), L_2(y)`, `s` is `'6'` or `'7'` | `L_2(J(s,x,y))` |
| `L_2(x), L_2(y)` | `L_3(J('3',x,y))` |
| `L_3(x)` | `L_3(J('1',x))` |
| `L_3(x), L_3(y)` | `L_3(J('2',x,y))` |
| `L_1(x), L_3(y)` | `L_3(J('0',x,y))` |

### Type 4

Every proposed `L_4(x,z)` also requires earlier `L_1(x)` and `E(z)`.

| Additional conditions | New row |
|---|---|
| None | `L_4(x,21)` |
| `L_1(y)`, `x != y` | `L_4(x,y)` |
| `L_4(x,a)`, `s` is `'4'` or `'1'` | `L_4(x,J(s,a))` |
| `L_4(x,a), L_4(x,b)`, `s` is `'6','7','3'` or `'2'` | `L_4(x,J(s,a,b))` |
| `L_1(y), L_3(a)`, and either `x=y` or `L_4(x,a)` | `L_4(x,J('0',y,a))` |

### Type 5

Every proposed `L_5(x,t,c,d)` also requires earlier `L_1(x), L_2(t), E(c), E(d)`.

| Additional conditions | New row |
|---|---|
| `L_4(x,a)` | `L_5(x,t,a,a)` |
| None | `L_5(x,t,x,t)` |
| `L_5(x,t,a,b)`, `s` is `'4'` or `'1'` | `L_5(x,t,J(s,a),J(s,b))` |
| `L_5(x,t,a,b), L_5(x,t,c,d)`, `s` is `'6','7','3'` or `'2'` | `L_5(x,t,J(s,a,c),J(s,b,d))` |
| `L_1(y), L_4(y,t), L_5(x,t,a,b)`, `x != y` | `L_5(x,t,J('0',y,a),J('0',y,b))` |

### Type 7

Every proposed `L_7(n)` also requires an earlier `L_3(n)`. The following table lists **all** the possible values of `n` and the extra requirements. The six fixed values in the first rule are expressed in the same quoted hexadecimal notation as above.

| Additional conditions | Value of n |
|---|---|
| None | Any of `'13485'`, `'23484893889'`, `'36858'`, `'36848946889'`, `'37855'`, `'378489678898'` |
| `L_3(a), L_3(b)` | `J('2',a,'2',b,a)` |
| `L_3(a), L_3(b), L_3(c)`; set `p=J('2',a,'2',b,c)`, `q=J('2',a,b)`, `r=J('2',a,c)` | `J('2',p,'2',q,r)` |
| `L_3(a), L_3(b)` | `J('221',a,'1',b,'2',b,a)` |
| `L_1(x), L_2(t), L_3(a), L_5(x,t,a,b)` | `J('20',x,a,b)` |
| `L_1(x), L_3(a), L_3(b), L_4(x,a)` | `J('20',x,'2',a,b,'2',a,'0',x,b)` |
| `L_2(t)` | `J('3',t,t)` |
| `L_1(x), L_2(t), L_2(s), L_3(a), L_5(x,t,a,b), L_5(x,s,a,c)` | `J('23',t,s,'2',b,c)` |
| `L_1(x), L_3(a), L_5(x,21,a,b), L_2(J('4',x)), L_5(x,J('4',x),a,c)` | `J('2',b,'20',x,'2',a,c,'0',x,a)` |
| `L_7(a), L_7(J('2',a,b))` | `b` |
| `L_1(x), L_7(a)` | `J('0',x,a)` |

No types 6 or 8 are needed in this version. Labels have no significance for applying the puzzle rules.

## 5. A small trial

Beginning at zero, append these rows in order:

```
(1,24,0,0,0)
(2,21,0,0,0)
(3,4949,0,0,0)
(7,4949,0,0,0)
```

The first two are permitted without earlier rows. The third is obtained from `J('3',21,21)=4949`. The fourth uses the seventh listed Type 7 rule (`n=J('3',t,t)`). The list packs to

```
27593866479067803187186941551550419273504915373599819386623599517639038106426333462528
```

Multiply this by `M` and add 4949. This is a legitimate finishing output, with the last 549,273 digits consisting of zeros followed by 4949. As a smaller demonstration, if we temporarily use `M=10000`, the output is

```
275938664790678031871869415515504192735049153735998193866235995176390381064263334625284949
```

That demonstrates the mechanics; the actual puzzle still uses the original `M` and target `g`.

## 6. Try it

The companion [number_puzzle.py](number_puzzle.py) implements these rules by elementary integer operations. Run `python3 number_puzzle.py` for the example and checks. `check_history(rows)` accepts lists of five-field tuples, and `finish(rows,k)` constructs the corresponding finishing output with `M=10^k` if the list is valid. The checker is deliberately simple rather than optimized; checking large histories may be very expensive. It does not prove anything about the target's reachability.

Try to identify an invariant, find a winning history, or establish that no such history can exist. You can read [PUZZLE_EXPLANATION.md](PUZZLE_EXPLANATION.md) for the mathematical origin, but it is not required to state or attempt the puzzle.
