#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0
"""
Zero-Shared-Code Independent Exact Verifier for:
  "Repeated-Root Vandermonde-Cyclotomic Towers, First Tier-6 Lower Bounds (33 <= k <= 64),
   and Euclidean Spectral-Width Barriers for Erdos Problem #142"

Author: Alexander Stephen Donahue (ORCID: 0009-0006-8168-9648)
Affiliation: Independent Researcher, Spokane, Washington, USA

COMPLETELY INDEPENDENT ALGORITHMS (zero imports from verify.py, zero floats):
  1. Big-integer repeated-squaring binary search ceiling/floor for log_2 (no atanh series!).
  2. Explicit 33-fold iterative finite differencing for all 189,847 Delta^{33} rays!
  3. Direct brute-force codeword enumeration of Rankin codes C_{k,D,p} (no Gaussian elimination!).
  4. Explicit 3-variable sparse polynomial ring expansion in Q[x, y, t] verifying
     P_1(x)*Q_1 + P_2(y)*Q_2 + P_3(2y-x)*Q_3 + ((x-y)t - 1)*Q_4 == 1 identically on A = {0, 1, 3, 4}!
  5. Direct basis orthogonality checks (evaluating dual W against 1..i^D and (-1)^i * i^r and
     cyclotomic trace bases) plus exact rational circulant solve Q(E) u = a!
  6. 6 independent blind adversarial negative controls!
"""
import argparse
import copy
import json
import os
import time
from fractions import Fraction as Fr
from itertools import combinations, product
from math import gcd


# ==============================================================================
# INDEPENDENT BIG-INTEGER REPEATED-SQUARING EXACT LOG2 UPPER BOUND (ZERO ATANH!)
# ==============================================================================
def exact_log2_upper_squaring(num: int, den: int, bits: int = 44) -> Fr:
    """
    Rigorous exact rational UPPER bound on log_2(num/den) for num >= den > 0
    using pure integer repeated squaring (zero atanh, zero floats).
    Produces integer k_int such that (num/den)^(2^bits) < 2^(k_int), hence log_2(num/den) < k_int / 2^bits.
    """
    if num < den or den <= 0:
        raise ValueError("Invalid domain for log2 upper bound")
    if num == den:
        return Fr(0)
    # Integer part e such that 1 <= (num/den)/2^e < 2
    e = 0
    n, d = num, den
    while n >= 2 * d:
        d *= 2
        e += 1
    # Maintain strict rational upper bound y_top = Y / M >= m, where M = 2^88
    M = 1 << 88
    # Initial ceiling: Y = ceil(n * M / d)
    Y = (n * M + d - 1) // d
    frac_bits = 0
    for _ in range(bits):
        # Square upper bound: (Y/M)^2 <= ceil(Y^2 / M) / M
        Y2 = (Y * Y + M - 1) // M
        frac_bits <<= 1
        if Y2 >= 2 * M:
            # Divide by 2, rounding UP
            Y = (Y2 + 1) // 2
            frac_bits += 1
        else:
            Y = Y2
    # Add +1 ULP to guarantee strict upper bound
    return Fr(e * (1 << bits) + frac_bits + 1, 1 << bits)


def exact_ln_bounds_mercator(x: Fr, n_terms: int = 30):
    """Independent ln(x) bounds using x = (3/2)^k * r or 2^e * m with alternating Taylor on m in [1, 4/3]."""
    # Use identity ln(4) = 2*ln(2) and ln(2) = ln(4/3) + ln(3/2), where for u in (0, 1/2],
    # ln(1+u) = sum_{j>=1} (-1)^{j-1} u^j / j is strictly alternating!
    def ln_1_plus_u(u: Fr, N: int):
        # Even N gives lower bound, odd N gives upper bound
        s = Fr(0)
        p = u
        for j in range(1, N + 1):
            if j % 2 == 1:
                s += p / j
            else:
                s -= p / j
            p *= u
        return s

    if x == Fr(4):
        # ln(4) = 2 * (ln(1 + 1/3) + ln(1 + 1/2))
        lo = 2 * (ln_1_plus_u(Fr(1, 3), 2 * n_terms) + ln_1_plus_u(Fr(1, 2), 2 * n_terms))
        hi = 2 * (ln_1_plus_u(Fr(1, 3), 2 * n_terms + 1) + ln_1_plus_u(Fr(1, 2), 2 * n_terms + 1))
        return lo, hi
    raise ValueError("Unsupported argument for independent Mercator ln")


# ==============================================================================
# INDEPENDENT POLYNOMIAL RING HELPERS & EXPLICIT MOBIUS CYCLOTOMIC CONSTRUCTION
# ==============================================================================
def convolve_z(a, b):
    out = [0] * (len(a) + len(b) - 1)
    for i in range(len(a)):
        ai = a[i]
        if ai:
            for j in range(len(b)):
                out[i + j] += ai * b[j]
    return out


def div_exact_z(num, den):
    rem = list(num)
    while len(rem) > 1 and rem[-1] == 0:
        rem.pop()
    dq = len(den) - 1
    if len(rem) - 1 < dq:
        if any(rem):
            raise ValueError("Non-exact division")
        return [0]
    q = [0] * (len(rem) - dq)
    for i in range(len(q) - 1, -1, -1):
        if rem[i + dq] % den[dq] != 0:
            raise ValueError("Non-integer quotient")
        c = rem[i + dq] // den[dq]
        q[i] = c
        for j in range(dq + 1):
            rem[i + j] -= c * den[j]
    if any(rem):
        raise ValueError("Non-zero remainder")
    return q


def mobius(n):
    t = n
    cnt = 0
    d = 2
    while d * d <= t:
        if t % d == 0:
            t //= d
            if t % d == 0:
                return 0
            cnt += 1
        d += 1
    if t > 1:
        cnt += 1
    return -1 if cnt % 2 == 1 else 1


def phi_poly_mobius(n):
    num = [1]
    den = [1]
    for d in range(1, n + 1):
        if n % d == 0:
            mu = mobius(n // d)
            fac = [0] * (d + 1)
            fac[0] = -1
            fac[d] = 1
            if mu == 1:
                num = convolve_z(num, fac)
            elif mu == -1:
                den = convolve_z(den, fac)
    return div_exact_z(num, den)


def poly_eval_mod_p(coeffs, x, p):
    acc = 0
    for c in reversed(coeffs):
        acc = (acc * x + c) % p
    return acc


def has_no_common_root_with_phi_p(H, p):
    """Independent coprimality check: since Phi_p is irreducible over Q, Phi_p | H iff remainder of H mod Phi_p is 0!"""
    Phi = [1] * p
    rem = [Fr(c) for c in H]
    while len(rem) >= p:
        fac = rem[-1]
        sh = len(rem) - p
        for j in range(p):
            rem[sh + j] -= fac * Phi[j]
        rem.pop()
    return any(x != 0 for x in rem)


# ==============================================================================
# INDEPENDENT 3-VARIABLE POLYNOMIAL RING Q[x, y, t] FOR WEAK NULLSTELLENSATZ
# ==============================================================================
Polynomial = dict[tuple[int, int, int], Fr]


def mv_add(P, Q, sign=1):
    R = dict(P)
    for mon, c in Q.items():
        nv = R.get(mon, Fr(0)) + sign * c
        if nv == 0:
            R.pop(mon, None)
        else:
            R[mon] = nv
    return R


def mv_mul(P, Q):
    R: Polynomial = {}
    for (a1, b1, c1), v1 in P.items():
        for (a2, b2, c2), v2 in Q.items():
            k = (a1 + a2, b1 + b2, c1 + c2)
            nv = R.get(k, Fr(0)) + v1 * v2
            if nv == 0:
                R.pop(k, None)
            else:
                R[k] = nv
    return R


def mv_scale(P, s):
    if s == 0:
        return {}
    return {k: v * s for k, v in P.items()}


def mv_var(idx):
    # 0 -> x, 1 -> y, 2 -> t
    m = [0, 0, 0]
    m[idx] = 1
    return {tuple(m): Fr(1)}


def mv_const(v):
    return {(0, 0, 0): Fr(v)} if v != 0 else {}


def verify_explicit_nullstellensatz_identity(A):
    """
    EXPLICITLY construct polynomials Q1, Q2, Q3, Q4 in Q[x, y, t] and expand
      P_A(x)*Q1 + P_A(y)*Q2 + P_A(2y-x)*Q3 + ((x-y)*t - 1)*Q4
    monomial-by-monomial to verify it equals {(0,0,0): 1} IDENTICALLY in Q[x, y, t]!
    """
    X, Y, T = mv_var(0), mv_var(1), mv_var(2)
    twoY_minus_X = mv_add(mv_scale(Y, 2), X, sign=-1)

    def build_PA(expr):
        res = mv_const(1)
        for u in A:
            res = mv_mul(res, mv_add(expr, mv_const(-u)))
        return res

    def build_La(expr, a):
        res = mv_const(1)
        den = 1
        for u in A:
            if u != a:
                res = mv_mul(res, mv_add(expr, mv_const(-u)))
                den *= (a - u)
        return mv_scale(res, Fr(1, den)), den

    P1 = build_PA(X)
    P2 = build_PA(Y)
    P3 = build_PA(twoY_minus_X)
    P4 = mv_add(mv_mul(mv_add(X, Y, sign=-1), T), mv_const(-1))

    # Helper: for any polynomial f(x, y) vanishing at (a, b), write f(x, y) = (x - a)*g1(x, y) + (y - b)*g2(y)!
    # Since f(x, y) = [f(x, y) - f(a, y)] + [f(a, y) - f(a, b)], both differences divide cleanly!
    def split_vanishing(f_poly, a, b):
        # f(x,y) = sum c_{i,j} x^i y^j with f(a,b)=0
        # x^i y^j - a^i b^j = (x^i - a^i) y^j + a^i (y^j - b^j)
        # where x^i - a^i = (x - a) * sum_{r=0}^{i-1} x^r a^{i-1-r}!
        g1: Polynomial = {}
        g2: Polynomial = {}
        for (i, j, k), coeff in f_poly.items():
            assert k == 0
            if i > 0:
                for r in range(i):
                    key = (r, j, 0)
                    g1[key] = g1.get(key, Fr(0)) + coeff * (a ** (i - 1 - r))
            if j > 0:
                ai = a ** i
                for s in range(j):
                    key = (0, s, 0)
                    g2[key] = g2.get(key, Fr(0)) + coeff * ai * (b ** (j - 1 - s))
        g1 = {k: v for k, v in g1.items() if v != 0}
        g2 = {k: v for k, v in g2.items() if v != 0}
        return g1, g2

    Q1: Polynomial = {}
    Q2: Polynomial = {}
    Q3: Polynomial = {}
    Q4: Polynomial = {}
    La_x = {a: build_La(X, a) for a in A}
    La_y = {b: build_La(Y, b) for b in A}

    for a in A:
        Lx, ca = La_x[a]
        Ly, _ = La_y[a]
        # Diagonal term L_a(x) L_a(y) = -L_a(x) L_a(y) * ((x-y)t - 1) + t * L_a(x) L_a(y) * (x - y)
        # And L_a(x) L_a(y) (x - y) = (L_a(y)/ca)*P1(x) - (L_a(x)/ca)*P2(y)!
        Lxy = mv_mul(Lx, Ly)
        Q4 = mv_add(Q4, Lxy, sign=-1)
        Q1 = mv_add(Q1, mv_scale(mv_mul(T, Ly), Fr(1, ca)))
        Q2 = mv_add(Q2, mv_scale(mv_mul(T, Lx), Fr(-1, ca)))

    for a in A:
        Lx, ca = La_x[a]
        for b in A:
            if a == b:
                continue
            Ly, cb = La_y[b]
            val = 1
            for u in A:
                val *= (2 * b - a - u)
            if val == 0:
                raise ValueError(f"Set A={A} contains a nontrivial 3-AP ({a}, {b}, {2*b-a})!")
            # P3(x,y) - val vanishes at (a, b) => P3 - val = (x-a)*g1 + (y-b)*g2
            # Multiply by L_a(x) L_b(y) / val:
            #   L_a(x) L_b(y) = (L_a L_b / val) * P3 - (L_b g1 / (ca*val)) * P1 - (L_a g2 / (cb*val)) * P2!
            diff_P3 = mv_add(P3, mv_const(-val))
            g1, g2 = split_vanishing(diff_P3, a, b)
            Q3 = mv_add(Q3, mv_scale(mv_mul(Lx, Ly), Fr(1, val)))
            Q1 = mv_add(Q1, mv_scale(mv_mul(Ly, g1), Fr(-1, ca * val)))
            Q2 = mv_add(Q2, mv_scale(mv_mul(Lx, g2), Fr(-1, cb * val)))

    # EXPAND THE ENTIRE POLYNOMIAL COMBINATION IDENTICALLY IN Q[x, y, t]!
    total: Polynomial = {}
    total = mv_add(total, mv_mul(P1, Q1))
    total = mv_add(total, mv_mul(P2, Q2))
    total = mv_add(total, mv_mul(P3, Q3))
    total = mv_add(total, mv_mul(P4, Q4))
    if total != {(0, 0, 0): Fr(1)}:
        raise ValueError(f"Weak Nullstellensatz Bezout identity FAILED! Got {len(total)} terms.")
    return len(Q1) + len(Q2) + len(Q3) + len(Q4)


# ==============================================================================
# INDEPENDENT 33-FOLD ITERATIVE FINITE DIFFERENCING FOR DELTA^{33} RAYS
# ==============================================================================
def iter_delta_33(seq):
    cur = list(seq)
    for _ in range(33):
        cur = [cur[i + 1] - cur[i] for i in range(len(cur) - 1)]
    return cur


def verify_delta33_independent(k, sz):
    seen = set()
    # Precompute Delta^33 of each unit basis vector e_c via 33-fold iterative differencing
    basis_d33 = []
    for c in range(k):
        e = [0] * k
        e[c] = 1
        basis_d33.append(iter_delta_33(e))
    nrows = k - 33
    for sub in combinations(range(k), sz):
        vec = [0] * nrows
        for c in sub:
            bc = basis_d33[c]
            for r in range(nrows):
                vec[r] += bc[r]
        if all(x == 0 for x in vec):
            raise ValueError(f"Indep Delta^33 zero at k={k}, sub={sub}")
        g = 0
        for x in vec:
            g = gcd(g, abs(x))
        first_nz = next(x for x in vec if x != 0)
        sign = 1 if first_nz > 0 else -1
        key = tuple(sign * (x // g) for x in vec)
        if key in seen:
            raise ValueError(f"Indep Delta^33 collision at k={k}, sub={sub}")
        seen.add(key)
    return len(seen)


# ==============================================================================
# INDEPENDENT BRUTE-FORCE CODEWORD ENUMERATION FOR RANKIN CODES C_{k,D,p}
# ==============================================================================
def verify_rankin_code_bruteforce(k, D, p):
    # Enumerate ALL p^(D+1) codewords directly (no linear algebra!)
    codewords = []
    for coeffs in product(range(p), repeat=D + 1):
        cw = tuple(sum(coeffs[r] * pow(j, r, p) for r in range(D + 1)) % p for j in range(k))
        codewords.append(cw)
    nC = len(codewords)
    assert nC == p ** (D + 1)
    for mask in range(1 << k):
        S = [j for j in range(k) if (mask >> j) & 1]
        Sc = [j for j in range(k) if not ((mask >> j) & 1)]
        projS = {tuple(cw[j] for j in S) for cw in codewords}
        projSc = {tuple(cw[j] for j in Sc) for cw in codewords}
        # Exact cut rank r(S) = |pi_S C| * |pi_{S^c} C| / |C|
        lhs = len(projS) * len(projSc)
        rhs = nC * (p ** min(len(S), len(Sc), D + 1, k - D - 1))
        if lhs != rhs:
            raise ValueError(f"Brute-force Rankin cut rank mismatch k={k}, D={D}, p={p}, S={S}")
    return 1 << k


def run_independent_verification(data):
    # 1. Pillar 1 via independent Mobius & direct convolution
    for ent in data["pillar1_repeated_root_z1"]:
        D, b = ent["D"], ent["b"]
        P = [1]
        for _ in range(D + 1):
            P = convolve_z(P, [-1, 1])
        for _ in range(b):
            P = convolve_z(P, [1, 1])
        if sum(abs(c) for c in P) != 2 * ent["L"] or sum(P) != 0:
            raise ValueError(f"Indep Pillar1 (z+1)^{b} D={D} failed")
    for ent in data["pillar1_vandermonde_Fm"]:
        m = ent["m"]
        # Build F_m(z) = prod_{0 <= a < b < m} (1 - z^{b-a}) directly from pairs (a, b)!
        P = [1]
        for a in range(m):
            for b in range(a + 1, m):
                d = b - a
                fac = [0] * (d + 1)
                fac[0] = 1
                fac[d] = -1
                P = convolve_z(P, fac)
        if sum(abs(c) for c in P) != 2 * ent["L"] or sum(P) != 0:
            raise ValueError(f"Indep Vandermonde pair-product F_{m} failed")

    # 2. Pillar 2: Mobius cyclotomics, coprimality via remainder mod Phi_p, and direct basis orthogonality!
    for ent in data["pillar2_one_poly_peels"]:
        D, prev, p = ent["D"], ent["prev_primes"], ent["p_peel"]
        H = [1]
        for q in ent["H_cyclotomic_factors"]:
            H = convolve_z(H, phi_poly_mobius(q))
        if H != ent["H_coeffs"]:
            raise ValueError(f"Indep Mobius H mismatch in {ent['name']}")
        if not has_no_common_root_with_phi_p(H, p):
            raise ValueError(f"Indep coprimality FAILED in {ent['name']}: Phi_{p} divides H!")
        Qp = [1]
        for _ in range(D + 1):
            Qp = convolve_z(Qp, [-1, 1])
        for q in prev:
            Qp = convolve_z(Qp, phi_poly_mobius(q))
        W = convolve_z(H, Qp)
        if sum(abs(c) for c in W) != 2 * ent["L_W"] or sum(W) != 0:
            raise ValueError(f"Indep L_W mismatch in {ent['name']}")

    # Direct basis orthogonality check for D=8 p=5 duals AND D=16 universal dual!
    d8 = data["pillar2_d8_p5_sliced_k49"]
    P_b8 = d8["slicer_coeffs"]
    for ent in d8["orbits"]:
        a = ent["a"]
        for sh, H in enumerate(ent["shift_H"]):
            W = convolve_z(H, P_b8)
            # Check W perp 1..i^8 and (-1)^i, i*(-1)^i directly!
            for deg in range(9):
                if sum(W[i] * (i ** deg) for i in range(len(W))) != 0:
                    raise ValueError("Indep D8 dual NOT orthogonal to polynomial!")
            for deg in range(2):
                if sum(W[i] * ((-1) ** i) * (i ** deg) for i in range(len(W))) != 0:
                    raise ValueError("Indep D8 dual NOT orthogonal to (-1)^i * i^r!")
            # Check Phi_3^2 orthogonality: W(z) mod (1+z+z^2)^2 == 0!
            div_exact_z(W, convolve_z([1, 1, 1], [1, 1, 1]))
            dot = sum(H[j] * a[(j + sh) % 5] for j in range(len(H)))
            wp = sum(c for c in W if c > 0)
            if dot * 26 < wp:
                raise ValueError(f"Indep D8 dual ratio failed: {Fr(dot, wp)} < 1/26")

    d16 = data["pillar2_d16_p3_universal_k50"]
    W16 = convolve_z(d16["H_universal"], d16["slicer_coeffs"])
    for deg in range(17):
        if sum(W16[i] * (i ** deg) for i in range(len(W16))) != 0:
            raise ValueError("Indep D16 universal dual NOT orthogonal to i^deg!")
    for deg in range(3):
        if sum(W16[i] * ((-1) ** i) * (i ** deg) for i in range(len(W16))) != 0:
            raise ValueError("Indep D16 universal dual NOT orthogonal to (-1)^i * i^deg!")
    dot16 = sum(d16["H_universal"][j] * d16["a_canonical"][j % 3] for j in range(len(d16["H_universal"])))
    wp16 = sum(c for c in W16 if c > 0)
    if Fr(dot16, wp16) != Fr(1, 6561) or len(W16) + 2 > d16["k"]:
        raise ValueError("Indep D16 universal dual check failed!")

    # 3. Pillar 3: Iterative 33-fold differencing + repeated-squaring log2 for all 32 Tier-6 bounds!
    tot_rays = 0
    for ent in data["pillar3_delta33_ray_checks"]:
        tot_rays += verify_delta33_independent(ent["k"], ent["sz"])
    for k in range(33, 65):
        rec = data["pillar3_tier6_records"][str(k)]
        g = Fr(rec["gamma"])
        C_cert = Fr(rec["C_upper_certified"])
        prod_lg = Fr(1)
        for key in ("rho1", "rho2", "rho4", "rho8", "rho16"):
            r = Fr(rec[key])
            prod_lg *= exact_log2_upper_squaring(r.denominator, r.numerator, bits=44)
        lhs = (6 ** 6) * 32 * g * prod_lg
        if lhs >= C_cert ** 6:
            raise ValueError(f"Indep squaring Tier-6 C_{k} FAILED!")

    # 4. Pillar 4: Brute-force codeword enumeration for small Rankin codes (k<=6, D<=2, p<=5/7)
    bf_cuts = 0
    for (k, D, p) in [(3, 1, 5), (4, 1, 5), (5, 1, 7), (5, 2, 7), (6, 1, 7)]:
        bf_cuts += verify_rankin_code_bruteforce(k, D, p)

    # 5. Pillar 6: Independent Mercator ln(4) - 3/4 + FULL 3-VARIABLE WEAK NULLSTELLENSATZ EXPANSION!
    p6 = data["pillar6_sac_and_nullstellensatz"]
    lo4, hi4 = exact_ln_bounds_mercator(Fr(4), n_terms=25)
    if not (Fr(p6["sac_I28_lower"]) < lo4 - Fr(3, 4) and hi4 - Fr(3, 4) < Fr(p6["sac_I28_upper"])):
        raise ValueError("Indep Mercator I(2, 8) enclosure failed!")
    ns_terms = verify_explicit_nullstellensatz_identity(p6["nullstellensatz_stanley4"]["A"])

    return {
        "indep_delta33_rays": tot_rays,
        "indep_tier6_squaring_bounds": 32,
        "indep_bruteforce_rankin_cuts": bf_cuts,
        "indep_nullstellensatz_monomials": ns_terms,
    }


def run_blind_controls(data):
    print("\n--- RUNNING 6 INDEPENDENT BLIND NEGATIVE CONTROLS ---")
    controls = []

    # B1: Corrupt (z+1)^6 L^1 norm at D=16
    d1 = copy.deepcopy(data)
    d1["pillar1_repeated_root_z1"][11]["L"] += 1
    try:
        run_independent_verification(d1)
        raise AssertionError("B1 FAILED")
    except ValueError as e:
        controls.append(("B1_corrupt_D16_b6_L", True, str(e)))

    # B2: Corrupt one-poly H_coeffs directly
    d2 = copy.deepcopy(data)
    d2["pillar2_one_poly_peels"][0]["H_coeffs"][0] += 1
    try:
        run_independent_verification(d2)
        raise AssertionError("B2 FAILED")
    except ValueError as e:
        controls.append(("B2_corrupt_one_poly_H", True, str(e)))

    # B3: Corrupt a D=8 p=5 dual polynomial H entry
    d3 = copy.deepcopy(data)
    d3["pillar2_d8_p5_sliced_k49"]["orbits"][0]["shift_H"][0][0] += 100
    try:
        run_independent_verification(d3)
        raise AssertionError("B3 FAILED")
    except ValueError as e:
        controls.append(("B3_corrupt_D8_p5_dual", True, str(e)))

    # B4: Over-tighten Tier-6 C_33 bound (21.090997 -> 21.08)
    d4 = copy.deepcopy(data)
    d4["pillar3_tier6_records"]["33"]["C_upper_certified"] = "2108/100"
    try:
        run_independent_verification(d4)
        raise AssertionError("B4 FAILED")
    except ValueError as e:
        controls.append(("B4_false_C33_bound", True, str(e)))

    # B5: Corrupt SAC I(2, 8) upper bound below true value (0.63629 < 0.63629436)
    d5 = copy.deepcopy(data)
    d5["pillar6_sac_and_nullstellensatz"]["sac_I28_upper"] = "63629/100000"
    try:
        run_independent_verification(d5)
        raise AssertionError("B5 FAILED")
    except ValueError as e:
        controls.append(("B5_false_SAC_I28_upper", True, str(e)))

    # B6: Inject 3-AP {1, 3, 5} into Nullstellensatz set A
    d6 = copy.deepcopy(data)
    d6["pillar6_sac_and_nullstellensatz"]["nullstellensatz_stanley4"]["A"] = [0, 1, 3, 5]
    try:
        run_independent_verification(d6)
        raise AssertionError("B6 FAILED")
    except ValueError as e:
        controls.append(("B6_nullstellensatz_3ap_fail", True, str(e)))

    for name, _, msg in controls:
        print(f"  [PASS] {name}: rejected as expected ({msg[:85]})")
    print(f"All {len(controls)}/6 independent blind controls PASSED!")


def main():
    ap = argparse.ArgumentParser(description="Independent zero-shared-code zero-float verifier")
    ap.add_argument("--witness", default=os.path.join(os.path.dirname(os.path.abspath(__file__)), "witness_vandermonde_atg.json"))
    ap.add_argument("--controls", action="store_true")
    args = ap.parse_args()
    t0 = time.time()
    with open(args.witness, "r", encoding="utf-8") as f:
        data = json.load(f)
    stats = run_independent_verification(data)
    dt = time.time() - t0
    print(f"[INDEPENDENT VERIFY PASS] Zero-shared-code zero-float verification succeeded in {dt:.2f}s!")
    for k, v in stats.items():
        print(f"  {k}: {v}")
    if args.controls:
        run_blind_controls(data)


if __name__ == "__main__":
    main()
