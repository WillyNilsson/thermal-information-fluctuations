# Bibliography verification and citation scope

Checked 13 December 2026 against primary papers, publisher records, author institutional records, or arXiv metadata. This note accompanies references.bib. The references file uses only independently verified bibliographic fields; unnecessary issue numbers and uncertain arXiv categories are omitted.

The verification concerns bibliographic identity and the specified mathematical use. It does not certify every result in each paper, priority of the present theorem, or the absence of other relevant literature.

## Citation keys and evidence

| BibTeX key | Primary metadata source | Use in the focused paper and inspection limit |
|---|---|---|
| Stahl2013 | [Published article PDF](https://archive.ymsc.tsinghua.edu.cn/pacm_download/117/6780-11511_2013_Article_104.pdf), [author preprint](https://arxiv.org/abs/1107.4875) | BMV positive measure and spectral support. The published PDF identifies Acta Mathematica 211 (2013), 255–290, DOI 10.1007/s11511-013-0104-z. The archive's separate metadata page incorrectly says 2012; the published PDF governs the year. |
| HansenPedersen2003 | [Primary arXiv record](https://arxiv.org/abs/math/0204049) and [full paper](https://arxiv.org/pdf/math/0204049) | Operator Jensen, including compression. Journal, pages, year, and DOI are recorded on arXiv. |
| WolfEtAl2008 | [Primary arXiv record](https://arxiv.org/abs/0704.3906) and [full text](https://arxiv.org/html/0704.3906v2) | The thermal mean-MI area estimate, equation (3), derived from free-energy minimization. This controls the mean, not the information variance/mean ratio. A spurious current date in the regenerated HTML does not change the 2008 published citation. |
| NussbaumSzkola2009 | [Primary arXiv record](https://arxiv.org/abs/quant-ph/0607216) | The spectral-overlap probability construction used for ordinary information moments. Published metadata are Annals of Statistics 37(2), 1040–1057 (2009), DOI 10.1214/08-AOS593. |
| Lieb1973 | [Publisher record](https://www.sciencedirect.com/science/article/pii/000187087390011X) and [author institutional record](https://collaborate.princeton.edu/en/publications/convex-trace-functions-and-the-wigner-yanase-dyson-conjecture/) | Trace-function concavity and historical trace-exponential background. Not needed as a hidden extra lemma if the manuscript gives the explicit SSA/DPI proof of the conditional reference trace bound. |
| LiebRuskai1973 | [Author institutional record](https://collaborate.princeton.edu/en/publications/proof-of-the-strong-subadditivity-of-quantum-mechanical-entropy/) | Strong subadditivity. Metadata: Journal of Mathematical Physics 14(12), 1938–1941 (1973), DOI 10.1063/1.1666274. |
| Lindblad1975 | [Publisher record](https://link.springer.com/article/10.1007/BF01609396) | Relative-entropy data processing under trace-preserving completely positive maps. The primary abstract states this result and identifies its dependence on strong subadditivity. Metadata: Communications in Mathematical Physics 40, 147–151 (1975), DOI 10.1007/BF01609396. |
| LambertSorensen2023 | [Publisher record](https://iopscience.iop.org/article/10.1088/1367-2630/aceb14), [full author preprint](https://arxiv.org/pdf/2302.13515) | Ordinary/canonical covariance and the explicit qubit suppression factor in Appendix B.1. DOI 10.1088/1367-2630/aceb14. This is a review with explicit calculations, not a priority claim for the covariance itself. |
| FrerotRoscilde2016 | [Publisher record](https://journals.aps.org/prb/abstract/10.1103/PhysRevB.94.075121) | Established interpretation of ordinary variance minus the susceptibility contribution as quantum variance. The primary abstract was inspected; the full article was not needed for the exact canonical formulas, which were checked in Lambert–Sørensen. |
| RamakrishnanTomamichelBerta2023 | [Primary arXiv record](https://arxiv.org/abs/2112.07167), [full paper](https://arxiv.org/pdf/2112.07167) | Lemma IV.2 gives pure-state MI variance \(V(A:C)=4V(A)\); Lemma B.6 states an absolute finite-dimensional bound. Journal DOI verified as 10.1109/TIT.2023.3262145. Their logarithms are base two; convert units before numerical comparison. |
| BertaSeshadreesanWilde2015 | [Primary arXiv record](https://arxiv.org/abs/1403.6102) | Established conditional-information operator and variance; the conditional thread's prior audit identifies equation (2.1) and Appendix E, equation (E.24). Metadata verified here; exact equation locations are inherited from that documented full-text inspection. |
| SasonVerdu2016 | [Primary arXiv record](https://arxiv.org/abs/1508.00335) | Functional domination of divergences and optimal constants under bounded relative information. Directly relevant to the scalar comparison method. The note should not claim a new general functional-domination principle. |
| VanErvenEtAl2015 | [Journal record](https://www.jmlr.org/papers/v16/vanerven15a.html), [journal PDF](https://www.jmlr.org/papers/volume16/vanerven15a/vanerven15a.pdf) | Central-condition/Bernstein comparisons for bounded variables. The conditional thread's prior audit identifies the kernel and Lemma 5.6. Metadata verified here; do not identify their precise statement with our actual-marginal interaction theorem. |
| ScandiEtAl2020 | [Primary arXiv record](https://arxiv.org/abs/1911.04306) | Established coherent/noncoherent corrections to work fluctuation statistics. The primary abstract and publication metadata were inspected. No exact equivalence with the present equilibrium information theorem is asserted. |
| KamtaStarace2002 | [Author institutional record](https://digitalcommons.unl.edu/physicsstarace/83/) | Related two-qubit anisotropic spin/strong-field thermal-entanglement mechanism. Only the abstract was inspected. Do not claim from it that the exact Hamiltonian or variance ratio in the present paper was already calculated there. |
| ReyBellet2026 | [Primary indexed arXiv record](https://arxiv.org/abs/2611.12738) | Closely related BMV classicalization and canonical-variance toolbox for quantum robustness. Treat as a November 2026 preprint. The primary indexed abstract was retrieved; direct full-paper retrieval failed in this audit. The main theory's prior-art note documents its separate full-text review. No unverified journal or subject-category field is included. |

## Conditional reference mass: explicit proof and appropriate citations

The focused manuscript can cite LiebRuskai1973 and Lindblad1975 beside the following self-contained reduction.

Let
\[
L=\log\rho_{AB}+\log\rho_{BC}-\log\rho_B,\quad
z=\operatorname{Tr}e^L,\quad
\omega=e^L/z.
\]
Direct expansion gives
\[
\log z
=-I(A:C\mid B)_\omega
-D(\omega_{AB}\Vert\rho_{AB})
-D(\omega_{BC}\Vert\rho_{BC})
+D(\omega_B\Vert\rho_B).
\]
Strong subadditivity makes the first term nonpositive. Partial-trace data processing gives
\(D(\omega_{AB}\Vert\rho_{AB})\ge D(\omega_B\Vert\rho_B)\).
Nonnegativity of the remaining relative entropy then yields \(\log z\le0\), hence \(z\le1\). Faithfulness makes all displayed logarithms and relative entropies finite. This proof uses actual compatible marginals of the same reference state.

The identity and deduction above were independently checked during bibliography preparation. The historical Lieb trace-exponential result remains relevant context, but no opaque three-exponential inequality needs to be assumed by the reader.

## Priority-review boundary

The central theorem is a proposed sharp interaction specialization obtained by combining established operator Jensen and BMV tools with actual-marginal structure and a compatible sharpness family. A targeted search did not establish the theorem's priority. In particular:

- The information variance and its conditional version are established quantities.
- The scalar exponential-remainder comparison belongs to established central-condition/functional-domination methods.
- The canonical covariance, its coherence deficit, and its physical interpretation are established.
- The pure-state low-Schmidt-weight variance-ratio mechanism follows from an existing explicit identity.
- Strong-field thermal entanglement in two-qubit models is established.
- A mean-MI thermal area law is not a variance-to-mean theorem.

Before a novelty claim, a human review should compare the exact marginal logarithm bound, finite-contrast canonical information inequalities, Hamiltonians of mean force, and quantum robustness results. The focused paper should presently state complete proofs and sharpness, with priority unestablished.

## Files and ownership

CANONICAL_INTERACTION_BOUND.md, RESEARCH_INTERFACE.md, and interface_snapshot.json in this directory are byte-for-byte copies of the completed coordination notes. STAGING_PROVENANCE.json records their source locations and SHA-256 values. No source in another thread was edited, and no remote action was performed.
