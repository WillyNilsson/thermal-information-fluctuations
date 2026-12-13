# Formal verification commands and provenance

## Reproduce the complete check

From the repository root:

```bash
cd formal
bash run_formal_checks.sh
```

The checked-in `lean-toolchain`, `lakefile.toml`, and `lake-manifest.json`
select Lean 4.33.1 and Mathlib revision
`0df444a360eaa60ab8c11dca51a86af692955474`. The script retrieves the required
locked dependency cache, then executes these proof gates:

```bash
lake build
lake env lean -DwarningAsError=true Audit.lean
python3 evidence.py audit ../verification/lean-audit.txt
lake env leanchecker --fresh FluctuationExtensions
```

The script captures actual output and exit codes and creates
`formal-receipt.json`. A failed gate stops the run. The receipt includes the
exact source hashes, compiled-module hashes, dependency revision, and log
hashes. The audit validator reads its expected endpoints from `Audit.lean`
and rejects missing or additional entries and unapproved axioms.

## Provenance of the recorded publication check

The successful source-project `lake build` was already complete when this
focused project was staged. The eight proof and configuration files were
compared byte for byte with that source project; their matching SHA-256
hashes appear in `staged-source-match.json`. The original successful build
output is preserved in `lean-build.txt`. The compiled artifacts were reused
through an ignored local cache link, without a second broad build.

A new strict compiled audit was run on the staged `Audit.lean`, and a new
fresh kernel replay was invoked for the staged root module and its imports.
Those two checks used the pinned executables directly with the dependency
search paths from the completed Lake environment. The `lake env` commands
above are their portable equivalents. Their execution receipts record their
actual outcomes and durations.

The root module imports `Scalar`, `Tails`, and `ClassicalInteraction`, so the
fresh replay includes the new actual-table and normalized-Gibbs proofs.
`leanchecker --fresh` reconstructs the imported declarations in an empty
environment using the same Lean kernel. It is not an independently
implemented verifier. An empty checker log is normal; the corresponding
exit-code receipt distinguishes successful completion from a running or
failed check.

Thirteen endpoints are audited: five finite scalar/tail results and eight
actual-table/Gibbs results. The only approved recursive axioms are
`propext`, `Classical.choice`, and `Quot.sound`. The quantum interaction
theorems, canonical BMV transfer, sharpness limits, and infinite-system
extensions remain written results, as explained in `formal/FORMAL_SCOPE.md`.

Local caches are excluded from the project. Compiled-object hashes identify
the artifacts actually checked on the recorded platform; matching those
binary hashes is not required across operating systems.
