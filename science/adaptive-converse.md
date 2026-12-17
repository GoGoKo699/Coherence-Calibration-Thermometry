# Adaptive converse: a least-favorable direction

We prove the upper bound for arbitrary allowed controls, not only for probes measured separately. Symbols refer to the [fixed-contact model](model.md); all derivatives in this proof are at the nominal interior point.

## 1. Reduce scalar robust estimation to a one-dimensional curve

Choose any real number $`z`$ and a smooth parameter curve through the nominal point with tangent

```math
\dot\theta=1,\qquad \dot d=z.
```

Any estimator satisfying the two local derivative conditions has derivative one along this curve. Thus its inverse variance cannot exceed the classical Fisher information of its complete outcome distribution in this direction. It is enough to upper bound that information for every choice of $`z`$, and then minimize the bounds.

The tangent derivatives of the channel coordinates are

```math
\dot a=a_\theta,\qquad \dot b=b_\theta,\qquad
\dot r=r_\theta+z r_d.
```

If calibration is absent, we can select $`z=-r_\theta/r_d`$. Temperature still changes the population probabilities, but the normalized coherence is constant along the chosen curve. This curve is a statistical converse tool: the unknown physical dephasing need not actually vary with temperature.

## 2. A Kraus gauge with no accumulated cross term

In the probe energy basis define

```math
\begin{aligned}
K_0&=\operatorname{diag}(\sqrt A\cos\alpha,\sqrt B\cos\beta),\\
K_1&=\operatorname{diag}(\sqrt A\sin\alpha,\sqrt B\sin\beta),\\
K_2&=\sqrt a\,|1\rangle\langle0|,\\
K_3&=\sqrt b\,|0\rangle\langle1|.
\end{aligned}
```

Choose the angles so that $`\beta-\alpha=\arccos r`$. The stay probabilities and jump probabilities then reproduce the populations in the channel definition. The off-diagonal entries of the two diagonal Kraus terms sum to $`\sqrt{AB}\cos(\beta-\alpha)=c`$, so the Kraus operators reproduce the entire channel. This real family is regular under the hypotheses of the model.

The freedom of rotating the no-jump pair allows arbitrary angular derivative $`\dot\alpha=x`$ and correspondingly

```math
\dot\beta=x-\frac{\dot r}{\sqrt{1-r^2}},\qquad x\in\mathbb R.
```

A direct derivative calculation gives two useful identities:

```math
\sum_{k=0}^3 K_k^\dagger\dot K_k=0,
```

```math
4\sum_{k=0}^3\dot K_k^\dagger\dot K_k
=\operatorname{diag}\left(
F_0+4A x^2,\ 
F_1+4B\left(x-\frac{\dot r}{\sqrt{1-r^2}}\right)^2
\right).
```

For the first identity, the contributions of stay-weight and jump-weight derivatives on input energy level zero are $`\dot A/2`$ and $`\dot a/2`$. They cancel, and their counterparts cancel on energy level one. The angular derivative contributions vanish because each angular two-vector has unit norm and is orthogonal to its own derivative.

For the second identity, the squared derivative of the level-zero stay vector equals $`\dot A^2/(4A)+A x^2`$. The level-zero jump adds $`\dot a^2/(4a)`$. Multiplying their sum by four yields $`F_0+4A x^2`$. Level one gives the other entry, using $`\dot A=-\dot a`$ and $`\dot B=-\dot b`$.

Let $`V=\sum_k|k\rangle_E\otimes K_k`$ be the corresponding Stinespring isometry, with an inaccessible environment copy $`E`$. The first identity is exactly $`V^\dagger\dot V=0`$. The second gives a uniform operator-norm bound on the derivative of the isometry.

## 3. Account for every channel call in an arbitrary adaptive circuit

Purify any parameter-independent initial state and dilate all the interleaved controls into parameter-independent isometries, including coherent versions of recorded instruments and conditional controls. A fresh environment is introduced at each thermal call. Retaining the inaccessible environments in a mathematical purification can only increase the information available to an observer.

Let a normalized pure state just before one channel use be $`|\Psi\rangle`$, with a derivative from all previous uses. The derivative after applying the channel isometry is

```math
|\dot\Psi_{\rm out}\rangle
=V|\dot\Psi\rangle+\dot V|\Psi\rangle,
```

where the action on untouched memory systems is the identity. Its squared norm satisfies

```math
\|\dot\Psi_{\rm out}\|^2
=\|\dot\Psi\|^2+\langle\Psi|\dot V^\dagger\dot V|\Psi\rangle.
```

The interference term between earlier derivative and the present derivative vanishes by $`V^\dagger\dot V=0`$. Isometric controls do not increase the derivative norm. Repeating from the parameter-independent initial purification therefore adds at most $`\|\dot V^\dagger\dot V\|_\infty`$ per call.

For a pure-state model the directional quantum Fisher information is

```math
4\left(\|\dot\Psi\|^2-|\langle\Psi|\dot\Psi\rangle|^2\right)
\le4\|\dot\Psi\|^2.
```

A physical protocol discards the environments and measures part of the purification. By monotonicity under discarding and measurement, the classical directional information of its outcomes is consequently at most

```math
N\max\left\{
F_0+4Ax^2,\quad
F_1+4B\left(x-\frac{r_\theta+zr_d}{\sqrt{1-r^2}}\right)^2
\right\}.
```

This bound is independent of the dimension and history of the memory. The proof is the zero-cross-term channel-extension argument, here with a choice of nuisance tangent and rotation gauge tailored to the calibration model. It does not assume that the quantum controller can implement or inspect the Kraus gauge physically.

## 4. Include the separately supplied calibration record

If a calibration record $`Y`$ is available, condition on each realized value $`y`$. All sensing controls depending on that fixed $`y`$ are still parameter-independent during the conditional experiment. The preceding uniform bound holds for each conditional outcome model. The classical Fisher-information chain rule then gives

```math
I_{\mathrm{dir}}(Y,X)
=Jz^2+\mathbb E_Y\left[I_{\mathrm{dir}}(X|Y)\right],
```

since the calibration score depends only on $`d`$, and the conditional sensing score has conditional mean zero. This accounts for any adaptive use of the calibration record. If the final measurement does not retain that classical record, one can upper bound its information by giving it the record.

By the scalar Cramér–Rao inequality along the chosen local curve, every locally unbiased estimator under the two-parameter contract must obey

```math
\frac{I^*(N,J)}{N}\le
\inf_{x,z\in\mathbb R}\left[
\max\left\{
F_0+4Ax^2,\ 
F_1+4B\left(x-\frac{r_\theta+zr_d}{\sqrt{1-r^2}}\right)^2
\right\}
+jz^2\right].
```

For $`j=0`$, take the zero-normalized-coherence tangent $`z=-r_\theta/r_d`$ and $`x=0`$. This proves the upper bound $`I^*(N,0)\le N\max\{F_0,F_1\}`$, regardless of memory or adaptive controls.

For arbitrary finite calibration, the minimization above is solved exactly and matched by a simple physical probe in [calibration frontier](calibration-frontier.md).
