#!/usr/bin/env python3
"""Duration-menu verification and outward certificate; no external data.

The all-adaptive proofs are in science/. The interval certificate encloses the
explicit finite Bell-design information and universal classical increment
bound, not an optimizer output or exhaustive simulation of controllers.
"""
from decimal import Context, Decimal, ROUND_FLOOR, ROUND_CEILING, ROUND_HALF_EVEN
import numpy as np
from scipy.optimize import minimize_scalar, brentq
from verify import contact, output_and_derivatives, slds, information_matrix

# Decimal basic arithmetic is rounded outwards. The Decimal Context exp/sqrt
# operations are correctly rounded to nearest (half-even); widening by one
# adjacent representable number on each side gives a conservative enclosure.
# All input decimal strings are exact. Nonzero denominators are checked.
P = 60
DOWN = Context(prec=P, rounding=ROUND_FLOOR)
UP = Context(prec=P, rounding=ROUND_CEILING)
NEAR = Context(prec=P, rounding=ROUND_HALF_EVEN)


class I:
    def __init__(self, lo, hi=None):
        self.lo = Decimal(lo)
        self.hi = self.lo if hi is None else Decimal(hi)
        assert self.lo <= self.hi

    @staticmethod
    def cast(x):
        return x if isinstance(x, I) else I(x)

    def __add__(self, other):
        other = I.cast(other)
        return I(DOWN.add(self.lo, other.lo), UP.add(self.hi, other.hi))

    __radd__ = __add__

    def __neg__(self):
        return I(self.hi.copy_negate(), self.lo.copy_negate())

    def __sub__(self, other):
        return self + (-I.cast(other))

    def __rsub__(self, other):
        return I.cast(other) + (-self)

    def __mul__(self, other):
        other = I.cast(other)
        ends = [(a, b) for a in (self.lo, self.hi) for b in (other.lo, other.hi)]
        return I(min(DOWN.multiply(a, b) for a, b in ends),
                 max(UP.multiply(a, b) for a, b in ends))

    __rmul__ = __mul__

    def __truediv__(self, other):
        other = I.cast(other)
        assert not other.lo <= 0 <= other.hi, other
        ends = [(a, b) for a in (self.lo, self.hi) for b in (other.lo, other.hi)]
        return I(min(DOWN.divide(a, b) for a, b in ends),
                 max(UP.divide(a, b) for a, b in ends))

    def __rtruediv__(self, other):
        return I.cast(other) / self

    def sq(self):
        return self * self

    def abs(self):
        if self.lo >= 0:
            return self
        if self.hi <= 0:
            return -self
        return I(0, max(self.lo.copy_negate(), self.hi))

    def exp(self):
        return I(NEAR.next_minus(NEAR.exp(self.lo)), NEAR.next_plus(NEAR.exp(self.hi)))

    def sqrt(self):
        assert self.lo >= 0
        return I(NEAR.next_minus(NEAR.sqrt(self.lo)), NEAR.next_plus(NEAR.sqrt(self.hi)))

    def contained(self, a, b):
        assert Decimal(a) < self.lo <= self.hi < Decimal(b), (self, a, b)

    def __repr__(self):
        return f"[{self.lo}, {self.hi}]"


def exact_contact(theta, gamma, nu, tau):
    n = 1/(theta.exp()-1)
    nt = -n*(n+1)
    p = n/(2*n+1)
    pt = nt/(2*n+1).sq()
    k = gamma*(2*n+1)
    kt = 2*gamma*nt
    eta = (-k*tau).exp()
    etat = -tau*kt*eta
    a = p*(1-eta)
    b = (1-p)*(1-eta)
    at = pt*(1-eta)-p*etat
    bt = -pt*(1-eta)-(1-p)*etat
    A, B = 1-a, 1-b
    c = eta.sqrt()*(-nu*tau).exp()
    r = c/(A*B).sqrt()
    rt = r*(-tau*kt + at/A + bt/B)/2
    rd = -tau*r
    F0 = at.sq()/(a*A)
    F1 = bt.sq()/(b*B)
    C = A*B/(((A+B)/2)*(1-r.sq()))
    alpha = b-a
    alphat = bt-at
    den = 1-eta.sq()-2*eta*alpha.abs()-alpha.sq()-c.sq()*alpha.sq()/(1-c.sq())
    assert den.lo > 0
    upper = (etat.abs()+alphat.abs()).sq()/den
    return F0, F1, C, rt, rd, den, upper


def interval_certificate():
    theta, gamma, nu = I("0.1"), I("1"), I("0.001")
    durations = (I("0.005"), I("0.125"))
    slots = [exact_contact(theta, gamma, nu, tau) for tau in durations]
    # Direct Schur complement of the labelled Bell score, using interval
    # arithmetic throughout, including the derivative of the common rate.
    F = sum((row[0]+row[1])/4 for row in slots)
    A = F + sum(row[2]*row[3].sq()/2 for row in slots)
    B = sum(row[2]*row[3]*row[4]/2 for row in slots)
    D = sum(row[2]*row[4].sq()/2 for row in slots)
    assert D.lo > 0
    Bell = A-B.sq()/D
    slots[0][-1].contained("4.76048", "4.76050")
    slots[1][-1].contained("5.86562", "5.86565")
    Bell.contained("12.22699", "12.22702")
    ratio = Bell/slots[1][-1]
    assert ratio.lo > Decimal("2.08")
    print("Outward decimal intervals (60 significant digits):")
    for tau,row in zip(durations,slots):
        print(f"  duration={tau}: positive denominator={row[-2]}")
        print(f"  classical bound={row[-1]}")
    print(f"  Bell efficient information={Bell}")
    print(f"  Bell / maximum classical bound={ratio}")
    print("PASS: stated finite intervals and strict factor > 2.08 certified.")


def physical_matrix(theta, gamma, nu, tau, w):
    # Existing spectral output implementation uses d=nu*tau. Reparameterize
    # the output derivative rather than substituting the new analytic formula.
    p = contact(theta, gamma*tau, nu*tau)
    rho, (dt, dd) = output_and_derivatives(w, p)
    dd = dd * tau
    L = slds(rho, [dt, dd])
    M = np.array([[np.real(np.trace(rho @ u @ v)) for v in L] for u in L])
    # Compare the independent spectral solution against direct formula
    scale = np.diag([1., tau])
    np.testing.assert_allclose(M, scale@information_matrix(w,p)@scale,
                               rtol=2e-9, atol=1e-10)
    return M


def spectral_check():
    theta, gamma, nu = .1, 1., .001
    ts = [.005,.125]
    M = sum(physical_matrix(theta,gamma,nu,t,.5) for t in ts)/2
    z = -M[0,1]/M[1,1]
    v = np.array([1.,z])
    exact = v @ M @ v
    assert 12.22699 < exact < 12.22702
    np.testing.assert_allclose((M@v)[1],0.,atol=1e-11)
    # Finite two-call design (one of each); explicitly construct the local
    # efficient observable from each spectral SLD and test the derivatives.
    mean = np.zeros(2); variance = 0.
    for t in ts:
        p=contact(theta,gamma*t,nu*t)
        rho,(dt,dd)=output_and_derivatives(.5,p)
        dd *= t
        L=slds(rho,[dt,dd])
        obs = L[0]+z*L[1]
        np.testing.assert_allclose(np.trace(rho@obs),0.,atol=1e-10)
        mean += [np.trace(dt @ obs).real, np.trace(dd @ obs).real]
        variance += np.trace(rho@obs@obs).real
    np.testing.assert_allclose(mean,[2*exact,0.],atol=1e-9)
    np.testing.assert_allclose(variance,2*exact,rtol=1e-9)
    print(f"Spectral labelled Bell SLD check: information={exact:.9f} per call.")


def amortized_checks():
    rng = np.random.default_rng(34725)
    theta, gamma, nu = .1, 1., .001
    for tau in [.005,.125]:
        p=contact(theta, gamma*tau, nu*tau)
        T=np.diag([p.c,p.c,p.eta])
        alpha=p.b-p.a
        at=p.b_t-p.a_t
        etat=-p.a_t-p.b_t
        shift=np.array([0.,0.,alpha])
        den=1-p.eta**2-2*p.eta*abs(alpha)-alpha**2-p.c**2*alpha**2/(1-p.c**2)
        U=(abs(etat)+abs(at))**2/den
        for _ in range(200):
            x=rng.normal(size=3)
            x=x/np.linalg.norm(x)*rng.uniform(0.,.999)
            y=T@x+shift
            H=np.linalg.inv(np.eye(3)-np.outer(x,x))
            K=np.linalg.inv(np.eye(3)-np.outer(y,y))
            b=np.array([0.,0.,etat*x[2]+at])
            D=np.linalg.inv(K)-T@np.linalg.inv(H)@T.T
            direct=np.eye(3)-T@T.T-np.outer(T@x,shift)-np.outer(shift,T@x)-np.outer(shift,shift)
            np.testing.assert_allclose(D,direct,atol=1e-13)
            assert np.linalg.eigvalsh(D).min()>0
            v=np.linalg.solve(H-T.T@K@T,T.T@K@b)
            gain=(T@v+b)@K@(T@v+b)-v@H@v
            predicted=b@np.linalg.solve(D,b)
            np.testing.assert_allclose(gain,predicted,atol=1e-9)
            assert gain<=U+1e-9
    print("400 affine Bloch amortized-completion and increment checks passed.")


def menu_design_check():
    # Numerically reconstruct both active settings at the minimax kink, then
    # choose a randomization probability making the pooled efficient-score
    # derivative vanish. This is independent of the interval Bell certificate.
    theta, nu = .1, .001
    ts = [.005,.125]
    ps = [contact(theta,t,nu*t) for t in ts]
    tangents = [-p.r_t/(p.r_d*t) for p,t in zip(ps,ts)]
    def active(i,z):
        t,p = ts[i],ps[i]
        v = np.array([1.,z*t])
        def g(w):
            return v@information_matrix(w,p)@v
        opt=minimize_scalar(lambda w:-g(w),bounds=(0,1),method="bounded",
                            options={"xatol":1e-13})
        return max((g(0.),0.),(g(1.),1.),(g(opt.x),opt.x))
    z=brentq(lambda z:active(0,z)[0]-active(1,z)[0],*tangents)
    values, weights = zip(active(0,z),active(1,z))
    M=[physical_matrix(theta,1.,nu,t,w) for t,w in zip(ts,weights)]
    slopes=[2*(m[0,1]+m[1,1]*z) for m in M]
    assert slopes[0]>0>slopes[1]
    probability=-slopes[1]/(slopes[0]-slopes[1])
    pooled=probability*M[0]+(1-probability)*M[1]
    eff=pooled[0,0]-pooled[0,1]**2/pooled[1,1]
    np.testing.assert_allclose(values,[eff,eff],rtol=1e-9)
    np.testing.assert_allclose(pooled[0,1]+z*pooled[1,1],0.,atol=1e-11)
    assert eff>12.22
    print(f"Menu-design kink diagnostic: z={z:.8f}, probability={probability:.8f}, optimum={eff:.9f}.")


def limit_checks():
    # At nominal theta, durations are chosen using that value, then derivatives
    # are always computed holding those durations fixed.
    theta, gamma, nu = 1.e-4,1.,.001
    s=np.array([.1,2.5])
    f=s*s/np.expm1(2*s)
    h=np.tanh(s/2)
    k=(1+np.exp(-s))*s*s/(8*np.sinh(s/2)**2)
    limit=f.mean()+k[0]*k[1]/(2*k.sum())*(h[0]-h[1])**2
    mats=[physical_matrix(theta,gamma,nu,t,.5) for t in s*theta/(2*gamma)]
    M=sum(mats)/2
    ef=theta**2*(M[0,0]-M[0,1]**2/M[1,1])
    np.testing.assert_allclose(ef,limit,rtol=2e-4)
    print(f"High-temperature coefficient diagnostic: Bell={limit:.9f}, classical={max(f):.9f}, ratio={limit/max(f):.7f}.")
    # Time-only limit: independently evaluate the fixed-contact calibrated
    # information after shrinking h, with known physical dephasing rate.
    theta=.5
    n=1/np.expm1(theta); nt=-n*(n+1)
    ultimate=max((gamma*nt)**2/(gamma*n),(gamma*nt)**2/(gamma*(n+1)))
    h=.00001
    p=contact(theta,gamma*h,nu*h)
    opt=minimize_scalar(lambda w:-information_matrix(w,p)[0,0],bounds=(0,1),method="bounded")
    rate=max(p.F0,p.F1,-opt.fun)/h
    np.testing.assert_allclose(rate,ultimate,rtol=1e-4)
    print(f"Small-slot time-only rate diagnostic: {rate:.9f} versus limit {ultimate:.9f}.")


if __name__ == "__main__":
    interval_certificate()
    spectral_check()
    amortized_checks()
    menu_design_check()
    limit_checks()
    print("PASS: duration-menu verification.")
