# Verification status after completed replay

The complete local Lean library compiled successfully. The new strict audit of all 13 named compiled endpoints passed and reports only the standard axioms propext, Classical.choice and Quot.sound. The staged proof inputs were byte-matched to that build. The numerical diagnostics passed, and the 11-page manuscript was visually reviewed.

A new fresh replay through Lean's kernel completed with exit code zero in 1,451.908 seconds. It reconstructs the current root module and all imports from an empty environment using the same Lean kernel, including the new ClassicalInteraction proofs. This is not an independently implemented verifier. The empty lean-kernel.txt is normal for this successful checker; lean-kernel-execution.json records its actual completion, and formal-receipt.json binds the completed build, 13-endpoint audit, replay, source hashes and compiled objects.

The first hosted run also passed for source commit f294ae828ce7b0d1ec05b3d86dc87593912c655a: GitHub Actions run 49175491998. This receipt update changes documentation and evidence only. Hosted workflow details are recorded separately and do not replace the exact local execution receipts.

The quantum theorems, optimality limits and asymptotic counterexample remain written proofs regardless of the finite classical formal project's replay result. No certXiv certification or independent human review is claimed.
