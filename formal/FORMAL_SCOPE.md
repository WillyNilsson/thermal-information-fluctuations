# Formal verification scope

The focused project pins Lean 4.33.1 and Mathlib revision
`0df444a360eaa60ab8c11dca51a86af692955474`. It imports the scalar comparison,
the spectral-free finite-law tail and third-moment bounds, and the actual
finite classical joint-table and Gibbs interaction theorems.

`Audit.lean` names 13 public endpoints. Their recursive axiom dependencies
are checked against `propext`, `Classical.choice`, and `Quot.sound` only.
`leanchecker --fresh FluctuationExtensions` replays the compiled root module
and its imports from an empty Lean environment, using the same Lean kernel.
It is a fresh replay, not an independently implemented verifier.

The actual-table theorem constructs marginals and conditional likelihoods
from strictly positive entries. It derives the likelihood endpoint and
exponential normalization before invoking the scalar comparison. The Gibbs
corollary constructs and normalizes its distribution and proves the
cancellation of arbitrary local background fields in rectangular log odds.

The new quantum energy-conserving theorem, the canonical interaction theorem
using BMV, counterexample asymptotics, optimality among actual tables, and
countable or continuous extensions are written arguments. They are not
claimed as Lean theorems in this focused project.

## Reproduce

With Python 3, Git, and Elan/Lean available, run:

```bash
cd formal
bash run_formal_checks.sh
```

The script obtains the locked dependencies and cache, compiles the library,
checks every listed axiom audit, and performs the fresh kernel replay. It
records commands, exit codes, exact source and compiled-object hashes,
dependency revision, and evidence-log hashes under `../verification`.
An optional argument selects another verification directory. Dependency
downloads require network access; the subsequent proof checks do not.

The distributed project contains no build cache. Its `.lake` directory is
ignored. Platform-specific compiled-object hashes identify the artifacts
actually replayed; reproducibility of the theorem statements does not require
matching binary hashes across different operating systems.
