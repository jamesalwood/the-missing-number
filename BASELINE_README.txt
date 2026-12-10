A LITERAL SELF-REFERENTIAL GODEL NUMBER FOR PEANO ARITHMETIC
Construction and verification notes

1. Language and coding

Use prefix notation for first-order PA with the following eleven tokens:
  token  digit  meaning
    !      0    universal quantifier (followed by a variable and formula)
    ~      1    negation
    >      2    implication
    =      3    equality
    s      4    successor
    z      5    zero
    +      6    addition
    *      7    multiplication
    v      8    variable marker
    a      9    variable-name suffix digit
    b      A    variable-name suffix digit
A variable is v followed by any finite string of a and b, including the empty
string. Read the maximal suffix. No expression starts with a or b. The grammar
is unambiguous. All other logical connectives are expanded. The hexadecimal
code of a token string is a leading 1 followed by its token digits. The initial
1 is a sentinel, not a language token. This is an injective, uniformly
computable coding, with a computable inverse on its range. For example, =zz
(0=0) is hexadecimal 1355, decimal 4949.

Canonical numeral term N(n): N(0)=z; N(1)=sz; for m>=1,
N(2m)=*ssz N(m) and N(2m+1)=s*ssz N(m). Spaces here are for readability.
These ordinary PA terms have the indicated natural-number values.

2. Hilbert proof calculus

Metavariables A,B,C denote formulas, t,u terms, x a variable. Instances must be
well formed. A[t/x] denotes ordinary substitution, with t free for x.
The logical axioms, in standard notation, are:
  A -> (B -> A)
  (A -> (B -> C)) -> ((A -> B) -> (A -> C))
  (~A -> ~B) -> (B -> A)
  (forall x A) -> A[t/x]
  (forall x (A -> B)) -> (A -> forall x B), x not free in A
  t = t
  t = u -> (A[t/x] -> A[u/x])
The two inference rules are modus ponens and universal generalization. There
are no undischarged assumptions. The six arithmetic axioms use v and va as
their two variables:
  ~ (Sx = 0)
  Sx = Sy -> x = y
  x + 0 = x
  x + Sy = S(x + y)
  x * 0 = 0
  x * Sy = (x * y) + x
Full induction for each formula A and variable x (other parameters allowed):
  A[0/x] -> ((forall x (A -> A[Sx/x])) -> forall x A).
Open axioms can be universally generalized; this is the standard first-order
PA theory. Substitution of arbitrary terms into the basic axioms follows by
generalization and universal instantiation. All theorem rows require a prior
formation judgment for their formula.

3. Arithmetic verification of certificates

A certificate is a finite sequence of five-field rows, whose first field is a
tag. The next four fields carry the following data (unused fields are zero):
  1  VAR(v): v is a variable code
  2  TERM(t): t is a well-formed term code
  3  FORM(A): A is a well-formed formula code
  4  NF(v,A): v is not free in expression A (term or formula)
  5  SUB(v,t,A,B): substitution of t for v in A gives B, free for v
  6  NUM(n,t): t is the code of the canonical numeral term N(n)
  7  THM(A): A is the code of a PA theorem
All premises of a row must occur at strictly smaller row indices. The generator
specifies every local rule explicitly in valid(). Formation is by the grammar;
NF and SUB are structural recursions. In a quantifier substitution branch the
binder differs from the substituted variable and does not occur free in the
substituting term; the NF identity branch also handles no free occurrences.
NUM uses the two binary recurrences above. THM uses exactly section 2.
By induction on row indices, a valid certificate contains only correct
judgments. Conversely, any well-formed finite expression, correct NF or
capture-free substitution judgment, canonical numeral, or finite Hilbert
proof admits a certificate: append certificates for its premises in order
and then the appropriate conclusion. No special judgment is reserved for G.

To encode the finite sequence of fields, use Goedel's beta function:
  beta(B,C,j) = remainder of B on division by 1+(j+1)*C.
For any finite list, B,C can be chosen to encode it. Indeed choose C larger
than all entries and divisible by every positive integer up to the list
length. The moduli 1+(j+1)*C are then pairwise coprime: a common divisor of
two moduli is coprime to C and divides their index difference, hence is 1.
The Chinese remainder theorem supplies B. Row i occupies fields 5i through
5i+4. The beta relation is written as an existential quotient, equality,
and strict inequality. Every relation is expanded into the eleven tokens.

To concatenate two sentinel codes A and B into D, choose the unique power of
two k with k <= B < 2k and require D+k=A*k+B. This removes the sentinel of B
and appends its payload. Positive powers of two are defined by the condition
that every positive divisor is either 1 or even. Divisors and their cofactors
are bounded by the candidate k. All these conditions use only zero, successor,
addition, multiplication, equality, logical operations and quantifiers.

4. Self-reference

For a code n of a formula with free variable v, let D(n) denote the code of
  !v>=v N(n) [formula whose code is n]
That is, forall v (v=N(n) -> [formula coded by n]). Brackets and spaces are not
tokens. D is implemented by concatenating the codes of the constant prefix,
canonical numeral term, and original formula. This variant of diagonalization
requires no textual substitution into the original formula.

F(v), the fully expanded template in template.pa, says that there do not
exist B,C, a certificate length k and row indices and codes such that:
  (i) every row with index less than k obeys one of the local rules;
  (ii) a NUM row identifies the canonical numeral term for v;
  (iii) concatenation yields D(v);
  (iv) a THM row in the certificate concludes D(v).
This is a first-order PA formula with exactly one free variable, v.

Let f be the code of template.pa. Construct G by concatenating the prefix
!v>=v, the canonical numeral term for f, and the literal template. Thus G is
forall v (v=N(f) -> F(v)). It is closed, and D(f) is exactly its own code g.
The definitions are uniform and do not mention g in the verifier. The decimal
representation of g is integer.txt. Its existence does not depend on a search
for proofs or an assumed oracle for unprovability.

5. Why G is unprovable (conditional on consistency of PA)

In the standard natural numbers, G holds iff F(f) holds, iff there is no valid
certificate with a theorem row for g, iff PA has no proof of G. The middle
equivalences follow from sections 3 and 4.
If PA had a proof of G, that finite proof would yield a concrete certificate
with the specified NUM and THM rows. The certificate can be verified in PA:
for a fixed natural-number witness all finite row checks are provable, using
closed arithmetic equalities/inequalities, the bounded divisor checks for
powers of two, and finite enumeration of the row indices. Each local rule
uses existential witnesses and positive combinations of such checks. PA
proves the true witness instances even when their numerals are enormous;
no efficiency claim is required. PA would therefore prove the negation of
F(N(f)). But from G, PA proves F(N(f)) by universal instantiation, reflexivity
and modus ponens. Hence PA would be inconsistent. If PA is consistent, it
cannot prove G, and G is true in the standard natural numbers.
This is a metamathematical soundness/completeness argument for the certificate
calculus, not a machine-checked formal proof of that argument.

6. Files and reproducibility

  integer.txt  complete decimal integer (one line)
  integer.hex  complete hexadecimal representation (one line)
  sentence.pa  fully expanded elementary PA sentence (one line)
  template.pa  fully expanded F(v) before diagonalization
  construct.py executable generation code (Python 3)
  verify.py    independent structural checks on the generated files
  README.txt   this document
Run python3 construct.py output_directory, then python3 verify.py output_directory.
The generator optionally uses system libgmp for fast, exact base conversion.
Without it, Python's built-in integer conversion is used (potentially slow).
The checker verifies the grammar and free-variable set, the literal
self-reference, token mapping, sizes, decimal checksums and radix conversion
modulo several primes. The generator also checks a full exact decimal/hex
round trip using libgmp. These are computational checks of the construction,
not a proof assistant's verification of the metamathematics.

Final sizes (excluding trailing newline):
  template: 129180 tokens; code bit length 516721
  sentence: 2424209 tokens; code bit length 9696837
  hex: 2424210 digits (including sentinel)
  decimal: 2919039 digits
SHA-256 of ASCII decimal digits only (without final newline):
  57575313a4e56c3cc857c86d510f1d5782ca8f327d7055bb4952c5e91fe1cb55
The result uses a compact four-bit-per-token encoding and efficient binary
numeral terms, but does not claim global minimality of the code, verifier or
sentence. Other valid numbering systems will give other integers.
