# Educational anchor and bridge

The selected educational anchor is **Jun Suzuki, Yuxiang Yang and Masahito Hayashi, _Quantum state estimation with nuisance parameters_, J. Phys. A: Mathematical and Theoretical 53, 453001 (2020)**. Read [arXiv:1911.02790v3 (29 June 2020)](https://arxiv.org/pdf/1911.02790v3) alongside the [published review](https://doi.org/10.1088/1751-8121/ab8b78). Its [2024 corrigendum](https://doi.org/10.1088/1751-8121/ad2f10), J. Phys. A 57, 129501, corrects the statements of Theorems 5.2 and 5.3. Use the corrected scalar-interest variance formula rather than treating the SLD Fisher information itself as a variance.

Why this source? The central question of this repository is not the thermometer's calibrated sensitivity alone, but how much that sensitivity survives an independently unknown dephasing parameter. The review teaches local unbiasedness with nuisance parameters, classical and quantum score projection, and the precise single-parameter attainable quantum Cramér–Rao bound in this setting. These are the foundations of the project's attainable-measurement argument. It does not prove the project's channel-specific adaptive converse, thermal-contact model, or calibration-resource frontier.

## Targeted reading route

The section and equation numbers below refer to arXiv v3 unless the correction is indicated.

| Source reading | What to understand | Project connection |
|---|---|---|
| §2.1, Eqs. (7), (13), (16) | Scores, Fisher matrices, extraction of information about one parameter while another is unknown, and local unbiasedness in every parameter direction | [The operational estimation model](../science/model.md) |
| §2.3.1 | Orthogonalizing directions in the local statistical model | [The least-favorable nuisance tangent](../science/adaptive-converse.md) |
| §3.1 | The measurement, the quantum statistical model, and the symmetric logarithmic derivative (SLD) giving its local quadratic sensitivity | [Energy-correlated output states](../science/calibration-frontier.md) |
| §4.2, Eqs. (84)–(85) | Remove the component of the interest score lying in the nuisance score space; the remaining squared norm is partial SLD Fisher information | [Scalar estimation and the calibration frontier](../science/calibration-frontier.md) |
| §5.3, with corrected Theorems 5.2 and 5.3 in the corrigendum | At a nominal regular point, a suitably chosen spectral measurement attains the scalar-interest bound, without requiring a joint estimate of all parameters | [The attaining receiver](../science/calibration-frontier.md) |
| §6.1, Eqs. (131)–(134) | In a noisy qubit clock, the unknown rate changes the attainable precision; changing nuisance coordinates can make the local information matrix diagonal without changing the estimand | [Physical meaning and limitations](../science/interpretation.md) |

## Notation translation

The review uses a parameter vector and partitions it into coordinates of interest and nuisance coordinates. Our parameter of interest is the dimensionless inverse temperature $`\theta`$ and the nuisance coordinate is the independent dimensionless pure-dephasing strength $`d`$.

- The review's SLD information matrix becomes the two-by-two matrix of derivatives in $`\theta,d`$. For clarity, use $`M`$ for that matrix in the project, reserving *J* for the independently supplied calibration Fisher information.
- The review's partial SLD Fisher information becomes $`M_{\theta\theta}-M_{\theta d}^{2}/M_{dd}`$ when $`M_{dd}>0`$. The corresponding minimum locally unbiased variance is the reciprocal.
- The review's projected score is $`L_\theta-(M_{\theta d}/M_{dd})L_d`$. On a calibration record, the classical score is another commuting observable. Adding it to the joint score increases only the nuisance information entry.
- The probe in this project is chosen before a fixed contact. In the duration-menu extension the physical rate is shared across contacts and the accumulated strength is proportional to the selected duration. The review's state-level estimation formalism applies to any resulting output family for a fixed strategy, including a labelled mixture of settings. It does not automatically optimize over adaptive channel calls.

## The bridge from state estimation to the channel theorem

Start with the difference between the derivative of the temperature estimate at fixed dephasing and the derivative at fixed temperature. A locally unbiased temperature estimator must respond with derivative one in the first direction and zero in the second. It must therefore respond with derivative one along any tangent $`\theta'=1,\ d'=z`$. This supplies a way to test robustness: a difficult tangent gives a lower bound on estimation variance.

The [model](../science/model.md) specifies the two population-transfer probabilities $`a,b`$, the coherence multiplier $`c`$, the stay probabilities $`A=1-a`$, $`B=1-b`$ and the normalized coherence $`r=c/\sqrt{AB}`$. A displacement along the selected tangent changes $`r`$ by $`r_\theta+zr_d`$. No independent calibration forces the problem to remain estimable even along the tangent holding $`r`$ fixed. This is the physical counterpart of eliminating a nuisance score.

State-level information alone is not enough for an adaptive channel converse. The [channel proof](../science/adaptive-converse.md) constructs a Kraus representation for each tangent. It chooses a Kraus-environment angular gauge so that the derivative of the dilating isometry is orthogonal to the isometry itself. Derivative norm then grows at most additively across contacts, even with coherent memory and feedback. The derivative assigned to the calibration record is accounted for separately. This proof is supplied by the repository, not the educational anchor.

The [attainment argument](../science/calibration-frontier.md) returns to the review's state-level framework. An energy-correlated probe and one protected ancillary qubit produce two classical jump blocks and a two-dimensional no-jump block. The symmetric-logarithmic-derivative metric of these blocks decomposes into population and normalized-coherence information. Independent calibration contributes nuisance-only information; eliminating that coordinate produces the exact frontier. The corrected scalar SLD theorem explains the final spectral measurement (the project derives the required estimator explicitly, including endpoint cases).

## The bridge to duration diversity and coherent-feedback comparison

In a labelled random experiment the SLD information matrix is a probability-weighted sum of the conditional matrices. The nuisance projection in §§4.2 and 5.3 must be applied to that **sum**, not separately to each setting. The [duration-menu result](../science/duration-menu.md) combines this observation with the already-derived channel gauge and a convex upper envelope. At its minimum a mixture of at most two active settings balances their directional slopes, so adaptive quantum controls cannot beat the stated randomized experiment.

Section 3.1 also supplies the needed single-qubit SLD metric. The [classical-feedback comparison](../science/coherent-feedback-gap.md) bounds the increase in that metric on a parameter-dependent input. Its matrix completion uses the affine Bloch map, allowing the probe itself to remain coherent and the controller to keep a classical record. The [contact-time boundary](../science/contact-time.md) is a separate semigroup/subdivision argument and not an estimation theorem imported from the review.

Read the [worked example](TUTORIAL.md), then the [30-milestone map](MILESTONES.md), and refer to the complete scientific pages for proofs and limits. The review's noisy-clock example is a conceptual precedent, not the same physical channel or converse.
