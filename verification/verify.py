#!/usr/bin/env python3
"""Deterministic finite checks of the fixed-contact calibration frontier.

The analytic adaptive converse is proved in science/; this script independently
tests the local Kraus tangent, QFIM and scalar SLD construction, and numerical
examples. It does not replace the analytic all-comb proof.
"""
from dataclasses import dataclass
import math
import numpy as np
from scipy.optimize import minimize_scalar, brentq


@dataclass(frozen=True)
class Contact:
    theta: float
    g: float
    d: float
    eta: float
    a: float
    b: float
    c: float
    a_t: float
    b_t: float
    c_t: float

    @property
    def A(self):
        return 1 - self.a

    @property
    def B(self):
        return 1 - self.b

    @property
    def r(self):
        return self.c / math.sqrt(self.A * self.B)

    @property
    def r_t(self):
        return self.c_t / math.sqrt(self.A * self.B) + (
            self.r * (self.a_t / self.A + self.b_t / self.B) / 2
        )

    @property
    def r_d(self):
        return -self.r

    @property
    def F0(self):
        return self.a_t**2 / (self.a * self.A)

    @property
    def F1(self):
        return self.b_t**2 / (self.b * self.B)


def contact(theta, g, d):
    """Dimensionless inverse temperature theta, calibrated g=gamma*tau."""
    z = np.tanh(theta / 2)
    z_t = (1 - z*z) / 2
    eta = np.exp(-g / z)
    eta_t = eta * g * z_t / z**2
    p = (1 - z) / 2
    p_t = -z_t / 2
    a = p * (1 - eta)
    b = (1 - p) * (1 - eta)
    a_t = p_t * (1 - eta) - p * eta_t
    b_t = -p_t * (1 - eta) - (1-p) * eta_t
    c = np.sqrt(eta) * np.exp(-d)
    c_t = c * g * z_t / (2*z*z)
    return Contact(theta, g, d, eta, a, b, c, a_t, b_t, c_t)


def cat_weight(w, p):
    return 4*w*(1-w)*p.A*p.B / (
        (w*p.A + (1-w)*p.B)*(1-p.r**2)
    )


def information_matrix(w, p):
    base = w*p.F0 + (1-w)*p.F1
    grad = np.array([p.r_t, p.r_d])
    return np.diag([base, 0]) + cat_weight(w, p) * np.outer(grad, grad)


def output_and_derivatives(w, p):
    s = np.sqrt(w*(1-w))
    rho = np.diag([w*p.A, w*p.a, (1-w)*p.b, (1-w)*p.B])
    rho[0, 3] = rho[3, 0] = s*p.c
    D_t = np.diag([-w*p.a_t, w*p.a_t, (1-w)*p.b_t, -(1-w)*p.b_t])
    D_d = np.zeros((4, 4))
    D_t[0, 3] = D_t[3, 0] = s*p.c_t
    D_d[0, 3] = D_d[3, 0] = -s*p.c
    return rho, [D_t, D_d]


def slds(rho, derivatives):
    """Spectral SLD solution with zero action on null-null block.

    At w=0,1 the state is rank-deficient but has fixed support.
    """
    vals, vecs = np.linalg.eigh(rho)
    assert vals.min() > -1e-12
    denom = vals[:, None] + vals[None, :]
    mask = denom > 1e-15
    ls = []
    for derivative in derivatives:
        d_spectral = vecs.T @ derivative @ vecs
        assert np.max(np.abs(d_spectral[~mask]), initial=0) < 1e-12
        temp = np.divide(2*d_spectral, denom,
                         out=np.zeros_like(denom), where=mask)
        L = vecs @ temp @ vecs.T
        np.testing.assert_allclose((rho@L+L@rho)/2, derivative,
                                   rtol=3e-8, atol=2e-11)
        ls.append(L)
    return ls


def direct_metric(rho, derivatives):
    ls = slds(rho, derivatives)
    return np.array([[np.trace(D@L) for L in ls] for D in derivatives])


def kraus(p, alpha):
    beta = alpha + np.arccos(p.r)
    return np.array([
        np.diag([np.sqrt(p.A)*np.cos(alpha), np.sqrt(p.B)*np.cos(beta)]),
        np.diag([np.sqrt(p.A)*np.sin(alpha), np.sqrt(p.B)*np.sin(beta)]),
        [[0, 0], [np.sqrt(p.a), 0]],
        [[0, np.sqrt(p.b)], [0, 0]],
    ])


def kraus_derivative(p, alpha, x, z):
    """Path theta'=1,d'=z with free gauge alpha'=x."""
    beta = alpha + np.arccos(p.r)
    y = x - (p.r_t + z*p.r_d)/np.sqrt(1-p.r**2)
    u = np.sqrt(p.A)
    v = np.sqrt(p.B)
    u_t = -p.a_t/(2*u)
    v_t = -p.b_t/(2*v)
    return np.array([
        np.diag([u_t*np.cos(alpha)-u*np.sin(alpha)*x,
                 v_t*np.cos(beta)-v*np.sin(beta)*y]),
        np.diag([u_t*np.sin(alpha)+u*np.cos(alpha)*x,
                 v_t*np.sin(beta)+v*np.cos(beta)*y]),
        [[0, 0], [p.a_t/(2*np.sqrt(p.a)), 0]],
        [[0, p.b_t/(2*np.sqrt(p.b))], [0, 0]],
    ])


def channel(p, X):
    return np.array([
        [p.A*X[0, 0]+p.b*X[1, 1], p.c*X[0, 1]],
        [p.c*X[1, 0], p.a*X[0, 0]+p.B*X[1, 1]],
    ])


def directional_channel(p, X, z):
    c_prime = p.c_t - z*p.c
    return np.array([
        [-p.a_t*X[0, 0]+p.b_t*X[1, 1], c_prime*X[0, 1]],
        [c_prime*X[1, 0], p.a_t*X[0, 0]-p.b_t*X[1, 1]],
    ])


def check_kraus(p, alpha, x, z):
    ks, ds = kraus(p, alpha), kraus_derivative(p, alpha, x, z)
    I = sum(K.T@K for K in ks)
    beta = sum(K.T@D for K,D in zip(ks,ds))
    G = 4*sum(D.T@D for D in ds)
    y = x-(p.r_t+z*p.r_d)/np.sqrt(1-p.r**2)
    G_expected = np.diag([p.F0+4*p.A*x*x, p.F1+4*p.B*y*y])
    np.testing.assert_allclose(I, np.eye(2), rtol=0, atol=1e-12)
    np.testing.assert_allclose(beta, np.zeros((2,2)), rtol=0, atol=2e-11)
    np.testing.assert_allclose(G, G_expected, rtol=2e-10, atol=1e-12)
    # A complete operator basis validates the map and directional derivative.
    for E in np.eye(4).reshape(4, 2, 2).astype(complex):
        propagated = sum(K@E@K.T for K in ks)
        differentiated = sum(D@E@K.T+K@E@D.T for K,D in zip(ks,ds))
        np.testing.assert_allclose(propagated, channel(p,E),
                                   rtol=1e-10, atol=1e-12)
        np.testing.assert_allclose(differentiated, directional_channel(p,E,z),
                                   rtol=1e-9, atol=1e-10)
    # Independently differentiate the parameterized Kraus representation.
    h = min(1e-6, p.theta/1000, p.d/(1000*(1+abs(z))))
    Kp = kraus(contact(p.theta+h,p.g,p.d+h*z), alpha+h*x)
    Km = kraus(contact(p.theta-h,p.g,p.d-h*z), alpha-h*x)
    np.testing.assert_allclose((Kp-Km)/(2*h), ds, rtol=2e-6, atol=7e-8)
    return np.max(np.abs(beta))


def scalar_frontier(w, j, p):
    F = w*p.F0 + (1-w)*p.F1
    C = cat_weight(w,p)
    if j == 0 or C == 0:
        return F
    if np.isinf(j):
        return F+C*p.r_t**2
    return F+C*p.r_t**2*j/(j+C*p.r_d**2)


def optimize_frontier(j, p):
    sol = minimize_scalar(lambda w: -scalar_frontier(w,j,p),
                          bounds=(0,1), method="bounded",
                          options={"xatol":1e-13})
    return max((scalar_frontier(0,j,p),0.),
               (scalar_frontier(1,j,p),1.),(-sol.fun,sol.x))


def ce_min_x(delta,p):
    """Independently minimize max of two convex quadratics.

    By moving any x outside the segment joining 0 and delta back to the nearer
    endpoint, both quadratics are non-increasing. The first then increases and
    the second decreases along the segment; use their crossing or an endpoint.
    """
    q = abs(delta)
    Q0 = lambda u: p.F0+4*p.A*u*u
    Q1 = lambda u: p.F1+4*p.B*(u-q)**2
    if Q0(0) >= Q1(0):
        return Q0(0)
    if Q1(q) >= Q0(q):
        return Q1(q)
    u = brentq(lambda u: Q0(u)-Q1(u),0,q,xtol=1e-15)
    return max(Q0(u),Q1(u))


def ce_minimax(j,p):
    """Numerical dual computed before any interchange of min and max."""
    delta = lambda z: (p.r_t+z*p.r_d)/np.sqrt(1-p.r**2)
    if np.isinf(j):
        return ce_min_x(delta(0),p)
    z_cancel = -p.r_t/p.r_d
    if j == 0:
        return ce_min_x(delta(z_cancel),p)
    # Outside [0, z_cancel] both |r_t+z*r_d| or |z| can only increase
    # compared to one of the endpoints. Using u in [0,1] avoids scale issues.
    objective = lambda u: ce_min_x(delta(u*z_cancel),p)+j*(u*z_cancel)**2
    sol = minimize_scalar(objective,bounds=(0,1),method="bounded",
                          options={"xatol":1e-13})
    return min(objective(0),objective(1),sol.fun)


def check_local_measurement(w,j,p,N=4):
    """Check concrete efficient-score observable and independent side score."""
    assert not np.isinf(j) # infinite side FI is a limit / known-d experiment
    rho,Ds = output_and_derivatives(w,p)
    Ls = slds(rho,Ds)
    M = direct_metric(rho,Ds)
    J = j*N
    denom = M[1,1]+j
    z = -M[0,1]/denom if denom > 0 else 0.
    L = Ls[0]+z*Ls[1]
    values,U = np.linalg.eigh(L)
    probs = np.diag(U.T@rho@U)
    p_t = np.diag(U.T@Ds[0]@U)
    p_d = np.diag(U.T@Ds[1]@U)
    # Example calibration record: at the nominal point, a two-outcome
    # experiment with likelihood (1 +/- sqrt(J)*(d-d0))/2 locally. Its
    # score is +/-sqrt(J), mean zero, variance J, and d-derivative J.
    side_values = z*np.array([-np.sqrt(J),np.sqrt(J)])
    side_derivatives = np.array([-np.sqrt(J), np.sqrt(J)])/2
    total_mean = N*(probs@values)+side_values.mean()
    total_deriv_t = N*(p_t@values)
    total_deriv_d = N*(p_d@values)+side_derivatives@side_values
    total_var = N*(probs@(values**2)-(probs@values)**2)+np.mean(side_values**2)
    eff = N*scalar_frontier(w,j,p)
    np.testing.assert_allclose(total_mean,0,atol=4e-9,rtol=0)
    np.testing.assert_allclose(total_deriv_d,0,atol=4e-8,rtol=0)
    np.testing.assert_allclose(total_deriv_t,eff,atol=1e-9,rtol=5e-7)
    np.testing.assert_allclose(total_var,eff,atol=1e-9,rtol=5e-7)
    # Centering and scaling this observable by eff yields a locally unbiased
    # scalar estimator of variance 1/eff whenever eff>0.


def finite_checks():
    rng = np.random.default_rng(1234)
    max_beta, max_metric, max_dual = 0.,0.,0.
    for _ in range(100):
        p = contact(rng.uniform(.04,3), rng.uniform(.005,1),
                    rng.uniform(.001,.5))
        alpha,x,z = rng.uniform(-1,1,3)
        max_beta = max(max_beta,check_kraus(p,alpha,x,z))
        for w in (0.,1.,rng.uniform(.01,.99)):
            rho,Ds = output_and_derivatives(w,p)
            D = direct_metric(rho,Ds)
            M = information_matrix(w,p)
            error = np.max(np.abs(D-M))/max(1.,np.max(np.abs(D)))
            max_metric = max(max_metric,error)
            assert error < 2e-8, (D,M)
            for j in (0.,.02):
                check_local_measurement(w,j,p)
        for j in (0.,1e-5,.01,1.,np.inf):
            primal,w = optimize_frontier(j,p)
            dual = ce_minimax(j,p)
            error = abs(primal-dual)/max(1.,abs(dual))
            max_dual = max(max_dual,error)
            assert error < 2e-8,(p,j,primal,dual)
            if not np.isinf(j):
                check_local_measurement(w,j,p)
                assert primal <= max(p.F0,p.F1)+j*(p.r_t/p.r_d)**2+1e-8
    print(f"100 Kraus/tangent checks: max absolute beta residual {max_beta:.3e}.")
    print(f"300 spectral SLD metric checks: max scaled error {max_metric:.3e}.")
    print(f"500 dual/primal checks: max scaled error {max_dual:.3e}.")
    print("1000 efficient-score observable checks (including boundary weights) passed.")


def unassisted_temperature_qfi(z,p):
    """Pure-probe QFI for known temperature law and known d."""
    dz = math.sqrt(max(0,1-z*z))
    eta_t = -p.a_t-p.b_t
    # For ground state z=+1, longitudinal offset b-a.
    bloch = np.array([p.c*dz, p.eta*z+p.b-p.a])
    derivative = np.array([p.c_t*dz, eta_t*z+p.b_t-p.a_t])
    return derivative@derivative + (derivative@bloch)**2/(1-bloch@bloch)


def bell_readout_temperature_fi(p):
    """Bell input; distinguish jump outputs and two Bell superpositions."""
    # No-jump |00>,|11> diagonal sum divided by 2, then half in each sign.
    probs = np.array([p.a/2,p.b/2,(p.A+p.B)/4+p.c/2,
                      (p.A+p.B)/4-p.c/2])
    derivatives = np.array([p.a_t/2,p.b_t/2,-(p.a_t+p.b_t)/4+p.c_t/2,
                            -(p.a_t+p.b_t)/4-p.c_t/2])
    np.testing.assert_allclose(probs.sum(),1.,atol=1e-12)
    np.testing.assert_allclose(derivatives.sum(),0.,atol=1e-12)
    return np.sum(derivatives**2/probs)


def example():
    theta = np.log1p(1/19.38)
    g = 2*np.pi*70_000*300e-9
    p0 = contact(theta,g,0.)
    calibrated0,w0 = optimize_frontier(np.inf,p0)
    o = minimize_scalar(lambda z:-unassisted_temperature_qfi(z,p0),
                        bounds=(-1,1),method="bounded")
    K = max(-o.fun, p0.F0, p0.F1)
    # This classical-feedback bound is inherited from Santos & Nimmrichter,
    # not established by this finite verification suite.
    comparator_upper = K/(1-p0.eta)
    p = contact(theta,g,.001)
    base = optimize_frontier(0,p)[0]
    calibrated = optimize_frontier(np.inf,p)[0]
    bell = bell_readout_temperature_fi(p)
    np.testing.assert_allclose([base,calibrated,bell,K,calibrated0],
                               [1.0665447473167,28.95268213414,28.8294761791,
                                14.62718845,29.01078906],rtol=5e-8)
    print("Matched benchmark (dimensionless theta, not kelvin):")
    print(f"  theta={theta:.12f}, g={g:.12f}, d=.001, eta={p.eta:.12f}")
    print(f"  d=0 calibrated optimum={calibrated0:.9f}, pure-probe K={K:.9f}")
    print(f"  inherited classical-feedback bound at d=0={comparator_upper:.9f}")
    print(f"  d=.001 known-d Bell readout={bell:.9f}; same true channel")
    print(f"  d=.001 unknown-d optimum={base:.9f}; known-d optimum={calibrated:.9f}")
    gains=[]
    for j in [0.,.0001,.001,.01,.1,1.,np.inf]:
        F,w=optimize_frontier(j,p)
        gains.append(F)
        print(f"  J/N={j:>7g}  FI/contact={F:12.8f}  optimal w={w:.8f}")
    assert np.all(np.diff(gains)>=-1e-10)
    jhalf=brentq(lambda j: optimize_frontier(j,p)[0]-(base+calibrated)/2,
                  1e-12,100.)
    np.testing.assert_allclose(jhalf,.01108182702,rtol=1e-7)
    print(f"  J/N restoring half the calibrated-minus-uncalibrated FI: {jhalf:.11f}")


if __name__ == "__main__":
    finite_checks()
    example()
    print("PASS: finite verification suite.")
