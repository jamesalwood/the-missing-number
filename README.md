# The Missing Number

## New: I Gave a Computer an Arithmetic Puzzle. It Found Gödel.

Could an AI independently discover the Gödelian structure hidden within a purely numerical puzzle?

Presented with three starting integers, arithmetic rules, and a 549,273-digit target integer, with web search disabled and no mention of Gödel or Peano Arithmetic, Claude reconstructed the underlying formal system, identified the diagonal construction, and developed a conditional argument for the target's unreachability.

The experiment raises interesting questions about mathematical insight, artificial intelligence, and the philosophical implications of Gödel's incompleteness theorems.

- [Read the published essay: I Gave a Computer an Arithmetic Puzzle. It Found Gödel](https://themissingnumber.substack.com/p/i-gave-a-computer-an-arithmetic-puzzle)
- [Read the experiment and methodology](CLAUDE_EXPERIMENT.md)
- [Download the experimental materials and verification scripts](claude-experiment.zip)

The construction remains open to independent mathematical verification.

---

## The Original Challenge

**An open mathematical experiment inspired by Gödel and Penrose.**

Can we calculate, in decimal, a natural number encoding a sentence of full first-order Peano Arithmetic (PA) that asserts its own unprovability? How small can we make it under a fixed, uniform coding?

## The story behind the challenge

Fifty years after first encountering Gödel's proof at the age of sixteen, I returned to it with a question inspired by Roger Penrose's *The Emperor's New Mind*.

Read the introductory essay on Substack:

[A Fifty-Year Encounter with Gödel's Proof](https://themissingnumber.substack.com/p/a-fifty-year-encounter-with-godels)

## The Terminal-Digits Puzzle

Three starting integers, a collection of elementary arithmetic operations, and a particular 549,273-digit target integer.

Can any finite succession of the permitted operations produce an integer ending in the digits of the target?

The problem can be investigated without any knowledge of mathematical logic or Gödel's incompleteness theorem.

Read the accompanying essay, which explores the comparison with prime numbers and the distinction between a numerical fact and the mathematical reasoning required to establish it.

[Can You Make a Number End in These Digits?](https://themissingnumber.substack.com/p/can-you-make-a-number-end-in-these)



- [The numerical puzzle and complete rules](NUMBER_PUZZLE.md)
- [Python implementation](number_puzzle.py)
- [The complete target integer](integer.txt)
- [Mathematical explanation (spoiler!)](PUZZLE_EXPLANATION.md)

Readers are encouraged to explore the numerical puzzle before reading its mathematical explanation. Verification, corrections, simplifications, and alternative constructions are warmly invited.
## Status: provisional candidate, not independently verified

Version 0.2 contains a candidate integer of **549,273 decimal digits**, down from 2,919,039 in an earlier construction. The candidate, code and mathematical arguments are published for scrutiny, not as a certified result or a claim of historical priority. The research question and direction were supplied by the human project initiator; ChatGPT generated substantial parts of the mathematical construction, software, checks and exposition. Independent expert or proof-assistant validation has not yet been obtained.

If the arithmetization and self-reference argument are correct, and PA is consistent, the sentence is true in the standard natural numbers but not provable in PA. Its Gödel number cannot occur as the last formula code of a valid PA proof. The structural verifier does **not** establish this mathematical implication by itself.

## Try it

Python 3.11 or newer is recommended. The generator uses standard-library Python and optionally the system GMP library for faster decimal conversion. It can use Python's integer conversion without GMP, which may be slower. Use a clean directory and inspect the code before running it.

```sh
python3 verify.py .
python3 construct.py regenerated
python3 verify.py regenerated
```

The first command checks the supplied candidate; the other two regenerate and check it. Use normal Python mode (not `-O`, which disables assertions).

The SHA-256 fingerprint of the decimal digits, excluding the newline, is:

`21bde3c07b1a1e5048aff9ab95dde6da2f5d653db2cc5ca4d56554b6ad9a1199`

## Files

- `integer.txt`: complete decimal integer.
- `integer.hex`: hexadecimal integer, with a leading sentinel digit.
- `sentence.pa`: elementary PA sentence in prefix syntax.
- `template.pa`: open formula used in the diagonal construction.
- `construct.py`: generating program.
- `verify.py`: structural checker (separate implementation from the generator, not independent human review).
- `README.txt`: mathematical explanation of the current construction.
- `BASELINE_README.txt`: earlier construction and proof-certificate definitions.
- `AUDIT.txt`: prior AI-assisted audit and optimization results.
- `CHALLENGE.md`: proposed rules and requests for reviewers.
- `experiments/`: intermediate optimization experiments.

## Participate

Report errors, gaps in the mathematical argument, reproducibility problems, or smaller constructions through the repository's Issues. A counterexample is a valuable contribution. Please distinguish checking the digits from verifying the interpretation of the arithmetic formula.

See [CHALLENGE.md](CHALLENGE.md) for the proposed benchmark. This is an invitation to investigate an established theorem constructively, not a proposed solution to an open problem in logic.
