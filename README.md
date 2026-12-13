# Sharp interaction bounds for ordinary and canonical information fluctuations

**Research direction: Willy Nilsson, independent researcher. Mathematical development, proofs, Lean formalization, implementation and writing: ChatGPT.**

Read [the paper](paper.pdf) ([LaTeX source](paper.tex), [bibliography](references.bib)). This repository contains the complete written arguments, the finite classical Lean proof, reproducible quantum diagnostics, and evidence with explicit verification scopes.

## Results

![High-precision separable examples: ordinary and canonical variance ratios separate while absolute perturbation norms shrink](figures/ordinary_canonical_separation.png)

The plotted points use an explicit illustrative sequence; the universal existence proof uses a rigorous diagonal selection. Both absolute variances vanish in the theorem.

All logarithms are natural. Define

\[
\kappa(x)=\frac{x^2}{x-1+e^{-x}},\qquad \kappa(0)=2.
\]

For the actual mutual-information operator \(K=\log\rho-\log\rho_A-\log\rho_C\), let \(I=\operatorname{Tr}\rho K\). Ordinary variance is \(\operatorname{Tr}\rho(K-I)^2\); canonical variance is the integral \(\int_0^1\operatorname{Tr}\rho^s(K-I)\rho^{1-s}(K-I)\,ds\).

| Result | Assumptions | Conclusion | Proof status |
|---|---|---|---|
| Classical conditional Gibbs theorem | Finite positive table; local terms arbitrary; conditional interaction width at most \(\delta/\beta\) | \(Q\leq\kappa(2\delta)I\), \(V\leq\kappa(2\delta)I-I^2\) | Actual distribution and marginal theorem in Lean |
| General quantum canonical theorem | Faithful bipartite Gibbs state; arbitrary interaction \(W\) | \(V_{\rm can}\leq\kappa(2\beta\operatorname{osc}W)I-I^2\) | Written proof using established operator Jensen and BMV |
| Ordinary quantum conditional theorem | Faithful state commuting with a faithful product reference; in particular \([H_A+H_B+H_C,W]=0\) | Same sharp coefficient for ordinary conditional-information variance | Written proof using common spectral sectors |
| Optimal coefficient | Growing classical alphabets at each fixed \(\delta>0\) | \(V/I\to\kappa(2\delta)\) | Written exact three-class limit |
| Strong obstruction | Faithful **separable** two-qubit Gibbs states | All fixed-order commutator and fixed-window imaginary-time perturbation norms can vanish while \(V_{\rm ord}/I\to\infty\), \(V_{\rm can}/I\to2\) | Written fixed-parameter expansions and diagonal selection |

The quantum results, optimality limits and asymptotic counterexample are not claimed as Lean-verified. Independent AI analyses reviewed the written arguments. No independent human review or established priority is claimed.

The obstruction concerns ratios of vanishing quantities: all ordinary information moments themselves tend to zero. Its marginals are fixed within each fixed-background perturbation family and vary along the final sequence. It does not show a discontinuity of absolute fluctuations.

## Reproduce

Numerical checks require Python 3.12 and NumPy, SciPy and mpmath. The exact versions used are recorded in [the saved results](verification/thermal-diagnostics.json) and pinned in [certxiv.json](certxiv.json).

~~~bash
python3 -m pip install numpy==2.3.5 scipy==1.17.0 mpmath==1.3.0
python3 diagnostics/verify.py
~~~

The second command prints JSON, runs without network access, and does not write files by default. It checks actual density matrices and marginals, ordinary and canonical moments separately, the interaction inequalities, the explicit separable decomposition, and high-precision examples. The random seeds and numerical tolerances are in the source.

For formal verification, install Elan and use the pinned toolchain and mathlib revision:

~~~bash
bash formal/run_formal_checks.sh
~~~

This fetches the pinned dependency cache, builds the full local library, audits the named compiled declarations, and runs a fresh replay through Lean's kernel. See [formal scope](formal/FORMAL_SCOPE.md). The receipt distinguishes a fresh environment in the same Lean kernel from an independently implemented verifier.

Build the paper with a complete TeX installation:

~~~bash
tectonic paper.tex
~~~

Alternatively use pdflatex, bibtex, and two further pdflatex passes. The committed PDF was produced with Tectonic and visually inspected. The single-file manuscript_source.tex embeds the generated bibliography for venue upload.

The optional figure can be regenerated with matplotlib and the command
~~~bash
python3 diagnostics/plot_results.py
~~~
It reads the saved high-precision results; it is not an additional mathematical test.

## Evidence and coordination

Compilation, the 13-endpoint axiom audit and the new fresh kernel replay all passed. The independent hosted execution of the same proof sources and diagnostics also passed in [GitHub Actions run 49175491998](https://github.com/WillyNilsson/thermal-information-fluctuations/actions/runs/49175491998). See [the completed local receipt](verification/formal-receipt.json) and [release status](verification/RELEASE_STATUS.md) for precise scope and provenance.

- [Machine-readable claims](claims.json) map the paper's conclusions to their verification scope.
- [Formal evidence](verification/) includes the source/version bindings and execution records.
- [Canonical proof note](notes/CANONICAL_INTERACTION_BOUND.md) gives further state-dependent bounds and the exact fixed-coupling two-qubit decomposition.
- [Conservation and obstruction note](notes/ENERGY_CONSERVATION_AND_OBSTRUCTION.md) includes additional Petz-moment consequences and examples.
- [Research interface](notes/RESEARCH_INTERFACE.md) maps the companion threads' notation, assumptions, and inspected proof evidence.
- [Primary-source review](notes/REFERENCES_VERIFICATION.md) records what each citation supports and which comparisons remain limited.

The earlier four-direction extension package is published in [OpenAIAnthropicMathExtensions](https://github.com/WillyNilsson/OpenAIAnthropicMathExtensions/tree/research/fluctuation-extensions-20261213/research/fluctuation-extensions). Its separate network investigation does not establish a permanent seven-site capacity gap. The present thermal manuscript makes no network-capacity claim.

## Publication status

This is the public research release prepared for certXiv submission. It is not a claim that certXiv has published or certified this paper. The intended declared tier is TCB-2 because the paper's general quantum conclusions remain written proofs; the repository additionally supplies the formally checked finite classical component. A future venue receipt belongs to the exact source commit it checks.
