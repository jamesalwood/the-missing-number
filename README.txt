THE MISSING NUMBER — Version 0.2 (10 December 2026)
Candidate for independent mathematical review; not a peer-reviewed result.

Result
------
549,273 decimal digits; 456,161 primitive syntax characters in G; 52,274 in F.
SHA-256 of decimal digits without newline:
21bde3c07b1a1e5048aff9ab95dde6da2f5d653db2cc5ca4d56554b6ad9a1199

Run `python3 construct.py output_directory`, then `python3 verify.py output_directory`.
The generator checks exact GMP decimal/hex round trip if libgmp is available.
The independent verifier checks the numeral, grammar, binding, hash and four
modular radix conversions. These are structural checks, not a proof assistant.

1. Fixed language and encoding
Identical to baseline (BASELINE_README.txt sections 1–2), except that auxiliary
closed arithmetic constants now use a base-four Horner term. The alphabet
!~>=sz+*vab maps to 0123456789a in that order; a leading 1 is the sentinel.
Variables v followed by a maximal suffix of a/b; prefix syntax; no extra
primitive predicates or connectives. Same Hilbert calculus, same full induction
schema. The six arithmetic axioms plus induction are equivalent to standard PA;
in particular the predecessor-or-zero axiom follows by induction on x using
x=0 or exists y x=Sy. Logical rules and axioms are unchanged.

2. Modified certificate calculus
The original seven judgment tags and local rules remain, with the exception of
the numeral convention below. A new eighth tag CAT(A,B,D) certifies numerical
sentinel concatenation using the original cat arithmetic formula. All such
premises in local rules are now previous CAT rows. This is sound because each
CAT row has to satisfy the direct arithmetic relation. It is complete because
a true concatenation relation may be inserted as an earlier CAT row. All
other rules check the same patterns. The concatenation operation works by
choosing the unique power of two k <= B < 2k and requiring D+k=A*k+B.
For sentinel codes, k=16^(length of B's payload); thus this is exactly the
concatenation of payloads, keeping the sentinel of A. The power-of-two test
is correct in N by prime factorization (positive number has no odd divisor
other than 1). CAT is only a certificate tag, not a language symbol.

Instead of five beta queries for five fields, each row is one number
R = tag + H*(a + H*(b + H*(c + H*d))). H is existentially quantified, and
all fields must lie in [0,H). H exceeds the largest fixed closed field
constant appearing in any row query. The generator computes that maximum
when generating local and goal queries, then inserts its bound in F.
Variable field bounds are checked at each query. Leading zero high fields
can be dropped. For H greater than the maximum constant and every field of
a finite certificate, each row has unique radix-H digits; equality of packed
numbers implies equality of all fields. A certificate can always be packed
this way because it is finite. The beta encoding of the resulting finite
row list exists by the same Chinese remainder theorem argument as baseline.
For fixed B,C,H each query is unique because remainder modulo 1+(i+1)C is
unique. Earlier-index restrictions remain. Thus the soundness/completeness
argument for theorem certificates is unchanged by packing and CAT rows.

3. Shorter diagonal numeral
The NUM judgment now recognizes a syntactically canonical arithmetic term
T(n) containing the variable va (and no other variable). For n<8, T(n)=S^n0.
For n=8m+r, m>=1 and 0<=r<8, T(n)=S^r(va*T(m)). The eight base cases and
eight recurrence branches are explicit in the generated verifier. A prior
NUM row supplies T(m); a CAT row certifies prefix concatenation. By induction
on certificate indices a NUM row is correct, and conversely the finite radix
expansion gives a certificate. T(n) takes value n when va=8. This is not a
closed numeral by itself, but is bound in the final sentence:
    D(n) = forall va (va=8 -> forall v (v=T(n) -> [formula coded by n])).
The literal prefix is !va>=vassssssssz!v>=v . The goal in F checks its two
concatenations directly, not using a free row-index variable. F has exactly
one free variable v. All occurrences of va in F are bound, so the additional
outer quantifier has no unintended effect on F. Setting f=code(F) and
G=D(f) gives G true in N iff F(f) is true. The generated sentence contains
no named definitions, abbreviations, or free variables.
The outer binding is an ordinary quantifier/equality/implication, not a
special coding exception. Instantiating the outer quantifier at S^8 0
turns T(f) into a closed term of value f. PA proves that closed arithmetic
calculation (no feasible proof-length bound is claimed).

4. Bound-variable reuse
Alpha-renaming uses the shortest unused name for each active quantifier,
reserving v. It parses the entire prefix formula and tracks scope. An
independent binding-insensitive (de Bruijn) fingerprint matched the original
and renamed F; verify.py provides the independent parser. This is performed
before calculating f and therefore does not change the intended diagonal
construction. The digit mapping remains unchanged.

5. Unprovability conditional on consistency
In N, F(f) says no valid certificate proves D(f); all local judgments and
all earlier-index references have the meanings established above and in
baseline sections 2–3. By certificate soundness and completeness this is
equivalent to PA not proving G. If PA had a proof of G, a finite certificate
for that proof, the NUM judgment for f, and the diagonal goal would exist.
For those concrete witnesses PA proves the witness checks: numerical
identities, inequalities, and finite bounded enumeration (including the
bounded divisor test inside CAT). Existential witnesses can be exhibited;
the universal check of the finitely many rows is provable by finite case
analysis on the fixed length. Thus PA proves the negation of F at the
closed arithmetic term of value f. G, universal instantiation and the
closed arithmetic equalities conversely yield F at that term. Contradiction.
So if PA is consistent G is unprovable, and G is true in N. No assertion
that PA cannot prove not-G under consistency alone is needed or made.

6. Review status and measurements
Baseline independent structural verifier was rerun and passed. Source
review examined grammar, Hilbert axioms and rules, induction, NF/SUB,
concatenation, CRT packing, diagonalization and closed witness verification.
No concrete defect was found in that review; not a formal verification or
independent expert review. The new construction was checked in the same way.
In particular, the verifier does not prove that each emitted subformula
faithfully implements the intended rule. Reviewers should check that claim.
The digit count is not a proven lower bound or globally optimal result.
See AUDIT.txt for a checklist and optimization measurements.
