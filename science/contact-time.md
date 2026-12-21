# When only total contact time is charged

The [two-duration advantage](coherent-feedback-gap.md) prices calls to a prescribed duration menu. Consider instead the same thermal Markov semigroup, with no fixed call cap, no minimum duration, and cost-free arbitrarily fast preparation, measurement and reset. Each sensing protocol has a pathwise total exposure bounded by a supplied time $`T\gt 0`$. We permit classically chosen durations, arbitrary interleaved parameter-independent quantum control, protected memory and all call outcomes. Finite schedules can have arbitrarily many contacts. The relaxation coupling and gap are fixed and known; there is no temperature-sensitive Lamb-shift term in the channel. Temperature and the physical pure-dephasing rate are at a regular nominal point $`\theta\gt 0,\nu\gt 0`$.

In this idealization the exact supremum of local nuisance-efficient inverse variance is

```math
\boxed{
I^*_{\rm time}(T)=T\max\left\{
\frac{(\partial_\theta\lambda_+)^2}{\lambda_+},
\frac{(\partial_\theta\lambda_-)^2}{\lambda_-}
\right\},}
\qquad
\lambda_+=\gamma\bar n,\quad
\lambda_-=\gamma(\bar n+1).
```

Here $`\lambda_+`$ and $`\lambda_-`$ are the ground-state excitation and excited-state decay rates. This is the rate limit for the specified Markovian channel, not a statement about contact-duration menus, control overhead, finite bath correlation times, or bath access. The achieving limit uses energy preparation and readout and needs no coherent reference or independent calibration. It also attains the optimum if the dephasing rate is supplied exactly.

## Converse by subdividing the semigroup

Even when the nuisance is unknown, the temperature direction with $`\dot\nu=0`$ bounds the variance of any locally unbiased estimator. For a contact of duration $`h`$, the [orthogonal isometry gauge](adaptive-converse.md) and single-direction [gauge minimization](calibration-frontier.md) give a derivative-norm cost

```math
G(h)=\max_w\{F_{h,w}+C_{h,w}r_{h,\theta}^2\}.
```

As $`h\to0`$ at fixed $`\theta,\nu`$, the population probabilities obey $`a_h=\lambda_+h+O(h^2)`$ and $`b_h=\lambda_-h+O(h^2)`$, including the corresponding temperature derivatives. Also

```math
A_h B_h=\eta_h+p(1-p)(1-\eta_h)^2,\qquad
r_h=e^{-\nu h}
\left[1+\frac{p(1-p)(1-\eta_h)^2}{\eta_h}\right]^{-1/2}.
```

Consequently $`1-r_h^2=2\nu h+O(h^2)`$ and $`r_{h,\theta}=O(h^2)`$ at fixed $`\nu`$. The coefficient $`C_{h,w}=O(1/h)`$ uniformly for $`w\in[0,1]`$. The coherence contribution is $`O(h^3)`$ per contact and the population limit is

```math
\lim_{h\to0}\frac{G(h)}{h}
=R=\max\left\{
\frac{(\partial_\theta\lambda_+)^2}{\lambda_+},
\frac{(\partial_\theta\lambda_-)^2}{\lambda_-}
\right\}.
```

A physical contact of duration $`\tau`$ equals a composition of shorter contacts of the same semigroup, without any intervening control: $`\mathcal E_{\tau}=(\mathcal E_{\tau/m})^m`$. This is an equality of parameter-dependent channels, not a new grant of physical control. For any positive tolerance $`\epsilon`$, subdivide each original contact finely enough that its short-slot costs obey $`G(h)\le(R+\epsilon)h`$. We may use a common subdivision count for all bounded durations in a finite protocol, since each is at most $`T`$.

The derivative norm bound adds over the virtual subcalls with zero cross term, including if original durations are selected on different classical branches. For branch-dependent durations the derivative cost operator is block diagonal under the classical label, with a bound of $`(R+\epsilon)h`$ separately on each branch. Its expectation is bounded by $`(R+\epsilon)`$ times the mean charged short exposure; over the protocol this is at most $`(R+\epsilon)T`$ by the pathwise time cap. The purification contains no parameter-dependent controls or exposed bath. Hence the ultimate directional information is at most $`(R+\epsilon)T`$ for arbitrarily small $`\epsilon`$. This proves the converse for arbitrary finite schedules and their ideal suprema, with or without independent knowledge of $`\nu`$.

## Attainment

Use $`m`$ identical short contacts of duration $`T/m`$. For each, prepare whichever energy eigenstate gives the larger leading information rate, read out the output energy, then reset the probe. Its Bernoulli outcome is independent of $`\nu`$. The classical information adds exactly and tends to $`TR`$ as $`m`$ increases. The normalized temperature score at the nominal point is locally unbiased and nuisance-insensitive; no prior temperature-dependent controls are supplied. A finite number of calls need not attain the supremum exactly.

This is a direct derivation of the boundary for the specified two-parameter model, consistent with the established time-only Markovian thermometry framework of [Sekatski and Perarnau-Llobet](../references/RELATED_WORK.md#modern-arbitrary-adaptive-and-thermometry-frameworks). The result is not a claim of first priority for cost-free continuous-time thermometry. It separates the positive finite-menu result from a distinct accounting regime in which contact subdivision is free.
