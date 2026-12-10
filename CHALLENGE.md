# The Gödel Number Challenge — provisional rules

## Two tasks

1. **Verify** the existing candidate or identify precisely where it fails.
2. **Optimize**: construct a smaller fully expanded self-referential sentence for PA and calculate its integer.

The first task is at least as valuable as the second. A smaller unverified candidate is not a verified record.

## Fixed-coding benchmark

Use full classical first-order Peano Arithmetic, with the elementary alphabet `!~>=sz+*vab` (universal quantification, negation, implication, equality, successor, zero, addition, multiplication, variable marker, and two variable-name suffixes). Use the prefix grammar and maximal variable suffix convention in the supplied documentation. Map these characters to hexadecimal digits `0123456789a` in order and prepend hexadecimal `1`. The resulting positive integer must be supplied in decimal. Measure its decimal digit count, excluding whitespace. Do not abbreviate proof predicates or add new primitive language symbols.

Provide a standard arithmetic representation of PA proof checking and a mathematical argument showing that the final sentence is PA-provably equivalent to its own unprovability for that representation, or establish the corresponding standard-model equivalence and witness-provability properties sufficient for the direct diagonal argument. Document which proof calculus and proof predicate are used; their correctness and connection to PA must be justified. Assume PA consistency for the unprovability result; do not assume the truth of the very candidate being tested.

Provide the complete formula, decoding conventions, source code, decimal integer, checksums, mathematical justification and any dependencies. Explain whether a result has been independently verified. No target-specific reassignment of formula numbers.

An open-coding category may be added separately once uniform coding restrictions and fair comparison criteria have been agreed. No global optimality or record claim is made for version 0.2.

## Review priorities

- Does the certificate calculus correctly recognize terms, formulas, substitution, axiom instances (including induction) and inference rules?
- Are the arithmetic local checks sound and complete for their intended judgments? Are earlier-row restrictions sufficient?
- Does the packed row and beta encoding represent exactly the needed finite certificates?
- Does the diagonal construction refer to the precise sentence supplied?
- If a PA proof of the target existed, could PA establish the required concrete certificate checks and thereby derive a contradiction?
- Can someone reproduce the integer and improve on the encoding of the proof machinery?

The separate structural checker verifies syntax, variable binding, the embedded numeral, encoding, digest and modular conversions. These are not a substitute for checking the mathematical claims.
