# Exact frontier and a matching scalar estimator

The [adaptive converse](adaptive-converse.md) gives a bound involving two real gauge/tangent variables. We solve it in closed scalar form and prove attainability for the [local unbiased objective](model.md). No asymptotic collective-achievability assumption is needed.

## 1. Reduce the adaptive upper bound to one probe weight

The maximum of two real numbers is their largest convex combination, with weight $`0\le w\le1`$. Write the upper bound per contact as the infimum over $`x,z`$ of the maximum over $`w`$ of

```math
G(w,x,z)=F_w+
4wA x^2+
4(1-w)B\left(x-\frac{r_\theta+zr_d}{\sqrt{1-r^2}}\right)^2+jz^2.
```

For fixed gauge and tangent variables this expression is affine in the compact interval of weights. For each weight it is continuous and convex in the two real variables. Sion's minimax theorem therefore permits interchanging the infimum and the maximum (one side is compact).

Minimizing the quadratic in $`x`$ first yields

```math
\inf_x G(w,x,z)=F_w+C_w(r_\theta+zr_d)^2+jz^2.
```

Indeed, the minimum of $`u x^2+v(x-t)^2`$ for nonnegative weights $`u,v`$ is $`uv t^2/(u+v)`$ and the denominator here is positive. This formula remains valid at both weight endpoints.

For positive $`j`$, the remaining minimizing tangent is

```math
z_*=-\frac{C_w r_\theta r_d}{j+C_w r_d^2}.
```

Substitution gives the announced optimal upper bound

```math
\frac{I^*(N,J)}{N}\le\max_{0\le w\le1}\left[
F_w+\frac{C_w r_\theta^2j}{j+C_w r_d^2}
\right].
```

The maximizer exists because the objective is continuous on the unit interval. At $`j=0`$, the choice $`z=-r_\theta/r_d`$ makes the coherence term vanish at any weight, including the endpoints. With exactly known nuisance, there is no minimization over $`z`$ and the same argument with $`z=0`$ gives $`\max_w(F_w+C_w r_\theta^2)`$.

## 2. Input state and output block structure

For any weight, prepare the two-qubit state

```math
|\psi_w\rangle=\sqrt w|00\rangle+\sqrt{1-w}|11\rangle.
```

The first qubit is a protected reference. The second is the probe sent through one thermal contact. In the computational basis ordered as $`00,01,10,11`$, the output is

```math
\rho_w=
\begin{pmatrix}
 wA&0&0&c\sqrt{w(1-w)}\\
 0&wa&0&0\\
 0&0&(1-w)b&0\\
 c\sqrt{w(1-w)}&0&0&(1-w)B
\end{pmatrix}.
```

There are two isolated jump levels and one two-dimensional no-jump block. The jump levels contain only population information. The no-jump block contains both population and coherence information.

For an interior weight, set

```math
u=\frac{wA}{t},\qquad t=wA+(1-w)B.
```

The normalized no-jump block has trace one, diagonal probabilities $`u,1-u`$, and off-diagonal entry $`r\sqrt{u(1-u)}`$.

## 3. Compute the information matrix exactly

Let $`L_\mu`$ denote the symmetric logarithmic derivative (SLD) of $`\rho_w`$ in direction $`\mu\in\{\theta,d\}`$, defined by

```math
\partial_\mu\rho_w=\frac{L_\mu\rho_w+\rho_wL_\mu}{2}.
```

Its quantum information matrix has components $`M_{\mu\nu}=\operatorname{Re}\operatorname{Tr}(\rho_w L_\mu L_\nu)`$. For a full-rank qubit with Bloch vector $`\mathbf s`$, the SLD metric in differential form is

```math
d\ell^2=d\mathbf s\cdot d\mathbf s+
\frac{(\mathbf s\cdot d\mathbf s)^2}{1-\|\mathbf s\|^2}.
```

For the normalized no-jump block, $`\mathbf s=(2r\sqrt{u(1-u)},0,2u-1)`$. Substitution yields the diagonal metric in population and normalized-coherence coordinates,

```math
d\ell^2=\frac{du^2}{u(1-u)}+
\frac{4u(1-u)}{1-r^2}\,dr^2.
```

In particular, the population and normalized-coherence directions are orthogonal in this block metric.

For a direct sum of normalized states with classical block probabilities, the SLD information is the classical information of the probabilities plus the probability-weighted information of the normalized states. Applying this decomposition to the jump levels and the no-jump block gives, in quadratic-form notation,

```math
d\ell_w^2= F_w\,d\theta^2+C_w(r_\theta\,d\theta+r_d\,dd)^2.
```

To see the first term explicitly, the block-label metric together with the $`du`$ metric is precisely the classical Fisher information of the four populations $`wa,wA,(1-w)b,(1-w)B`$: the identity

```math
\frac{(dt)^2}{t}+t\frac{(du)^2}{u(1-u)}
=\frac{[d(tu)]^2}{tu}+\frac{[d(t(1-u))]^2}{t(1-u)}
```

splits the no-jump trace and conditional population terms. The coherence coefficient from the normalized block is $`4tu(1-u)/(1-r^2)=C_w`$.

Thus the single-contact SLD matrix is

```math
M(w)=\begin{pmatrix}F_w&0\\0&0\end{pmatrix}
+C_w\begin{pmatrix}r_\theta^2&r_\theta r_d\\r_\theta r_d&r_d^2\end{pmatrix}.
```

At $`w=0`$ or $`1`$, use the ordinary Bernoulli energy experiment instead of the normalized-block formula; its matrix is exactly the continuous endpoint of this expression.

## 4. Exact finite-N scalar attainment

Prepare the same maximizing weight $`w`$ for all $`N`$ contacts. Do not condition these inputs on the calibration record; this suffices to attain the adaptive bound. The outputs are independent quantum states. With the independent classical record, the information matrix of the full state and record is

```math
M_{\rm tot}=NM(w)+\begin{pmatrix}0&0\\0&J\end{pmatrix}.
```

For positive finite $`J`$, the nuisance diagonal entry is positive. Define the scalar efficient direction and information at this point by

```math
q=-\frac{(M_{\rm tot})_{\theta d}}{(M_{\rm tot})_{dd}},\qquad
I=(M_{\rm tot})_{\theta\theta}-
\frac{(M_{\rm tot})_{\theta d}^2}{(M_{\rm tot})_{dd}}.
```

This is a Schur complement for one scalar target, not a claim that all entries of a two-parameter quantum Cramér–Rao matrix can be attained simultaneously. Simplification yields

```math
I=N\left[F_w+\frac{C_w r_\theta^2 j}{j+C_w r_d^2}\right].
```

Here is an explicit estimator with variance exactly $`1/I`$ if $`I\gt 0`$. Let $`S_d(Y)=\partial_d\log P_d(Y)|_0`$ denote the calibration score, which is a known function of the record and nominal nuisance point. It has expectation zero at the point and variance $`J`$. On each independently produced output pair, measure the Hermitian scalar observable $`L_\theta+q L_d`$ in its eigenbasis, and let $`X_i`$ be its real eigenvalue outcome. Define

```math
\widehat\theta=\theta_0+\frac{\sum_{i=1}^N X_i+qS_d(Y)}{I}.
```

All operators and score functions in this prescription are fixed at nominal values. They do not depend on the unknown actual deviation from the nominal point. The SLD definition gives zero means at the point and ensures that the derivative of the expectation of a fixed observable is its symmetric inner product with the corresponding SLD.

Consequently the numerator of this estimator has zero mean, $`\theta`$ derivative $`(M_{\rm tot})_{\theta\theta}+q(M_{\rm tot})_{\theta d}=I`$, and $`d`$ derivative $`(M_{\rm tot})_{\theta d}+q(M_{\rm tot})_{dd}=0`$. The variance of that same numerator is

```math
(1,q)M_{\rm tot}(1,q)^T=I.
```

These are precisely the two local derivative constraints and the desired variance. There is no simultaneous measurement of two noncommuting SLDs: every output pair is measured in the eigenbasis of the single efficient linear combination. A collective implementation would also be possible but is unnecessary. A single protected reference qubit can be reused each contact after a fresh preparation and readout, so the protocol retains no coherent memory across sensing calls.

### Singular cases

- **No calibration:** choose the energy-basis input giving $`\max\{F_0,F_1\}`$. The measured transition is Bernoulli; sum the ordinary population score and divide by $`N\max\{F_0,F_1\}`$ to obtain the locally unbiased scalar estimate, insensitive to dephasing.
- **Endpoint maximizing weight with calibration:** the corresponding energy-basis score already has no nuisance derivative; the calibration data need not enter the estimate. The formula agrees with $`q=0`$.
- **Exactly known nuisance:** the estimator measures the single-parameter SLD for $`\theta`$ at the calibrated point and attains $`N f(\infty)`$; only local temperature unbiasedness is required in that one-parameter version.
- **Zero information:** if the optimum upper bound is zero, the derivative-one local scalar condition cannot hold for any finite-variance estimate by the same directional Cramér–Rao inequality. The theorem uses the zero-information convention, not division by zero.

Therefore the attainable lower bound matches the all-strategy upper bound at every finite number of fixed-duration contacts and every supplied finite calibration information budget for this local objective.
