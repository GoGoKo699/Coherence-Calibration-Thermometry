# Reproduce and inspect the finite checks

The exact adaptive converse and its attainable scalar bound are established by
the [scientific account](../science/README.md). This deterministic Python suite
tests the finite algebra and the numerical example independently of those proofs.

## Run

From the repository root, with Python 3.12:

```sh
python -m pip install -r verification/requirements.txt
python verification/verify.py
python verification/verify-menu.py
```

The two dependencies are pinned to the versions used to verify the script.
No device access, external data, random sampling from the thermal experiment,
or network access is needed after installation. The test parameter selection has
a fixed seed.

## Checks

| Check | What it tests |
|---|---|
| Kraus representation (100 cases) | Completeness; action on a full operator basis; analytic directional channel derivative; independent finite differences of the tangent Kraus family; vanishing Stinespring cross term; both diagonal channel-extension costs. |
| Spectral SLD metric (300 cases) | Obtain the SLDs from the diagonalized output density matrix, check the defining SLD equation, and compare the QFIM with the analytic expression. Includes rank-deficient endpoint weights zero and one. |
| Dual and primal (500 cases) | Minimize the maximum of the two Kraus-gauge quadratics before optimizing the nuisance tangent, then compare the resulting value directly against maximization over the preparation weight. Tests absent, finite, and exact-calibration limits. |
| Scalar estimator (1,000 cases) | Construct the local efficient-score observable, diagonalize it as a possible projective measurement, and include an independent nuisance-only score. Check the mean, both first derivatives (including zero nuisance derivative), and the variance. Uses four independent contacts, including endpoint preparations. |
| Matched operating point | Reproduce the calibrated zero-extra-dephasing benchmark, known-small-dephasing Bell readout, exact unknown-dephasing bound, and partial-calibration frontier at the same operating point. |

The matched numerical example uses the parameters reported by
[Santos and Nimmrichter, arXiv:2612.04655](https://arxiv.org/abs/2612.04655):
dimensionless inverse temperature 0.050312421332, calibrated contact product
0.131946891451 and extra dimensionless dephasing 0.001. All reported FI numbers
refer to **dimensionless inverse temperature**, not temperature measured in
kelvin.

## Representative output

```text
100 Kraus/tangent checks: max absolute beta residual 1.774e-16.
300 spectral SLD metric checks: max scaled error 1.736e-14.
500 dual/primal checks: max scaled error 8.463e-12.
1000 efficient-score observable checks (including boundary weights) passed.
Matched benchmark (dimensionless theta, not kelvin):
  theta=0.050312421332, g=0.131946891451, d=.001, eta=0.005267452636
  d=0 calibrated optimum=29.010789061, pure-probe K=14.627188447
  inherited classical-feedback bound at d=0=14.704644465
  d=.001 known-d Bell readout=28.829476179; same true channel
  d=.001 unknown-d optimum=1.066544747; known-d optimum=28.952682134
  J/N=      0  FI/contact=  1.06654475  optimal w=1.00000000
  J/N= 0.0001  FI/contact=  1.28256308  optimal w=0.97794460
  J/N=  0.001  FI/contact=  3.17090506  optimal w=0.79291910
  J/N=   0.01  FI/contact= 14.28098440  optimal w=0.51375563
  J/N=    0.1  FI/contact= 26.21008532  optimal w=0.49950181
  J/N=      1  FI/contact= 28.65232453  optimal w=0.49855024
  J/N=    inf  FI/contact= 28.95268213  optimal w=0.49844985
  J/N restoring half the calibrated-minus-uncalibrated FI: 0.01108182702
PASS: finite verification suite.
```

Last digits may vary with Python, BLAS and operating system. The script uses
explicit numerical tolerances, not exact equality of displayed digits.

## Duration-menu checks

The second script preserves the preceding fixed-contact checks and adds evidence for the [duration-menu frontier](../science/duration-menu.md), [matched gap](../science/coherent-feedback-gap.md), and [time-only boundary](../science/contact-time.md).

| Check | What it tests |
| --- | --- |
| Outward decimal certificate | Enclose the two explicit single-slot amortized classical bounds and the pooled Bell-probe information under the same true unknown rate. Verify positive denominators, the stated intervals, and a strict ratio above 2.08. |
| Spectral labelled SLD | Independently construct each density matrix and its rate derivative (rescaling the accumulated-strength derivative by duration), solve for the spectral SLDs, pool the matrices, and check mean and variance of the two-call efficient observable. |
| Affine amortized information (400 cases) | Generate interior Bloch vectors, construct the two SLD metrics and affine matrix independently, and maximize the quadratic in the incoming tangent by linear algebra. Check the completed-square inverse identity and the uniform increment bound. |
| Menu-design kink | Numerically construct the two active maximizing states at the intersection of their directional curves. Balance their slopes with one probability and compare the pooled spectral Schur complement to that maximum. |
| Limiting regimes | Check the high-temperature coefficient and the approach to the ideal short-slot temperature information rate; these are finite diagnostics of the analytic limits. |

For the outward certificate all inputs are exact decimal constants. Python's Decimal arithmetic uses 60 significant digits with directed floor/ceiling rounding on every basic operation. Its correctly rounded nearest exponential and square root results are expanded by one adjacent decimal representable number at each end. Division is performed only after an interval excludes zero. The exact enclosure test checks:

```text
4.76048 < U1 < 4.76050
5.86562 < U2 < 5.86565
12.22699 < Bell efficient information < 12.22702
Bell / max(U1,U2) > 2.08
```

Here U1 and U2 are the analytical universal increment bounds, not optimized single-probe measurements. The interval output prints both endpoints, including the strictly positive denominator enclosures and a ratio. Its certificate does not use a numerical search over controllers or a floating-point tolerance on these inequalities.

Representative floating-point diagnostic output after those interval checks:

```text
Spectral labelled Bell SLD check: information=12.227004369 per call.
400 affine Bloch amortized-completion and increment checks passed.
Menu-design kink diagnostic: z=34.46273061, probability=0.37041214, optimum=12.754704499.
High-temperature coefficient diagnostic: Bell=0.121764546, classical=0.045166556, ratio=2.6959006.
Small-slot time-only rate diagnostic: 9.956449764 versus limit 9.956806510.
PASS: duration-menu verification.
```

The optimizer diagnostic is not used to certify the strict gap. The analytical proof gives the optimum over adaptive controllers, while the finite interval test certifies a feasible Bell experiment against a proven explicit classical upper bound.

## Limits of these checks

The floating-point tests and one-dimensional numerical optimizations do not establish the arbitrary-adaptive-strategy theorems or certify exact real-number interval bounds. The specifically identified outward-rounded certificate provides a numerical enclosure only for the finite duration-menu comparison. The all-strategy conclusion follows from the analytic purification
derivative bound and the minimax argument, not from testing circuit samples.
The classical-feedback bound quoted for the zero-dephasing prior model is
inherited, not reproved by this script. The exact-calibration limit represents
known dephasing; the ordinary two-sided nuisance theorem assumes an interior
unknown extra-dephasing parameter. The calibration example uses an explicitly
accounted local Fisher-information resource, not a claim about how many
experiments a physical calibration apparatus requires.
