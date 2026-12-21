# Project understanding map: 30 milestones

This is a common understanding map for Coherence-Calibration-Thermometry, independent of any particular learner. It has **12 background/preliminaries** and **18 narrative/innovation** milestones. The background integrates quantum channels with the scalar-interest statistical problem; the narrative connects the nuisance tangent, adaptive converse, attaining probe and calibration-budget consequence. The extra narrative milestones allow the reader to learn each half of the equality proof before bringing them together.

The single educational anchor is the Suzuki–Yang–Hayashi review. The [anchor bridge](ANCHOR.md) specifies the verified version, corrigendum, reading sections, notation translation and new project-specific steps. The [worked example](TUTORIAL.md) offers a concrete preview. The [scientific account](../science/README.md) remains authoritative for exact statements and proofs.

| Phase | Milestone range | Story role |
|---|---|---|
| Background | [M01](#m01-the-thermometer-as-a-channel)–[M04](#m04-fresh-contacts-memory-and-counted-resources) | Physical channel, noise and resource contract |
| Background | [M05](#m05-scores-and-fisher-information)–[M10](#m10-attaining-scalar-precision-at-a-nominal-point) | Local estimation and quantum information geometry |
| Background | [M11](#m11-kraus-representations-and-dilation)–[M12](#m12-the-complete-operational-estimation-problem) | Dilation and complete comparison task |
| Narrative | [M13](#m13-a-robust-population-benchmark)–[M19](#m19-the-no-calibration-theorem) | Robust population benchmark and universal no-calibration theorem |
| Narrative | [M20](#m20-independent-calibration-makes-the-tangent-costly)–[M22](#m22-the-exact-scalar-frontier-as-a-converse) | Priced calibration and exact converse |
| Narrative | [M23](#m23-energy-correlated-probe-construction)–[M27](#m27-endpoints-singularities-and-equality) | Constructive equality and endpoint handling |
| Narrative | [M28](#m28-the-calibration-budget-scaling-law)–[M30](#m30-scientific-synthesis-and-boundaries) | Resource scaling, matched comparison and synthesis |

## Background and preliminaries

### M01 The thermometer as a channel

**Central question.** What is supplied to one thermal contact, and what is unknown?

**Understanding target.** Understand the probe as a qubit whose input state may be chosen and whose output is measured after one fixed-duration Markovian contact. Identify inverse temperature as the target, fixed gap and relaxation coupling as supplied, and pure dephasing as a separate parameter.

**Prerequisites and story role.** None within this map.

**Conceptual connection.** Distinguish this task from estimating temperature on a supplied equilibrium state; the probe input can affect the information acquired.

**Canonical sources.** [Model and assumptions](../science/model.md); [Anchor reading](ANCHOR.md), §2.1.

### M02 Population relaxation in the energy basis

**Central question.** How do the two energy levels register a thermal contact?

**Understanding target.** Interpret the excitation probability a and the relaxation probability b as the two binary conditional laws of the channel; identify the complementary stay probabilities A and B.

**Prerequisites and story role.** [M01](#m01-the-thermometer-as-a-channel).

**Conceptual connection.** Relate a and b to the thermal equilibrium excited population and the relaxation factor; neither law involves pure dephasing.

**Canonical sources.** [Model and assumptions](../science/model.md).

### M03 Coherence and independent dephasing

**Central question.** What can happen to an off-diagonal density-matrix entry while energy populations stay unchanged?

**Understanding target.** Interpret c as the real coherence multiplier and d as independently adjustable extra pure dephasing. Distinguish knowledge of the relaxation law from knowledge of d.

**Prerequisites and story role.** [M01](#m01-the-thermometer-as-a-channel), [M02](#m02-population-relaxation-in-the-energy-basis).

**Conceptual connection.** The same true channel can be known exactly in one model and partially unknown in another; separate physical noise strength from its epistemic status.

**Canonical sources.** [Model and assumptions](../science/model.md); [Physical interpretation and scope](../science/interpretation.md); [Anchor reading](ANCHOR.md), §6.1.

### M04 Fresh contacts, memory and counted resources

**Central question.** What makes a multi-contact strategy admissible?

**Understanding target.** Specify N fixed-duration uses with fresh inaccessible environments, arbitrary parameter-independent controls, instrument records and protected ancillas. Explain what an independent nuisance-only calibration record contributes and why every outcome is retained.

**Prerequisites and story role.** [M01](#m01-the-thermometer-as-a-channel), [M03](#m03-coherence-and-independent-dephasing).

**Conceptual connection.** Distinguish a coherent adaptive circuit between contacts from modifying the duration or accessing the bath, and distinguish supplied calibration FI from the information produced by thermal contacts.

**Canonical sources.** [Model and assumptions](../science/model.md).

### M05 Scores and Fisher information

**Central question.** How is a small parameter displacement represented statistically?

**Understanding target.** Define the score as the derivative of log probability, identify its zero nominal mean, and interpret FI as its second moment; see matrix FI as the Gram matrix of scores for different coordinates.

**Prerequisites and story role.** [M01](#m01-the-thermometer-as-a-channel), [M02](#m02-population-relaxation-in-the-energy-basis).

**Conceptual connection.** A direction in parameter space produces a linear combination of scores, and independence lets information add.

**Canonical sources.** [Model and assumptions](../science/model.md); [Exact frontier and attaining receiver](../science/calibration-frontier.md); [Anchor reading](ANCHOR.md), §2.1, Eq. (7).

### M06 Information from a binary energy readout

**Central question.** How much temperature information does a single energy outcome contain?

**Understanding target.** Derive the information p_theta squared divided by p(1-p) for a Bernoulli probability p and apply it to a and b.

**Prerequisites and story role.** [M02](#m02-population-relaxation-in-the-energy-basis), [M05](#m05-scores-and-fisher-information).

**Conceptual connection.** Connect the physical temperature dependence of energy transitions to the feasible population-only experiment.

**Canonical sources.** [Model and assumptions](../science/model.md); [Exact frontier and attaining receiver](../science/calibration-frontier.md); [Anchor reading](ANCHOR.md), §2.1.

### M07 Local unbiasedness for the parameter of interest

**Central question.** What does it mean to estimate temperature robustly against an unknown d?

**Understanding target.** At the nominated point, require correct mean, unit derivative of the estimator mean in theta and zero derivative in d; understand this condition's restriction to a first-order neighborhood.

**Prerequisites and story role.** [M03](#m03-coherence-and-independent-dephasing), [M05](#m05-scores-and-fisher-information).

**Conceptual connection.** Every smooth curve through the point with theta'=1 then induces the same required derivative for the estimator, regardless of d'.

**Canonical sources.** [Model and assumptions](../science/model.md); [Universal adaptive converse](../science/adaptive-converse.md); [Anchor reading](ANCHOR.md), §2.1, Eq. (16).

### M08 Eliminating a nuisance score

**Central question.** Why is a diagonal Fisher entry not generally the actual precision?

**Understanding target.** Explain the Schur complement as the squared norm of the interest score orthogonal to the nuisance score; equivalently minimize a directional quadratic with coefficient of the interest direction fixed to one.

**Prerequisites and story role.** [M05](#m05-scores-and-fisher-information), [M07](#m07-local-unbiasedness-for-the-parameter-of-interest).

**Conceptual connection.** The nuisance score can mimic part of the target signal. A calibration score can stop the mimicry by increasing nuisance information.

**Canonical sources.** [Exact frontier and attaining receiver](../science/calibration-frontier.md); [Anchor reading](ANCHOR.md), §2.1, Eq. (13); §2.3.1.

### M09 The quantum score and its metric

**Central question.** How can local changes in quantum states be assigned a Fisher matrix?

**Understanding target.** Define the symmetric logarithmic derivative equation and its real symmetric information metric. Connect the quantum score to ordinary scores for diagonal probability states.

**Prerequisites and story role.** [M05](#m05-scores-and-fisher-information), [M08](#m08-eliminating-a-nuisance-score).

**Conceptual connection.** A quantum statistical metric generalizes the Bernoulli calculation while preserving the geometry of nuisance-score projection.

**Canonical sources.** [Exact frontier and attaining receiver](../science/calibration-frontier.md); [Anchor reading](ANCHOR.md), §3.1; §4.2.

### M10 Attaining scalar precision at a nominal point

**Central question.** Why can the scalar-interest SLD prescription be attained without a joint optimal estimate of all coordinates?

**Understanding target.** Understand the spectral measurement of an appropriately normalized efficient SLD as a local unbiased observable, with variance equal to the inverse partial SLD information at a regular point.

**Prerequisites and story role.** [M07](#m07-local-unbiasedness-for-the-parameter-of-interest), [M08](#m08-eliminating-a-nuisance-score), [M09](#m09-the-quantum-score-and-its-metric).

**Conceptual connection.** Use the corrected scalar theorem rather than treating a Fisher information as variance. A measurement may depend on the nominal point without being a globally optimal fixed measurement.

**Canonical sources.** [Exact frontier and attaining receiver](../science/calibration-frontier.md); [Anchor reading](ANCHOR.md), §5.3; 2024 corrigendum, Thms. 5.2–5.3.

### M11 Kraus representations and dilation

**Central question.** How can a channel be represented without making its environment accessible to the experiment?

**Understanding target.** Understand a channel as a sum of Kraus terms or an isometric dilation followed by tracing the environment. Recognize freedom to rotate the environment basis without changing the channel.

**Prerequisites and story role.** [M01](#m01-the-thermometer-as-a-channel), [M03](#m03-coherence-and-independent-dephasing), [M09](#m09-the-quantum-score-and-its-metric).

**Conceptual connection.** A purification can upper-bound information even though the extra environment output is not a supplied resource.

**Canonical sources.** [Universal adaptive converse](../science/adaptive-converse.md).

### M12 The complete operational estimation problem

**Central question.** What comparison must a proposed thermometric advantage survive?

**Understanding target.** Connect the known contact, two unknown coordinates, the local interest variance, N counted calls, calibration FI J, and arbitrary permitted controls into one precise optimization.

**Prerequisites and story role.** [M04](#m04-fresh-contacts-memory-and-counted-resources), [M06](#m06-information-from-a-binary-energy-readout), [M07](#m07-local-unbiasedness-for-the-parameter-of-interest), [M08](#m08-eliminating-a-nuisance-score), [M10](#m10-attaining-scalar-precision-at-a-nominal-point), [M11](#m11-kraus-representations-and-dilation).

**Conceptual connection.** Separate finding a candidate attaining state from establishing a bound over all coherent and adaptive strategies. This is the transition from foundations to the new channel theorem.

**Canonical sources.** [Model and assumptions](../science/model.md); [Scientific reading route](../science/README.md); [Universal adaptive converse](../science/adaptive-converse.md); [Exact frontier and attaining receiver](../science/calibration-frontier.md).

## Narrative and innovation

### M13 A robust population benchmark

**Central question.** Which simple experiment always works even if pure dephasing is unknown?

**Understanding target.** Use the two Bernoulli sensitivities F0 and F1 to choose the better energy eigenstate input and energy readout. Establish its information per contact and explain why every run is useful.

**Prerequisites and story role.** [M02](#m02-population-relaxation-in-the-energy-basis), [M06](#m06-information-from-a-binary-energy-readout), [M07](#m07-local-unbiasedness-for-the-parameter-of-interest), [M12](#m12-the-complete-operational-estimation-problem).

**Conceptual connection.** An achievable fixed-input benchmark gives a lower bound on the optimum; it is not yet a converse.

**Canonical sources.** [Model and assumptions](../science/model.md); [Exact frontier and attaining receiver](../science/calibration-frontier.md).

### M14 Normalized coherence separates signal components

**Central question.** Why use r=c divided by the square root of AB instead of the raw coherence multiplier c?

**Understanding target.** Recognize r as the dimensionless overlap of stay-branch environmental unit vectors. For interior channels its magnitude is below one, and independent dephasing changes r.

**Prerequisites and story role.** [M02](#m02-population-relaxation-in-the-energy-basis), [M03](#m03-coherence-and-independent-dephasing), [M11](#m11-kraus-representations-and-dilation), [M13](#m13-a-robust-population-benchmark).

**Conceptual connection.** Population-dependent survival scaling is separated from coherence proper, enabling a tangent that changes transition probabilities while holding normalized overlap fixed.

**Canonical sources.** [Model and assumptions](../science/model.md); [Universal adaptive converse](../science/adaptive-converse.md).

### M15 The coherence-preserving nuisance tangent

**Central question.** Can temperature change while normalized coherence stays locally fixed?

**Understanding target.** Differentiate r along a curve with theta'=1 and d'=z; select z=-r_theta/r_d if r_d is nonzero.

**Prerequisites and story role.** [M07](#m07-local-unbiasedness-for-the-parameter-of-interest), [M08](#m08-eliminating-a-nuisance-score), [M14](#m14-normalized-coherence-separates-signal-components).

**Conceptual connection.** This derivative choice is a proof direction, not a requirement to physically change the bath or the nuisance during the experiment. The estimator must be sensitive on that direction.

**Canonical sources.** [Universal adaptive converse](../science/adaptive-converse.md); [Anchor reading](ANCHOR.md), §2.3.1; §4.2.

### M16 Four Kraus operators for the contact

**Central question.** How can the population laws and normalized coherence be represented together?

**Understanding target.** Use two no-jump diagonal operators with real two-vector weights for the stays, and two raising/lowering operators for the flips. Their environment-vector overlap reproduces r.

**Prerequisites and story role.** [M11](#m11-kraus-representations-and-dilation), [M14](#m14-normalized-coherence-separates-signal-components), [M15](#m15-the-coherence-preserving-nuisance-tangent).

**Conceptual connection.** An angular representation of that overlap creates one free common-angle derivative that changes the dilation, not the observable channel.

**Canonical sources.** [Universal adaptive converse](../science/adaptive-converse.md).

### M17 The orthogonal derivative gauge

**Central question.** What makes the dilation derivative useful for an adaptive converse?

**Understanding target.** Choose the Kraus-angle derivatives so the correct r derivative is maintained. Understand the cancellation of stay and jump probability derivatives in the isometry-overlap condition, and obtain the remaining diagonal derivative-norm contributions.

**Prerequisites and story role.** [M15](#m15-the-coherence-preserving-nuisance-tangent), [M16](#m16-four-kraus-operators-for-the-contact).

**Conceptual connection.** The vanishing isometry-derivative cross term is stronger than a bound on one chosen output state; it controls arbitrary input dependence from earlier contacts.

**Canonical sources.** [Universal adaptive converse](../science/adaptive-converse.md).

### M18 A bound for the entire adaptive circuit

**Central question.** Why does storing quantum memory between contacts not evade the tangent argument?

**Understanding target.** Dilate parameter-independent controls and keep the channel environments formally; use the vanishing cross term to upper-bound the increase of derivative norm by the maximal diagonal contribution on each counted contact.

**Prerequisites and story role.** [M04](#m04-fresh-contacts-memory-and-counted-resources), [M10](#m10-attaining-scalar-precision-at-a-nominal-point), [M11](#m11-kraus-representations-and-dilation), [M17](#m17-the-orthogonal-derivative-gauge).

**Conceptual connection.** Induction over N contacts and discarding inaccessible environments bound the observable Fisher information of every permitted adaptive protocol.

**Canonical sources.** [Universal adaptive converse](../science/adaptive-converse.md).

### M19 The no-calibration theorem

**Central question.** Can coherent or adaptive strategies beat the better energy experiment when d is independently unknown?

**Understanding target.** Evaluate the adaptive bound along the coherence-preserving tangent with the optimal gauge. It is N times the larger population information, which the fixed energy experiment already attains.

**Prerequisites and story role.** [M13](#m13-a-robust-population-benchmark), [M15](#m15-the-coherence-preserving-nuisance-tangent), [M18](#m18-a-bound-for-the-entire-adaptive-circuit).

**Conceptual connection.** The bound and feasible strategy meet; the absence of coherent advantage is not inferred by merely comparing two particular protocols.

**Canonical sources.** [Universal adaptive converse](../science/adaptive-converse.md); [Exact frontier and attaining receiver](../science/calibration-frontier.md); [Physical interpretation and scope](../science/interpretation.md).

### M20 Independent calibration makes the tangent costly

**Central question.** What changes when nuisance-only calibration is supplied?

**Understanding target.** Add J times the square of the nuisance tangent derivative to the information bound, with J the classical calibration FI. Explain why this addition remains valid when controls are conditioned on the calibration record.

**Prerequisites and story role.** [M04](#m04-fresh-contacts-memory-and-counted-resources), [M05](#m05-scores-and-fisher-information), [M15](#m15-the-coherence-preserving-nuisance-tangent), [M18](#m18-a-bound-for-the-entire-adaptive-circuit), [M19](#m19-the-no-calibration-theorem).

**Conceptual connection.** The coherence-preserving tangent is still possible but can no longer erase information for free.

**Canonical sources.** [Universal adaptive converse](../science/adaptive-converse.md).

### M21 Balancing the two diagonal entries

**Central question.** How can the environmental gauge and the nuisance tangent be optimized jointly?

**Understanding target.** Recognize the maximum of two convex quadratic terms as a maximization over their mixing weight. Use the convex-minimax exchange to reduce the bound to two elementary quadratic minimizations.

**Prerequisites and story role.** [M16](#m16-four-kraus-operators-for-the-contact), [M17](#m17-the-orthogonal-derivative-gauge), [M20](#m20-independent-calibration-makes-the-tangent-costly).

**Conceptual connection.** Interpret the mixing weight as a mathematical variational variable at this stage. An experiment realizing it must be exhibited separately.

**Canonical sources.** [Universal adaptive converse](../science/adaptive-converse.md); [Exact frontier and attaining receiver](../science/calibration-frontier.md).

### M22 The exact scalar frontier as a converse

**Central question.** What scalar information law results after optimizing the gauge and the tangent?

**Understanding target.** Derive the weighted population plus rational coherence contribution with calibration information per contact j. Recognize monotonicity in j and the calibrated and uncalibrated endpoint values.

**Prerequisites and story role.** [M19](#m19-the-no-calibration-theorem), [M20](#m20-independent-calibration-makes-the-tangent-costly), [M21](#m21-balancing-the-two-diagonal-entries).

**Conceptual connection.** At this stage the expression is a universal upper bound. Its exactness still requires a matching state, measurement and estimator.

**Canonical sources.** [Universal adaptive converse](../science/adaptive-converse.md); [Exact frontier and attaining receiver](../science/calibration-frontier.md).

### M23 Energy-correlated probe construction

**Central question.** How can one protected ancilla implement the variational weight?

**Understanding target.** Prepare the superposition of equal energy labels on probe and ancilla with amplitude squared w. Send only the probe through the thermal contact; retain the ancillary label.

**Prerequisites and story role.** [M11](#m11-kraus-representations-and-dilation), [M16](#m16-four-kraus-operators-for-the-contact), [M21](#m21-balancing-the-two-diagonal-entries), [M22](#m22-the-exact-scalar-frontier-as-a-converse).

**Conceptual connection.** The two branches carry population information and retain coherence, while repeated copies of this two-qubit construction need no memory across contacts.

**Canonical sources.** [Exact frontier and attaining receiver](../science/calibration-frontier.md).

### M24 Jump sectors and the no-jump block

**Central question.** What state does the constructed probe yield?

**Understanding target.** Identify the orthogonal jump outcomes and their probabilities, together with the two-by-two no-jump block; normalize the block and write its Bloch coordinates in terms of conditional population u and normalized overlap r.

**Prerequisites and story role.** [M14](#m14-normalized-coherence-separates-signal-components), [M16](#m16-four-kraus-operators-for-the-contact), [M23](#m23-energy-correlated-probe-construction).

**Conceptual connection.** Changing the block's trace carries classical information; changing its normalized state carries an additional quantum metric contribution.

**Canonical sources.** [Exact frontier and attaining receiver](../science/calibration-frontier.md).

### M25 The two-coordinate output information metric

**Central question.** Why does the constructed state have just the desired population and coherence contributions?

**Understanding target.** Calculate the metric in conditional population u and r and verify the mixed u-r component is zero. Recombine classical jump likelihoods, block trace and normalized block information to obtain the rank-one coherence matrix added to the weighted population information.

**Prerequisites and story role.** [M08](#m08-eliminating-a-nuisance-score), [M09](#m09-the-quantum-score-and-its-metric), [M14](#m14-normalized-coherence-separates-signal-components), [M24](#m24-jump-sectors-and-the-no-jump-block).

**Conceptual connection.** The state's information matches the quadratic obtained by optimizing the converse gauge, before the nuisance tangent is minimized.

**Canonical sources.** [Exact frontier and attaining receiver](../science/calibration-frontier.md); [Anchor reading](ANCHOR.md), §3.1; §4.2.

### M26 The efficient scalar measurement with calibration

**Central question.** Which observable actually extracts the nuisance-robust temperature estimate?

**Understanding target.** For the constructed output and independent calibration use the projected SLD, with the corresponding calibration score included in the nuisance direction. Normalize and center its measurement output to produce a locally unbiased estimator.

**Prerequisites and story role.** [M07](#m07-local-unbiasedness-for-the-parameter-of-interest), [M08](#m08-eliminating-a-nuisance-score), [M10](#m10-attaining-scalar-precision-at-a-nominal-point), [M20](#m20-independent-calibration-makes-the-tangent-costly), [M25](#m25-the-two-coordinate-output-information-metric).

**Conceptual connection.** The resulting variance is the reciprocal of the achieved partial information; the scalar construction does not require simultaneous saturation for both theta and d.

**Canonical sources.** [Exact frontier and attaining receiver](../science/calibration-frontier.md); [Anchor reading](ANCHOR.md), §5.3 and its 2024 correction.

### M27 Endpoints, singularities and equality

**Central question.** What happens when there is no calibration, w is an endpoint, or dephasing is perfectly known?

**Understanding target.** Explain why basis readout handles endpoints or J=0 even when a nuisance block is singular. At perfectly known dephasing use the one-parameter SLD; at finite positive calibration the efficient score handles the nuisance adjustment.

**Prerequisites and story role.** [M19](#m19-the-no-calibration-theorem), [M22](#m22-the-exact-scalar-frontier-as-a-converse), [M25](#m25-the-two-coordinate-output-information-metric), [M26](#m26-the-efficient-scalar-measurement-with-calibration).

**Conceptual connection.** Combine the universal converse with the attainable measurement under the correct domain; do not invert a singular matrix without treating the case separately.

**Canonical sources.** [Universal adaptive converse](../science/adaptive-converse.md); [Exact frontier and attaining receiver](../science/calibration-frontier.md).

### M28 The calibration-budget scaling law

**Central question.** How much separate information is needed to keep a fixed per-contact coherence gain, and when can duration diversity supply it instead?

**Understanding target.** Interpret j=J/N and derive the upper bound on recovered information proportional to j when calibration is small. Explain why sublinear J cannot sustain a nonzero asymptotic per-call increment at a fixed-duration regular point. For a common physical rate across a duration menu, derive the minimized upper envelope of directional information. Use the active slopes at its minimum to explain why at most two settings suffice and why pooling matrices precedes nuisance projection.

**Prerequisites and story role.** [M20](#m20-independent-calibration-makes-the-tangent-costly), [M22](#m22-the-exact-scalar-frontier-as-a-converse), [M27](#m27-endpoints-singularities-and-equality).

**Conceptual connection.** The number of external calibration bits or shots is not specified by the fixed-contact theorem; their FI must be measured or modeled in the experiment's units. A duration menu changes the sensing design itself and can avoid the separate calibration record.

**Canonical sources.** [Exact frontier and attaining receiver](../science/calibration-frontier.md); [Duration-menu theorem](../science/duration-menu.md); [Physical interpretation and scope](../science/interpretation.md).

### M29 Same physical channel, different knowledge

**Central question.** How can one distinguish a calibration-information gain from a genuine coherent-feedback gain?

**Understanding target.** Reproduce the population benchmark and the calibrated optimum, then compare finite J/N values. Hold the true positive dephasing strength and fixed contact law the same while varying independently supplied calibration. Then use the affine Bloch metric and Schur complement to bound the *increment* of classical-feedback information for any retained-sensor state and tangent. Compare the certified two-duration bound with the labelled Bell experiment, and explain the ordered high-temperature limit.

**Prerequisites and story role.** [M13](#m13-a-robust-population-benchmark), [M19](#m19-the-no-calibration-theorem), [M22](#m22-the-exact-scalar-frontier-as-a-converse), [M27](#m27-endpoints-singularities-and-equality), [M28](#m28-the-calibration-budget-scaling-law).

**Conceptual connection.** Do not call the known-versus-unknown information ratio a quantum-over-classical advantage ratio. The universal fixed-duration bound identifies a distinction between calibration knowledge and noise magnitude. The menu example compares all strategies at the same resource and proves a genuine ancillary advantage.

**Canonical sources.** [Physical interpretation and scope](../science/interpretation.md); [Exact frontier and attaining receiver](../science/calibration-frontier.md); [Coherent-feedback comparison](../science/coherent-feedback-gap.md).

### M30 Scientific synthesis and boundaries

**Central question.** When does duration choice restore coherent gain, and why can the result disappear under time-only accounting?

**Understanding target.** Explain all three resource contracts: fixed-slot calibration, the finite duration-menu theorem, and the separate exposure-only bound. Derive why the small-slot normalized-coherence information becomes negligible per unit time and prove the semigroup subdivision converse, then explain the energy-click attaining limit.

**Prerequisites and story role.** [M12](#m12-the-complete-operational-estimation-problem), [M18](#m18-a-bound-for-the-entire-adaptive-circuit), [M19](#m19-the-no-calibration-theorem), [M22](#m22-the-exact-scalar-frontier-as-a-converse), [M26](#m26-the-efficient-scalar-measurement-with-calibration), [M27](#m27-endpoints-singularities-and-equality), [M28](#m28-the-calibration-budget-scaling-law), [M29](#m29-same-physical-channel-different-knowledge).

**Conceptual connection.** Distinguish the regular local fixed-slot and menu theorems from each other, and from wall-clock performance, global minimax claims, unknown relaxation coupling, or inaccessible bath observations. A gain under a constrained menu need not survive a different accounting regime.

**Canonical sources.** [Scientific reading route](../science/README.md); [Model and assumptions](../science/model.md); [Universal adaptive converse](../science/adaptive-converse.md); [Exact frontier and attaining receiver](../science/calibration-frontier.md); [Physical interpretation and scope](../science/interpretation.md); [Duration-menu theorem](../science/duration-menu.md); [Coherent-feedback comparison](../science/coherent-feedback-gap.md); [Contact-time boundary](../science/contact-time.md).
