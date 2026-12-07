"""Independent 60-digit FLINT/Arb and exact SymPy verification suite.

Independently cross-checks every algebraic certificate, exact Möbius–Poisson
evaluation, 2000-node circle quadrature, Table 1 sixth-/fourth-root display,
inner-minus-constant Putinar SOS certificate, FLINT-60 branch-and-bound
inner-supremum enclosure, and 65-digit FLINT Newton Euler–Lagrange convergence
benchmark accompanying:

  Yizhe Sun, "Certified Tight Bounds on the Backward-Shift Operator Norm on H^6(D)" (2026).

Note: All numbered theorems in the manuscript (including all five certified rows of
Table 1 in both power and operator-norm columns) are proved end-to-end in Lean 4
(zero sorry, standard axioms only, verified across 5 independent kernels in
3 languages). This script provides independent symbolic and 60-digit ball-arithmetic
cross-checks plus the two numerical comparison rows of Table 1 (inner supremum and
Euler–Lagrange estimate).
"""

from __future__ import annotations

from fractions import Fraction
import json
import sys

import flint
import sympy as sp


# ---------------------------------------------------------------------------
# 1. Exact rational data (matching lean/HardyH6Shift/{Defs,HarmonicSOS,Inner}.lean)
# ---------------------------------------------------------------------------

H6_UB_LAM = Fraction(4088731, 1000000)

H6_HARMONIC_ALPHA: list[Fraction] = [
    Fraction(33023438257, 500000000),
    Fraction(-27462529119, 1000000000),
    Fraction(1315774881, 200000000),
    Fraction(-267562843, 1000000000),
    Fraction(-38021471, 1000000000),
    Fraction(-1297393, 500000000),
]

H6_MON_E = [(0, 0), (1, 0), (2, 0), (0, 2), (3, 0), (1, 2)]
H6_MON_O = [(0, 1), (1, 1), (2, 1), (0, 3)]

H6_DE = [
    Fraction(24830104049, 250000000),
    Fraction(3610798900991871163763, 124150520245000000000),
    Fraction(693608803236288658554573347, 1444319560396748465505200000000000),
    Fraction(983966034691013370095036407386783, 586099438734663916478614478215000000000),
    Fraction(465192160509748219345836904323448254233, 1416911089955059252936852426636967520000000000),
    Fraction(5745503146774606093971472477640772649020704719, 4528366567266093066400114761446174686005715200000000),
]

H6_LE = [
    [Fraction(1, 1), Fraction(0, 1), Fraction(0, 1), Fraction(0, 1), Fraction(0, 1), Fraction(0, 1)],
    [Fraction(-33901067675, 49660208098), Fraction(1, 1), Fraction(0, 1), Fraction(0, 1), Fraction(0, 1), Fraction(0, 1)],
    [Fraction(-26191657419, 124150520245), Fraction(-7027644106963139596515, 14443195603967484655052), Fraction(1, 1), Fraction(0, 1), Fraction(0, 1), Fraction(0, 1)],
    [Fraction(-93174805737, 248301040490), Fraction(-126718341930363067335, 7221597801983742327526), Fraction(-13989291109699263333138435626, 9016914442071752561209453511), Fraction(1, 1), Fraction(0, 1), Fraction(0, 1)],
    [Fraction(24748182793, 397281664784), Fraction(-8810948251702772480673, 28886391207934969310104), Fraction(269527832716821438644499385, 1387217606472577317109146694), Fraction(3835243124293554898746931519488845, 23615184832584320882280873777282792), Fraction(1, 1), Fraction(0, 1)],
    [Fraction(8160879827, 198640832392), Fraction(-68944701395873446988855, 187761542851577300515676), Fraction(17196472255414239351822783485, 27050743326215257683628360533), Fraction(5280589775585857973715285479516945, 5903796208146080220570218444320698), Fraction(-13919455037190868500488075824990504882195, 6047498086626726851495879756204827305029), Fraction(1, 1)],
]

H6_DO = [
    Fraction(28845760147, 1250000000),
    Fraction(34474134230258839, 5999918110576000000000),
    Fraction(71429935606869254685097, 26217579082111847059500000000),
    Fraction(419756474681651767517514661, 357149678034346273425485000000000),
]

H6_LO = [
    [Fraction(1, 1), Fraction(0, 1), Fraction(0, 1), Fraction(0, 1)],
    [Fraction(-120315958465, 230766081176), Fraction(1, 1), Fraction(0, 1), Fraction(0, 1)],
    [Fraction(-115889463920, 374994881911), Fraction(17274707475871600, 103422402690776517), Fraction(1, 1), Fraction(0, 1)],
    [Fraction(-21097618697, 57691520294), Fraction(2601094495789088, 34474134230258839), Fraction(-21661377897681110437797, 71429935606869254685097), Fraction(1, 1)],
]

H6_DEG3_WITNESS_Q = [Fraction(-8, 25), Fraction(1, 1), Fraction(-1, 10), Fraction(1, 20)]

H6_DEG8_WITNESS_Q = [
    Fraction(-1621, 5000),
    Fraction(1, 1),
    Fraction(-1003, 10000),
    Fraction(493, 10000),
    Fraction(7, 5000),
    Fraction(41, 10000),
    Fraction(1, 1000),
    Fraction(3, 5000),
    Fraction(3, 10000),
]

# 4-block facial-reduced Putinar SOS for 2*(407*D(a,r) - 100*N(a)) - ((1-a) + (r-1)^6)
# in (u, t) = (1 - a, r - 1), multipliers: 1, u, u*(1 - u), u*(1 + t)
INNER_PUTINAR_BLOCKS = json.loads(
    '[{"ms":[[0,3],[1,0],[1,1],[1,2],[2,0],[2,1],[3,0]],'
    '"D":[[813,1],[46230,271],[4540181,12328],[15168177304,204308145],[4558555450831,7584088652],[9656802934009275,36468443606648],[908620739452655007,6437868622672850]],'
    '"L":[[[1,1],[0,1],[0,1],[0,1],[0,1],[0,1],[0,1]],'
    '[[693,271],[1,1],[0,1],[0,1],[0,1],[0,1],[0,1]],'
    '[[193,1626],[35797,18492],[1,1],[0,1],[0,1],[0,1],[0,1]],'
    '[[623,813],[8389,15410],[18909146,13620543],[1,1],[0,1],[0,1],[0,1]],'
    '[[-1024,813],[1277,30820],[10239467,13620543],[-2516093698,1896022163],[1,1],[0,1],[0,1]],'
    '[[718,813],[-20903,92460],[640235,4540181],[2389414497,15168177304],[2232911102643,4558555450831],[1,1],[0,1]],'
    '[[215,813],[9341,30820],[-9638281,13620543],[26312899061,30336354608],[-2923457921893,4558555450831],[3992876459986149,6437868622672850],[1,1]]]},'
    '{"ms":[[0,0],[0,1],[1,0],[0,2],[1,1],[2,0]],'
    '"D":[[2168,1],[135795,271],[8195158,45265],[288274807,49170948],[78117686113,1153099228],[9436652563116,78117686113]],'
    '"L":[[[1,1],[0,1],[0,1],[0,1],[0,1],[0,1]],'
    '[[485,271],[1,1],[0,1],[0,1],[0,1],[0,1]],'
    '[[295,542],[2637,45265],[1,1],[0,1],[0,1],[0,1]],'
    '[[285,2168],[240362,135795],[-1610583,16390316],[1,1],[0,1],[0,1]],'
    '[[44,271],[137678,135795],[7867809,8195158],[1650346525,288274807],[1,1],[0,1]],'
    '[[59,2168],[29108,135795],[1958173,16390316],[799060000,288274807],[49262812867,78117686113],[1,1]]]},'
    '{"ms":[[0,0],[0,1],[1,0],[0,2],[1,1],[2,0]],'
    '"D":[[2105,1],[920959,2105],[250248896,920959],[217918497,15640556],[83738615573,581115992],[139249426013545,502431693438]],'
    '"L":[[[1,1],[0,1],[0,1],[0,1],[0,1],[0,1]],'
    '[[3424,2105],[1,1],[0,1],[0,1],[0,1],[0,1]],'
    '[[1172,2105],[72877,920959],[1,1],[0,1],[0,1],[0,1]],'
    '[[-64,421],[1642980,920959],[-10037765,62562224],[1,1],[0,1],[0,1]],'
    '[[121,2105],[1090771,920959],[165428517,250248896],[1079940157,290557996],[1,1],[0,1]],'
    '[[-108,2105],[10634,70843],[263333759,250248896],[-231580859,871673988],[20435064237,83738615573],[1,1]]]},'
    '{"ms":[[0,0],[0,1],[1,0],[0,2],[1,1],[2,0]],'
    '"D":[[3094,1],[3544467,3094],[249816205,1181489],[4209587899,249816205],[2245539743476,12628763697],[584197002524791,2245539743476]],'
    '"L":[[[1,1],[0,1],[0,1],[0,1],[0,1],[0,1]],'
    '[[5801,3094],[1,1],[0,1],[0,1],[0,1],[0,1]],'
    '[[1399,3094],[239257,1181489],[1,1],[0,1],[0,1],[0,1]],'
    '[[1033,3094],[1995845,1181489],[-46049277,249816205],[1,1],[0,1],[0,1]],'
    '[[682,1547],[2405926,3544467],[93073698,249816205],[11124801494,4209587899],[1,1],[0,1]],'
    '[[125,3094],[96569,1181489],[85678951,249816205],[33137703,382689809],[586750435557,2245539743476],[1,1]]]}]'
)


def frac_to_arb(q: Fraction) -> flint.arb:
    return flint.arb(q.numerator) / flint.arb(q.denominator)


def frac_to_sympy(q: Fraction) -> sp.Rational:
    return sp.Rational(q.numerator, q.denominator)


# ---------------------------------------------------------------------------
# Check 1: Degree-6 harmonic polynomial SOS (exact SymPy + FLINT-65)
# ---------------------------------------------------------------------------

def verify_h6_harmonic_sos() -> flint.arb:
    x, y = sp.symbols("x y", real=True)
    w = (x - 1) + sp.I * y
    u6 = sum(frac_to_sympy(ak) * sp.re(sp.expand(w ** (k + 1))) for k, ak in enumerate(H6_HARMONIC_ALPHA))
    assert sp.simplify(u6.subs({x: 1, y: 0})) == 0
    lhs = frac_to_sympy(H6_UB_LAM) * (x**2 + y**2) ** 3 - ((x - 1) ** 2 + y**2) ** 3 - u6

    assert all(d > 0 for d in H6_DE + H6_DO)
    ve = [x**a * y**b for a, b in H6_MON_E]
    vo = [x**a * y**b for a, b in H6_MON_O]
    rhs = sp.Integer(0)
    for j, dj in enumerate(H6_DE):
        lin = sum(frac_to_sympy(H6_LE[i][j]) * ve[i] for i in range(j, len(H6_DE)))
        rhs += frac_to_sympy(dj) * lin**2
    for j, dj in enumerate(H6_DO):
        lin = sum(frac_to_sympy(H6_LO[i][j]) * vo[i] for i in range(j, len(H6_DO)))
        rhs += frac_to_sympy(dj) * lin**2

    residual = sp.expand(lhs - rhs)
    assert residual == 0, f"Nonzero H^6 SOS residual: {residual}"

    flint.ctx.dps = 65
    ub6 = frac_to_arb(H6_UB_LAM)
    ub_norm = ub6 ** (flint.arb(1) / flint.arb(6))
    ub_cap = flint.arb(1264536656320) / flint.arb(10**12)
    assert ub_norm < ub_cap
    min_diag = min(float(d) for d in H6_DE + H6_DO)
    print(f"[PASS 1] H^6 10-square harmonic SOS: exact SymPy residual = 0, min_diag = {min_diag:.6e}")
    print(f"         (4088731/1000000)^(1/6) = {ub_norm.str(35)} < 1.264536656320")
    return ub_norm


# ---------------------------------------------------------------------------
# Check 2: Degree-4 single-square harmonic SOS & golden-ratio sharpness
# ---------------------------------------------------------------------------

def verify_h4_golden_ratio() -> None:
    phi, x, y = sp.symbols("phi x y", real=True)
    lhs = (
        phi * (x**2 + y**2) ** 2
        - ((x - 1) ** 2 + y**2) ** 2
        - ((8 * phi + 4) * (x - 1) - 2 * (phi + 1) * ((x - 1) ** 2 - y**2))
    )
    rhs = (phi - 1) * (x**2 + y**2 + 2 * phi * x - (3 * phi + 1)) ** 2
    rem = sp.rem(sp.Poly(sp.expand(lhs - rhs), phi), sp.Poly(phi**2 - phi - 1, phi))
    assert rem.is_zero, f"Nonzero H^4 SOS remainder: {rem}"

    # Verify attainment by f_4(z) = w_{sqrt(phi/2)}(z) - 1/sqrt(2*phi) in FLINT-65
    flint.ctx.dps = 65
    phi_a = (flint.arb(1) + flint.arb(5).sqrt()) / flint.arb(2)
    a = (phi_a / flint.arb(2)).sqrt()
    c = flint.arb(1) / (flint.arb(2) * phi_a).sqrt()
    # Closed-form norms on |z| = 1 for w_a(z) - c
    num = (flint.arb(1) - a**2) * (flint.arb(1) + a**2)
    den = flint.arb(1) + flint.arb(4) * c**2 + c**4 - flint.arb(4) * a * c * (flint.arb(1) + c**2) + flint.arb(2) * a**2 * c**2
    ratio = num / den
    assert abs(ratio - phi_a) < flint.arb("1e-60")
    print(f"[PASS 2] H^4 single-square SOS: exact mod (phi^2 - phi - 1), sharpness diff < 1e-60")
    print(f"         phi^(1/4) = {(phi_a ** (flint.arb(1) / flint.arb(4))).str(35)}")


# ---------------------------------------------------------------------------
# Check 3: Exact rational Poisson ratios, independent quadrature & bracket
# ---------------------------------------------------------------------------

def poly_mul_q(p: list[Fraction], q: list[Fraction]) -> list[Fraction]:
    r = [Fraction(0)] * (len(p) + len(q) - 1)
    for i, pi in enumerate(p):
        for j, qj in enumerate(q):
            r[i + j] += pi * qj
    return r


def poisson_quad_form_q(a: Fraction, q: list[Fraction]) -> Fraction:
    fwd = Fraction(0)
    acc = Fraction(0)
    for qi in q:
        fwd = qi + a * fwd
        acc += qi * (2 * fwd - qi)
    return acc


def exact_h6_poisson_ratio_q(a: Fraction, c: list[Fraction]) -> Fraction:
    f0 = sum(ck * (a**k) for k, ck in enumerate(c))
    g = [c[0] - f0] + c[1:]
    c3 = poly_mul_q(poly_mul_q(c, c), c)
    g3 = poly_mul_q(poly_mul_q(g, g), g)
    return poisson_quad_form_q(a, g3) / poisson_quad_form_q(a, c3)


def verify_mobius_witnesses_and_bracket(ub_norm: flint.arb) -> flint.arb:
    a = Fraction(9, 10)
    r3 = exact_h6_poisson_ratio_q(a, H6_DEG3_WITNESS_Q)
    r8 = exact_h6_poisson_ratio_q(a, H6_DEG8_WITNESS_Q)
    assert r3 > Fraction(408720971, 10**8)
    assert r8 > Fraction(4087914116330, 10**12)

    flint.ctx.dps = 65
    r3_a = frac_to_arb(r3)
    r8_a = frac_to_arb(r8)
    lb_norm = r8_a ** (flint.arb(1) / flint.arb(6))
    lb_floor = flint.arb(1264494546052) / flint.arb(10**12)
    assert lb_norm > lb_floor

    # Independent 2000-node trapezoidal circle quadrature on |z| = 1 for f_8
    # (exploiting conjugate symmetry f_8(conj z) = conj(f_8(z)); pole at z = -10/9 gives < 1e-55)
    n_quad = 2000
    half = n_quad // 2
    a_c = flint.acb(flint.arb(9) / flint.arb(10))
    cs = [flint.acb(frac_to_arb(ck)) for ck in H6_DEG8_WITNESS_Q]
    f0_c = sum((cs[k] * (a_c**k) for k in range(len(cs))), flint.acb(0))
    sum_f6 = flint.arb(0)
    sum_bf6 = flint.arb(0)
    two_pi = flint.arb(2) * flint.arb.pi()
    for j in range(half + 1):
        weight = flint.arb(1) if (j == 0 or j == half) else flint.arb(2)
        theta = two_pi * flint.arb(j) / flint.arb(n_quad)
        z = flint.acb(theta.cos(), theta.sin())
        w = (z + a_c) / (flint.acb(1) + a_c * z)
        val = flint.acb(0)
        for ck in reversed(cs):
            val = val * w + ck
        sum_f6 += weight * (abs(val) ** 6)
        sum_bf6 += weight * (abs((val - f0_c) / z) ** 6)
    quad_ratio = sum_bf6 / sum_f6
    quad_diff = abs(quad_ratio - r8_a)
    assert quad_diff < flint.arb("1e-55"), f"Quadrature mismatch: {quad_diff}"

    rel_width = (ub_norm - lb_norm) / lb_norm
    assert rel_width < flint.arb(334) / flint.arb(10**7)
    print(f"[PASS 3] Exact Möbius–Poisson witnesses at a = 9/10:")
    print(f"         deg-3 ratio = {r3_a.str(30)} (> 4.08720971)")
    print(f"         deg-8 ratio = {r8_a.str(35)} (> 4.087914116330)")
    print(f"         2000-node FLINT-65 circle quadrature diff = {quad_diff.str(10)}")
    print(f"         deg-8 norm  = {lb_norm.str(35)} (> 1.264494546052)")
    print(f"         rel bracket = {(rel_width * flint.arb(100)).str(12)}% (< 0.00334%)")
    # Verify Table 1 sixth-root bounds for deg-3 witness, 407/100 ceiling, and inner supremum
    r3_norm = r3_a ** (flint.arb(1) / flint.arb(6))
    assert r3_norm > flint.arb("1.2644582")
    ceil_norm = (flint.arb(407) / flint.arb(100)) ** (flint.arb(1) / flint.arb(6))
    assert ceil_norm < flint.arb("1.2635694")
    print(f"         deg-3 norm  = {r3_norm.str(15)} (> 1.2644582)")
    print(f"         (407/100)^(1/6) = {ceil_norm.str(15)} (< 1.2635694)")
    return r8_a


# ---------------------------------------------------------------------------
# Check 4: Global 4-block facial-reduced Putinar SOS for I - c ceiling < 407/100
# ---------------------------------------------------------------------------

def verify_inner_putinar_sos() -> None:
    u, t = sp.symbols("u t", real=True)
    a = 1 - u
    r = 1 + t
    num = (1 - a**2) * (1 + 4 * a**2 + a**4)
    den = (
        1 + 9 * r**2 + 9 * r**4 + r**6
        - 6 * a * r * (1 + 3 * r**2 + r**4)
        + 6 * a**2 * r**2 * (1 + r**2)
        - 2 * a**3 * r**3
    )
    target = sp.expand(2 * (407 * den - 100 * num) - (u + t**6))
    multipliers = [sp.Integer(1), u, u * (1 - u), u * (1 + t)]

    sos_sum = sp.Integer(0)
    total_squares = 0
    min_diag = None
    for mult, blk in zip(multipliers, INNER_PUTINAR_BLOCKS):
        ms = blk["ms"]
        ds = [sp.Rational(n, d) for n, d in blk["D"]]
        ls = [[sp.Rational(n, d) for n, d in row] for row in blk["L"]]
        assert all(dv > 0 for dv in ds)
        total_squares += len(ds)
        for dv in ds:
            f_dv = float(dv)
            if min_diag is None or f_dv < min_diag:
                min_diag = f_dv
        mon_vec = [u**p * t**q for p, q in ms]
        blk_poly = sp.Integer(0)
        for j, dj in enumerate(ds):
            lin = sum(ls[i][j] * mon_vec[i] for i in range(j, len(ds)))
            blk_poly += dj * lin**2
        sos_sum += mult * blk_poly

    residual = sp.expand(target - sos_sum)
    assert residual == 0, f"Nonzero Putinar SOS residual: {residual}"
    print(f"[PASS 4] Inner-minus-constant Putinar SOS: 4 blocks, {total_squares} squares, exact SymPy residual = 0")
    print(f"         min_diag = {min_diag:.6f}; certifies ||B(I-c)||_6^6 / ||I-c||_6^6 < 407/100 globally")


# ---------------------------------------------------------------------------
# Check 5: FLINT-60 interval branch-and-bound enclosure of exact inner supremum
# ---------------------------------------------------------------------------

def inner_ratio_arb(a: flint.arb, r: flint.arb) -> flint.arb:
    num = (flint.arb(1) - a**2) * (flint.arb(1) + flint.arb(4) * a**2 + a**4)
    den = (
        flint.arb(1)
        + flint.arb(9) * r**2
        + flint.arb(9) * r**4
        + r**6
        - flint.arb(6) * a * r * (flint.arb(1) + flint.arb(3) * r**2 + r**4)
        + flint.arb(6) * a**2 * r**2 * (flint.arb(1) + r**2)
        - flint.arb(2) * a**3 * r**3
    )
    return num / den


def verify_inner_supremum_flint(r8_a: flint.arb) -> None:
    flint.ctx.dps = 60

    # Certified lower bound at the 35-digit global maximizer
    a_star = flint.arb("0.91465669206010452605004763986302045")
    r_star = flint.arb("0.39309918379137242907048989615487725")
    lb = inner_ratio_arb(a_star, r_star)
    # Target certified upper bound M within 1e-12 of the global maximizer
    m_ub = flint.arb("4.062074260184")
    assert lb < m_ub

    def make_ball(lo: flint.arb, hi: flint.arb) -> flint.arb:
        return lo.union(hi)

    # First certify M*D(a, r) - N(a) >= 4*D(a, r) - N(a) > 0 for all a in [0, 1], r >= 2
    # using exact Bernstein-in-a + v = r - 2 >= 0.
    a_s, r_s, x_s, y_s, v_s, u_s, t_s = sp.symbols("a_s r_s x_s y_s v_s u_s t_s", real=True)
    den_s = (
        1 + 9 * r_s**2 + 9 * r_s**4 + r_s**6
        - 6 * a_s * r_s * (1 + 3 * r_s**2 + r_s**4)
        + 6 * a_s**2 * r_s**2 * (1 + r_s**2)
        - 2 * a_s**3 * r_s**3
    )
    num_s = (1 - a_s**2) * (1 + 4 * a_s**2 + a_s**4)
    tail_bern = sp.Poly(
        sp.expand(sp.cancel((x_s + y_s) ** 6 * (4 * den_s - num_s).subs({a_s: x_s / (x_s + y_s), r_s: 2 + v_s}))),
        x_s,
        y_s,
        v_s,
    )
    assert all(c >= 0 for c in tail_bern.coeffs()) and any(c > 0 for c in tail_bern.coeffs())

    # Second, certify 4*D(1-u, 1+t) - N(1-u) = 4*t^6 + u*Q(u, t) >= 0 on the dyadic corner
    # a in [15/16, 1], r in [7/8, 9/8] (u in [0, 1/16], t in [-1/8, 1/8]), subdivided in t.
    p_corner = sp.expand((4 * den_s - num_s).subs({a_s: 1 - u_s, r_s: 1 + t_s}))
    q_corner = sp.Poly(sp.simplify((p_corner - 4 * t_s**6) / u_s), u_s, t_s)

    def arb_pow_nat(x: flint.arb, n: int) -> flint.arb:
        res = flint.arb(1)
        for _ in range(int(n)):
            res = res * x
        return res

    def eval_poly2(poly: sp.Poly, x_b: flint.arb, y_b: flint.arb) -> flint.arb:
        acc = flint.arb(0)
        for (px, py), coeff in poly.terms():
            acc += flint.arb(int(coeff)) * arb_pow_nat(x_b, px) * arb_pow_nat(y_b, py)
        return acc

    u_corner = make_ball(flint.arb(0), flint.arb(1) / flint.arb(16))
    for k in range(8):
        tk0 = -flint.arb(1) / flint.arb(8) + flint.arb(k) / flint.arb(32)
        tk1 = -flint.arb(1) / flint.arb(8) + flint.arb(k + 1) / flint.arb(32)
        assert eval_poly2(q_corner, u_corner, make_ball(tk0, tk1)) > flint.arb(0)

    # Third, certify P(a, r) = m_ub * D(a, r) - N(a) >= 0 on the remaining compact set
    # ([0, 1] x [0, 2]) \ ([15/16, 1] x [7/8, 9/8]) via division-free polynomial B&B!
    def poly_lb(a0: flint.arb, a1: flint.arb, r0: flint.arb, r1: flint.arb) -> flint.arb:
        ab = make_ball(a0, a1)
        rb = make_ball(r0, r1)
        am = (a0 + a1) / flint.arb(2)
        rm = (r0 + r1) / flint.arb(2)
        ra = (a1 - a0) / flint.arb(2)
        rr = (r1 - r0) / flint.arb(2)
        num_m = (flint.arb(1) - am**2) * (flint.arb(1) + flint.arb(4) * am**2 + am**4)
        den_m = (
            flint.arb(1)
            + flint.arb(9) * rm**2
            + flint.arb(9) * rm**4
            + rm**6
            - flint.arb(6) * am * rm * (flint.arb(1) + flint.arb(3) * rm**2 + rm**4)
            + flint.arb(6) * am**2 * rm**2 * (flint.arb(1) + rm**2)
            - flint.arb(2) * am**3 * rm**3
        )
        pm = m_ub * den_m - num_m
        dnum_da = flint.arb(6) * ab * (flint.arb(1) - flint.arb(2) * ab**2 - ab**4)
        dden_da = (
            -flint.arb(6) * rb * (flint.arb(1) + flint.arb(3) * rb**2 + rb**4)
            + flint.arb(12) * ab * rb**2 * (flint.arb(1) + rb**2)
            - flint.arb(6) * ab**2 * rb**3
        )
        dden_dr = (
            flint.arb(18) * rb
            + flint.arb(36) * rb**3
            + flint.arb(6) * rb**5
            - flint.arb(6) * ab * (flint.arb(1) + flint.arb(9) * rb**2 + flint.arb(5) * rb**4)
            + flint.arb(12) * ab**2 * rb * (flint.arb(1) + flint.arb(2) * rb**2)
            - flint.arb(6) * ab**3 * rb**2
        )
        dp_da = m_ub * dden_da - dnum_da
        dp_dr = m_ub * dden_dr
        # Rigorous monotonicity reduction for minimizing P(a, r)
        a_lo, a_hi = a0, a1
        r_lo, r_hi = r0, r1
        if dp_da > flint.arb(0):
            a_hi = a0
        elif dp_da < flint.arb(0):
            a_lo = a1
        if dp_dr > flint.arb(0):
            r_hi = r0
        elif dp_dr < flint.arb(0):
            r_lo = r1
        am_r = (a_lo + a_hi) / flint.arb(2)
        rm_r = (r_lo + r_hi) / flint.arb(2)
        ra_r = (a_hi - a_lo) / flint.arb(2)
        rr_r = (r_hi - r_lo) / flint.arb(2)
        num_r = (flint.arb(1) - am_r**2) * (flint.arb(1) + flint.arb(4) * am_r**2 + am_r**4)
        den_r = (
            flint.arb(1)
            + flint.arb(9) * rm_r**2
            + flint.arb(9) * rm_r**4
            + rm_r**6
            - flint.arb(6) * am_r * rm_r * (flint.arb(1) + flint.arb(3) * rm_r**2 + rm_r**4)
            + flint.arb(6) * am_r**2 * rm_r**2 * (flint.arb(1) + rm_r**2)
            - flint.arb(2) * am_r**3 * rm_r**3
        )
        pr = m_ub * den_r - num_r
        # First-order centered-form lower bound
        lb1 = pr - abs(dp_da) * ra_r - abs(dp_dr) * rr_r
        if lb1 > flint.arb(0):
            return lb1
        # Second-order Taylor lower bound (quadratic convergence near stationary points):
        # P(x) >= P(m) - |grad P(m)|·r - (1/2) (|H_aa| r_a^2 + 2|H_ar| r_a r_r + |H_rr| r_r^2)
        g_a_m = m_ub * (
            -flint.arb(6) * rm_r * (flint.arb(1) + flint.arb(3) * rm_r**2 + rm_r**4)
            + flint.arb(12) * am_r * rm_r**2 * (flint.arb(1) + rm_r**2)
            - flint.arb(6) * am_r**2 * rm_r**3
        ) - flint.arb(6) * am_r * (flint.arb(1) - flint.arb(2) * am_r**2 - am_r**4)
        g_r_m = m_ub * (
            flint.arb(18) * rm_r
            + flint.arb(36) * rm_r**3
            + flint.arb(6) * rm_r**5
            - flint.arb(6) * am_r * (flint.arb(1) + flint.arb(9) * rm_r**2 + flint.arb(5) * rm_r**4)
            + flint.arb(12) * am_r**2 * rm_r * (flint.arb(1) + flint.arb(2) * rm_r**2)
            - flint.arb(6) * am_r**3 * rm_r**2
        )
        ab_r = make_ball(a_lo, a_hi)
        rb_r = make_ball(r_lo, r_hi)
        h_aa = m_ub * (
            flint.arb(12) * rb_r**2 * (flint.arb(1) + rb_r**2) - flint.arb(12) * ab_r * rb_r**3
        ) - flint.arb(6) * (flint.arb(1) - flint.arb(6) * ab_r**2 - flint.arb(5) * ab_r**4)
        h_ar = m_ub * (
            -flint.arb(6) * (flint.arb(1) + flint.arb(9) * rb_r**2 + flint.arb(5) * rb_r**4)
            + flint.arb(24) * ab_r * rb_r * (flint.arb(1) + flint.arb(2) * rb_r**2)
            - flint.arb(18) * ab_r**2 * rb_r**2
        )
        h_rr = m_ub * (
            flint.arb(18)
            + flint.arb(108) * rb_r**2
            + flint.arb(30) * rb_r**4
            - flint.arb(6) * ab_r * (flint.arb(18) * rb_r + flint.arb(20) * rb_r**3)
            + flint.arb(12) * ab_r**2 * (flint.arb(1) + flint.arb(6) * rb_r**2)
            - flint.arb(12) * ab_r**3 * rb_r
        )
        # If strictly convex on the box (H_aa > 0 and det(H) > 0), also use exact quadratic lower bound
        # P(x) >= P(m) - (1/2) grad(m)^T H_min^{-1} grad(m) via minimal eigenvalue lambda_min:
        quad_rem = (
            abs(h_aa) * ra_r * ra_r + flint.arb(2) * abs(h_ar) * ra_r * rr_r + abs(h_rr) * rr_r * rr_r
        ) / flint.arb(2)
        lb2 = pr - abs(g_a_m) * ra_r - abs(g_r_m) * rr_r - quad_rem
        if lb2 > flint.arb(0):
            return lb2
        det_h = h_aa * h_rr - h_ar * h_ar
        if h_aa > flint.arb(0) and h_rr > flint.arb(0) and det_h > flint.arb(0):
            tr_h = h_aa + h_rr
            disc = (h_aa - h_rr) * (h_aa - h_rr) + flint.arb(4) * h_ar * h_ar
            lam_min = (tr_h - disc.sqrt()) / flint.arb(2)
            if lam_min > flint.arb(0):
                lb3 = pr - (g_a_m * g_a_m + g_r_m * g_r_m) / (flint.arb(2) * lam_min)
                if lb3 > flint.arb(0):
                    return lb3
        return lb2

    a_strip_min = flint.arb(15) / flint.arb(16)
    r_strip_min = flint.arb(7) / flint.arb(8)
    r_strip_max = flint.arb(9) / flint.arb(8)
    stack: list[tuple[flint.arb, flint.arb, flint.arb, flint.arb]] = []
    for i in range(4):
        for j in range(4):
            stack.append((
                flint.arb(i) / flint.arb(4),
                flint.arb(i + 1) / flint.arb(4),
                flint.arb(j) / flint.arb(2),
                flint.arb(j + 1) / flint.arb(2),
            ))

    splits = 0
    while stack:
        a0, a1, r0, r1 = stack.pop()
        if a0 >= a_strip_min and r0 >= r_strip_min and r1 <= r_strip_max:
            continue
        if poly_lb(a0, a1, r0, r1) > flint.arb(0):
            continue
        splits += 1
        if splits > 5000:
            raise AssertionError(f"B&B did not certify box {[float(a0), float(a1), float(r0), float(r1)]}")
        if float(a1 - a0) >= float(r1 - r0):
            am = (a0 + a1) / flint.arb(2)
            stack.append((a0, am, r0, r1))
            stack.append((am, a1, r0, r1))
        else:
            rm = (r0 + r1) / flint.arb(2)
            stack.append((a0, a1, r0, rm))
            stack.append((a0, a1, rm, r1))

    gap_lb = float((r8_a - m_ub).lower())
    assert gap_lb > 0.025839
    inner_norm_lb = lb ** (flint.arb(1) / flint.arb(6))
    inner_norm_ub = m_ub ** (flint.arb(1) / flint.arb(6))
    assert abs(inner_norm_lb - flint.arb("1.26315887")) < flint.arb("1e-8")
    assert abs(inner_norm_ub - flint.arb("1.26315887")) < flint.arb("1e-8")
    # Truncate lower bound downward to 6 decimal places (never round a lower bound upward)
    gap_trunc = int(gap_lb * 1_000_000) / 1_000_000
    print(f"[PASS 5] FLINT-60 inner-minus-constant supremum enclosure ({splits} division-free B&B splits):")
    print(f"         sup N(a)/D(a,r) in [{float(lb.lower()):.13f}, {float(m_ub.upper()):.13f}] (< 4.07)")
    print(f"         sup^(1/6)       in [{float(inner_norm_lb.lower()):.10f}, {float(inner_norm_ub.upper()):.10f}] (approx 1.26315887)")
    print(f"         attained near (a*, r*) = (0.91465669..., 0.39309918...), gap below f_8: > {gap_trunc:.6f} ({gap_lb:.9f})")


# ---------------------------------------------------------------------------
# Check 6: Pure-FLINT 65-digit Newton Euler–Lagrange benchmark (K = 32 -> 44)
# ---------------------------------------------------------------------------

def solve_euler_lagrange_flint(K: int, a_q: Fraction = Fraction(9, 10), dps: int = 65) -> tuple[flint.arb, flint.arb]:
    """Pure-FLINT Newton solver for the H^6 backward-shift Euler–Lagrange extremal in degree-K Möbius basis."""
    flint.ctx.dps = dps
    a = frac_to_arb(a_q)
    a_pows = [flint.arb(1)]
    for _ in range(2 * K):
        a_pows.append(a_pows[-1] * a)

    # Warm start directly from the certified degree-8 witness normalized to f(0) = 1
    f0_init = sum((frac_to_arb(ck) * a_pows[k] for k, ck in enumerate(H6_DEG8_WITNESS_Q)), flint.arb(0))
    c_free = [flint.arb(0)] * K
    for k in range(1, min(len(H6_DEG8_WITNESS_Q), K + 1)):
        c_free[k - 1] = frac_to_arb(H6_DEG8_WITNESS_Q[k]) / f0_init

    def pqt(q: list[flint.arb]) -> list[flint.arb]:
        m = len(q)
        fwd = [flint.arb(0)] * m
        fwd[0] = q[0]
        for i in range(1, m):
            fwd[i] = q[i] + a * fwd[i - 1]
        bwd = [flint.arb(0)] * m
        bwd[-1] = q[-1]
        for i in range(m - 2, -1, -1):
            bwd[i] = q[i] + a * bwd[i + 1]
        return [fwd[i] + bwd[i] - q[i] for i in range(m)]

    def pmul(p: list[flint.arb], q: list[flint.arb]) -> list[flint.arb]:
        r = [flint.arb(0)] * (len(p) + len(q) - 1)
        for i, pi in enumerate(p):
            for j, qj in enumerate(q):
                r[i + j] += pi * qj
        return r

    def shift_ek(u: list[flint.arb], k: int) -> list[flint.arb]:
        out = [flint.arb(0)] * (len(u) + K)
        ak = a_pows[k]
        for i, ui in enumerate(u):
            out[i + k] += ui
            out[i] -= ak * ui
        return out

    lam = flint.arb(0)
    gn = flint.arb(1)
    for _ in range(8):
        # Use exact midpoints for each Newton iterate (prevents interval wrapping across iterations)
        c_free = [flint.arb(x.mid()) for x in c_free]
        c0 = flint.arb(1) - sum((c_free[k] * a_pows[k + 1] for k in range(K)), flint.arb(0))
        c = [c0] + c_free
        gp = [c0 - flint.arb(1)] + c_free
        p2 = pmul(c, c)
        p3 = pmul(p2, c)
        g2 = pmul(gp, gp)
        g3 = pmul(g2, gp)
        vd = pqt(p3)
        vn = pqt(g3)
        D = sum((p3[i] * vd[i] for i in range(len(p3))), flint.arb(0))
        N = sum((g3[i] * vn[i] for i in range(len(g3))), flint.arb(0))
        lam = N / D

        p2e = [shift_ek(p2, k) for k in range(1, K + 1)]
        g2e = [shift_ek(g2, k) for k in range(1, K + 1)]
        dd = [sum((p2e[k][i] * vd[i] for i in range(len(vd))), flint.arb(0)) for k in range(K)]
        dn = [sum((g2e[k][i] * vn[i] for i in range(len(vn))), flint.arb(0)) for k in range(K)]
        grad = [dn[k] - lam * dd[k] for k in range(K)]
        gn = flint.arb(0)
        for g_val in grad:
            gn = gn.max(abs(g_val))
        if gn < flint.arb("1e-45"):
            break

        tp2e = [pqt(p2e[k]) for k in range(K)]
        tg2e = [pqt(g2e[k]) for k in range(K)]
        sp_v = [sum((c[i] * vd[i + m] for i in range(len(c))), flint.arb(0)) for m in range(2 * K + 1)]
        sg_v = [sum((gp[i] * vn[i + m] for i in range(len(gp))), flint.arb(0)) for m in range(2 * K + 1)]
        H = flint.arb_mat(K, K)
        for r in range(K):
            kr = r + 1
            for col in range(r, K):
                kc = col + 1
                hn = flint.arb(3) * sum((g2e[r][i] * tg2e[col][i] for i in range(len(vn))), flint.arb(0)) + flint.arb(2) * (
                    sg_v[kr + kc] - a_pows[kr] * sg_v[kc] - a_pows[kc] * sg_v[kr] + a_pows[kr + kc] * sg_v[0]
                )
                hd = flint.arb(3) * sum((p2e[r][i] * tp2e[col][i] for i in range(len(vd))), flint.arb(0)) + flint.arb(2) * (
                    sp_v[kr + kc] - a_pows[kr] * sp_v[kc] - a_pows[kc] * sp_v[kr] + a_pows[kr + kc] * sp_v[0]
                )
                base = hn - lam * hd
                H[r, col] = base - (flint.arb(6) / D) * dd[r] * grad[col]
                if r != col:
                    H[col, r] = base - (flint.arb(6) / D) * dd[col] * grad[r]
        rhs = flint.arb_mat(K, 1, [-x for x in grad])
        step = H.solve(rhs)
        c_free = [c_free[k] + step[k, 0] for k in range(K)]
    return lam, gn


def verify_euler_lagrange_flint() -> None:
    lam32, gn32 = solve_euler_lagrange_flint(32, Fraction(9, 10), dps=65)
    lam44, gn44 = solve_euler_lagrange_flint(44, Fraction(9, 10), dps=65)
    assert gn32 < flint.arb("1e-45") and gn44 < flint.arb("1e-45")
    diff = abs(lam44 - lam32)
    assert diff < flint.arb("1e-21"), f"EL K=32->44 diff too large: {diff}"
    norm44 = lam44 ** (flint.arb(1) / flint.arb(6))
    assert abs(lam44 - flint.arb("4.087915499945664553425")) < flint.arb("1e-20")
    assert abs(norm44 - flint.arb("1.264494617383279358369")) < flint.arb("1e-20")
    print(f"[PASS 6] Pure-FLINT 65-digit Euler–Lagrange convergence (a = 9/10, K = 32 -> 44):")
    print(f"         K=44 ||B||_6^6 = {lam44.str(26)} (|grad| < 1e-45, |K44-K32| = {diff.str(8)})")
    print(f"         K=44 ||B||_6   = {norm44.str(26)}")


def main() -> int:
    print("=== H^6(D) Backward-Shift Operator Norm: Independent FLINT-65 & SymPy Suite ===")
    ub_norm = verify_h6_harmonic_sos()
    verify_h4_golden_ratio()
    r8_a = verify_mobius_witnesses_and_bracket(ub_norm)
    verify_inner_putinar_sos()
    verify_inner_supremum_flint(r8_a)
    verify_euler_lagrange_flint()
    print("=== ALL 6 CHECKS PASSED ===")
    return 0


if __name__ == "__main__":
    sys.exit(main())
