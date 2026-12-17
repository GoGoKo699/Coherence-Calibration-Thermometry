# Reproduce and inspect the finite checks

The exact adaptive converse and its attainable scalar bound are established by
the [scientific account](../science/README.md). This deterministic Python suite
tests the finite algebra and the numerical example independently of those proofs.

## Run

From the repository root, with Python 3.12:

```sh
python -m pip install -r verification/requirements.txt
python verification/verify.py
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

## Limits of these checks

Finite tests and one-dimensional numerical optimizations do not establish the
arbitrary-adaptive-strategy theorem or certify exact real-number interval
bounds. The all-strategy conclusion follows from the analytic purification
derivative bound and the minimax argument, not from testing circuit samples.
The classical-feedback bound quoted for the zero-dephasing prior model is
inherited, not reproved by this script. The exact-calibration limit represents
known dephasing; the ordinary two-sided nuisance theorem assumes an interior
unknown extra-dephasing parameter. The calibration example uses an explicitly
accounted local Fisher-information resource, not a claim about how many
experiments a physical calibration apparatus requires.
