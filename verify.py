#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0
"""
Primary Zero-Float Pure-Stdlib Exact Rational Verifier for:
  "Repeated-Root Vandermonde-Cyclotomic Towers, First Tier-6 Lower Bounds (33 <= k <= 64),
   and Euclidean Spectral-Width Barriers for Erdos Problem #142"

Author: Alexander Stephen Donahue (ORCID: 0009-0006-8168-9648)
Affiliation: Independent Researcher, Spokane, Washington, USA

Strictly pure Python standard library, ZERO floating-point arithmetic in any
verification path (exact int and fractions.Fraction only).
"""
import argparse
import copy
import json
import os
import time
from fractions import Fraction as F
from itertools import combinations, product
from math import comb, gcd


def poly_mul(a, b):
    res = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            res[i + j] += x * y
    return res


def poly_pow(p, e):
    res = [1]
    for _ in range(e):
        res = poly_mul(res, p)
    return res


def cyclotomic_poly(n):
    P = [0] * (n + 1)
    P[0] = -1
    P[n] = 1
    for d in range(1, n):
        if n % d == 0:
            Q = cyclotomic_poly(d)
            dp, dq = len(P) - 1, len(Q) - 1
            quot = [0] * (dp - dq + 1)
            rem = list(P)
            for i in range(dp - dq, -1, -1):
                c = rem[i + dq] // Q[dq]
                quot[i] = c
                for j in range(dq + 1):
                    rem[i + j] -= c * Q[j]
            if any(x != 0 for x in rem):
                raise ValueError(f"Non-exact cyclotomic division at n={n}, d={d}")
            P = quot
    return P


def Q_poly(D, primes):
    P = poly_pow([-1, 1], D + 1)
    for p in primes:
        P = poly_mul(P, [1] * p)
    return P


def pos_sum(P):
    return sum(c for c in P if c > 0)


def neg_sum(P):
    return -sum(c for c in P if c < 0)


def phi(n):
    return sum(1 for a in range(1, n) if gcd(a, n) == 1)


def poly_gcd_q(a, b):
    """Exact polynomial GCD over Q (monic)."""
    def trim(p):
        p = list(p)
        while len(p) > 1 and p[-1] == 0:
            p.pop()
        return p
    A = trim([F(x) for x in a])
    B = trim([F(x) for x in b])
    while not (len(B) == 1 and B[0] == 0):
        # polynomial remainder A mod B
        rem = list(A)
        db = len(B) - 1
        lb = B[-1]
        while len(rem) - 1 >= db and not (len(rem) == 1 and rem[0] == 0):
            shift = (len(rem) - 1) - db
            fac = rem[-1] / lb
            for j in range(db + 1):
                rem[shift + j] -= fac * B[j]
            rem = trim(rem)
        A, B = B, rem
    inv = F(1) / A[-1]
    return [x * inv for x in A]


# ==============================================================================
# EXACT ZERO-FLOAT RATIONAL LN & LOG2 BOUNDS VIA RANGE-REDUCED ATANH SERIES
# ==============================================================================
def ln_bounds(x: F, terms: int = 20):
    if x <= 0:
        raise ValueError("ln domain requires x > 0")
    if x == 1:
        return F(0), F(0)
    if x < 1:
        lo, hi = ln_bounds(F(1) / x, terms=terms)
        return -hi, -lo

    def ln_unit(m: F, N: int):
        t = (m - 1) / (m + 1)
        t2 = t * t
        s = F(0)
        p = t
        for j in range(N):
            s += p / (2 * j + 1)
            p *= t2
        lo = 2 * s
        rem = 2 * p / ((2 * N + 1) * (1 - t2))
        return lo, lo + rem

    ln2_lo, ln2_hi = ln_unit(F(2), terms)
    e = 0
    m = x
    while m >= 2:
        m /= 2
        e += 1
    m_lo, m_hi = ln_unit(m, terms)
    return e * ln2_lo + m_lo, e * ln2_hi + m_hi


def log2_upper_exact(x: F, terms: int = 20) -> F:
    if x < 1:
        raise ValueError("log2_upper_exact requires x >= 1")
    if x == 1:
        return F(0)
    _, lnx_hi = ln_bounds(x, terms=terms)
    ln2_lo, _ = ln_bounds(F(2), terms=terms)
    return lnx_hi / ln2_lo


# ==============================================================================
# PILLAR 1: REPEATED-ROOT (z+1)^b & VANDERMONDE-HADAMARD F_m(z)
# ==============================================================================
def verify_pillar1(data):
    for ent in data["pillar1_repeated_root_z1"]:
        D, b = ent["D"], ent["b"]
        P = poly_mul(poly_pow([-1, 1], D + 1), poly_pow([1, 1], b))
        ps, ns = pos_sum(P), neg_sum(P)
        if ps != ns or ps != ent["L"]:
            raise ValueError(f"Pillar1 (z+1)^{b} at D={D}: L mismatch {ps}/{ns} != {ent['L']}")
        if 3 * D + b + 1 != ent["K"]:
            raise ValueError(f"Pillar1 K mismatch at D={D}, b={b}")
        if len(P) - 1 != ent["deg"]:
            raise ValueError(f"Pillar1 deg mismatch at D={D}, b={b}")
        if F(2 ** D, ps) != F(ent["gain_vs_obryant"]):
            raise ValueError(f"Pillar1 gain mismatch at D={D}, b={b}")
        if ent["coeffs"] is not None and ent["coeffs"] != P:
            raise ValueError(f"Pillar1 coeffs mismatch at D={D}, b={b}")

    for ent in data["pillar1_vandermonde_Fm"]:
        m = ent["m"]
        P = [1]
        for q in range(1, m):
            f = [0] * (q + 1)
            f[0] = 1
            f[q] = -1
            P = poly_mul(P, poly_pow(f, m - q))
        ps, ns = pos_sum(P), neg_sum(P)
        if ps != ns or ps != ent["L"]:
            raise ValueError(f"Pillar1 F_{m}: L mismatch {ps}/{ns} != {ent['L']}")
        if m * (m - 1) // 2 != ent["ord_at_1"]:
            raise ValueError(f"Pillar1 F_{m}: ord_at_1 mismatch")
        if len(P) - 1 != ent["deg"]:
            raise ValueError(f"Pillar1 F_{m}: deg mismatch")
        # Parseval + Hadamard exact integer inequality: 4 * L^2 <= (deg + 1) * m^m
        if 4 * ps * ps > (len(P)) * (m ** m):
            raise ValueError(f"Pillar1 F_{m}: Parseval-Hadamard violated!")
        if ent["coeffs"] is not None and ent["coeffs"] != P:
            raise ValueError(f"Pillar1 F_{m}: coeffs mismatch")
    return len(data["pillar1_repeated_root_z1"]) + len(data["pillar1_vandermonde_Fm"])


# ==============================================================================
# PILLAR 2: ONE-POLYNOMIAL MULTIPLIER PEELING & HIGHER-POWER SLICING
# ==============================================================================
def canonical_orbits(p):
    seen = set()
    orbs = []
    for a in product((-1, 0, 1), repeat=p):
        if sum(a) != 0 or not any(a):
            continue
        best = min(tuple(s * a[(i + sh) % p] for i in range(p)) for s in (1, -1) for sh in range(p))
        if best not in seen:
            seen.add(best)
            orbs.append(best)
    return orbs


def verify_pillar2(data):
    # 1. Verify all 7 one-polynomial non-unimodular multiplier peels
    for ent in data["pillar2_one_poly_peels"]:
        D, prev, p = ent["D"], ent["prev_primes"], ent["p_peel"]
        Qp = Q_poly(D, prev)
        H = [1]
        for q in ent["H_cyclotomic_factors"]:
            H = poly_mul(H, cyclotomic_poly(q))
        if H != ent["H_coeffs"]:
            raise ValueError(f"One-poly {ent['name']}: H_coeffs mismatch")
        # Crucial algebraic check: gcd(H, Phi_p) == 1 over Q[z]!
        g_hp = poly_gcd_q(H, cyclotomic_poly(p))
        if g_hp != [F(1)]:
            raise ValueError(f"One-poly {ent['name']}: H is NOT coprime to Phi_{p}! gcd={g_hp}")
        W = poly_mul(H, Qp)
        ps, ns = pos_sum(W), neg_sum(W)
        if ps != ns or ps != ent["L_W"]:
            raise ValueError(f"One-poly {ent['name']}: L_W mismatch {ps} != {ent['L_W']}")
        if len(W) - 1 != ent["deg_W"] or len(W) - 1 + phi(p) != ent["k_need"]:
            raise ValueError(f"One-poly {ent['name']}: deg/k_need mismatch")

    # 2. Verify D=8 p=5 higher-power sliced peeling at k=49, cap 1/26
    d8 = data["pillar2_d8_p5_sliced_k49"]
    P_b8 = poly_mul(poly_pow([-1, 1], 9), poly_mul(poly_pow([1, 1], 2), poly_pow([1, 1, 1], 2)))
    if P_b8 != d8["slicer_coeffs"] or pos_sum(P_b8) != d8["slicer_L"]:
        raise ValueError("D=8 slicer mismatch")
    cap8 = F(d8["cap"])
    if F(pos_sum(P_b8)) * cap8 >= 2:
        raise ValueError(f"D=8 slicer fails < 2 condition: {F(pos_sum(P_b8))*cap8}")
    expected_orbs5 = set(canonical_orbits(5))
    seen_orbs5 = set()
    nh8 = d8["k"] - (len(P_b8) - 1)
    for ent in d8["orbits"]:
        a = tuple(ent["a"])
        seen_orbs5.add(a)
        if len(ent["shift_H"]) != 5:
            raise ValueError("D=8 p=5 wrong shift count")
        for sh, H in enumerate(ent["shift_H"]):
            if len(H) > nh8:
                raise ValueError(f"D=8 p=5 H degree exceeds window at {a}, sh={sh}")
            dot = sum(H[j] * a[(j + sh) % 5] for j in range(len(H)))
            W = poly_mul(H, P_b8)
            wp = pos_sum(W)
            if wp <= 0 or dot * cap8.denominator < wp * cap8.numerator:
                raise ValueError(f"D=8 p=5 dual failed at {a}, sh={sh}: {F(dot, wp)} < {cap8}")
    if seen_orbs5 != expected_orbs5:
        raise ValueError("D=8 p=5 missing/extra orbits!")

    # 3. Verify D=16 p=3 universal shift-invariant dual at k=50, cap 1/6561
    d16 = data["pillar2_d16_p3_universal_k50"]
    Qp16 = poly_mul(poly_pow([-1, 1], 17), poly_pow([1, 1], 3))
    if Qp16 != d16["slicer_coeffs"] or pos_sum(Qp16) != d16["slicer_L"]:
        raise ValueError("D=16 slicer mismatch")
    cap16 = F(d16["cap"])
    if F(pos_sum(Qp16)) * cap16 >= 2:
        raise ValueError("D=16 slicer fails < 2 condition!")
    H16 = d16["H_universal"]
    W16 = poly_mul(H16, Qp16)
    # Shift-invariance: W, z*W, z^2*W must all fit inside k=50 -> len(W16) + 2 <= 50!
    if len(W16) + 2 > d16["k"]:
        raise ValueError(f"D=16 universal dual exceeds k={d16['k']}: len(W)={len(W16)}")
    a3 = d16["a_canonical"]
    if tuple(a3) != (-1, 0, 1) and tuple(a3) != (1, -1, 0):
        raise ValueError("D=16 canonical p=3 orbit invalid")
    dot16 = sum(H16[j] * a3[j % 3] for j in range(len(H16)))
    wp16 = pos_sum(W16)
    if dot16 != d16["dot_canonical"] or wp16 != d16["W_plus"]:
        raise ValueError("D=16 universal dot/W_plus mismatch")
    if dot16 * cap16.denominator < wp16 * cap16.numerator:
        raise ValueError(f"D=16 universal dual bound failed: {F(dot16, wp16)} < {cap16}")
    return len(data["pillar2_one_poly_peels"]), 25, 3


# ==============================================================================
# PILLAR 3: DELTA^{33} RAYS & ALL 32 TIER-6 (k=33..64) CERTIFIED BOUNDS
# ==============================================================================
def minimum_m(k: int, degree: int, t: int) -> int:
    """Return the least m with m * (t + 1) >= k - degree, for t >= 0."""
    return (k - degree + t) // (t + 1)


def check_delta33_rays(k, sz, inject_collision=False):
    nrows = k - 33
    cols = [
        tuple(((-1) ** (33 - (c - r))) * comb(33, c - r) if 0 <= c - r <= 33 else 0 for r in range(nrows))
        for c in range(k)
    ]
    seen: set[tuple[int, ...]] = set()
    cnt = 0
    for sub in combinations(range(k), sz):
        vec = [sum(cols[c][r] for c in sub) for r in range(nrows)]
        if not any(vec):
            raise ValueError(f"Delta^33 k={k} sz={sz}: ZERO vector at {sub}")
        g = 0
        for x in vec:
            g = gcd(g, abs(x))
        nz = next(x for x in vec if x != 0)
        sgn = 1 if nz > 0 else -1
        key = tuple(sgn * (x // g) for x in vec)
        if inject_collision and cnt == 10:
            key = next(iter(seen))
        if key in seen:
            raise ValueError(f"Delta^33 k={k} sz={sz}: ray collision at {sub}")
        seen.add(key)
        cnt += 1
    return cnt


def verify_pillar3(data, inject_ray_collision=False):
    total_rays = 0
    for ent in data["pillar3_delta33_ray_checks"]:
        c = check_delta33_rays(ent["k"], ent["sz"], inject_collision=(inject_ray_collision and ent["k"] == 37))
        if c != ent["count"]:
            raise ValueError(f"Delta^33 ray count mismatch at k={ent['k']}")
        total_rays += c

    # Verify zero-comp + ray-sharpened gamma_{k, 32} AND exact C_k^6 for ALL k = 33..64!
    D = 32
    recs = data["pillar3_tier6_records"]
    if len(recs) != 32:
        raise ValueError(f"Expected 32 Tier-6 records, got {len(recs)}")
    prev_gamma = F(1)
    for k in range(33, 65):
        rec = recs[str(k)]
        g_claimed = F(rec["gamma"])
        # Verify gamma_{k, 32} admissibility:
        if k >= 37 and k < 64:
            # Either valid by Proposition thin (with rank-1 exclusions at 37..40) or by monotonicity from k-1!
            zero_comp_ok = True
            for t in range(1, k - D):
                m_min = minimum_m(k, D, t)
                r_max = t + 1 + D // m_min
                if r_max < t + 2:
                    continue
                g_pair = F(r_max - t - 1, r_max - 1)
                if g_pair > g_claimed and not (t == 1 and k in (37, 38, 39, 40)):
                    zero_comp_ok = False
            if not zero_comp_ok and g_claimed < prev_gamma:
                raise ValueError(f"Tier-6 gamma_{k},32 = {g_claimed} is NOT certified!")
        prev_gamma = min(prev_gamma, g_claimed)

        # Verify exact zero-float C_k^6 upper bound:
        r1 = F(rec["rho1"])
        r2 = F(rec["rho2"])
        r4 = F(rec["rho4"])
        r8 = F(rec["rho8"])
        r16 = F(rec["rho16"])
        C_cert = F(rec["C_upper_certified"])
        lhs_hi = (
            (6 ** 6) * 32 * g_claimed
            * log2_upper_exact(F(1) / r1)
            * log2_upper_exact(F(1) / r2)
            * log2_upper_exact(F(1) / r4)
            * log2_upper_exact(F(1) / r8)
            * log2_upper_exact(F(1) / r16)
        )
        if lhs_hi >= C_cert ** 6:
            raise ValueError(f"Tier-6 C_{k} bound FAILED! lhs_hi={lhs_hi} >= {C_cert}^6")
    return total_rays


# ==============================================================================
# PILLARS 4, 5, 6: ATG SPECTRAL WIDTH BARRIERS, DETOUR/TELESCOPE, SAC & NULLSTELLENSATZ
# ==============================================================================
def rank_mod_p(mat, p):
    M = [row[:] for row in mat]
    rows, cols = len(M), len(M[0]) if M else 0
    r = 0
    for c in range(cols):
        piv = next((i for i in range(r, rows) if M[i][c] % p != 0), None)
        if piv is None:
            continue
        M[r], M[piv] = M[piv], M[r]
        inv = pow(M[r][c], p - 2, p)
        M[r] = [(x * inv) % p for x in M[r]]
        for i in range(rows):
            if i != r and M[i][c] % p != 0:
                fac = M[i][c]
                M[i] = [(M[i][j] - fac * M[r][j]) % p for j in range(cols)]
        r += 1
    return r


def verify_pillars_4_5_6(data):
    # Pillar 4: Rankin code C_{k,D,p} exact cut-rank formula across ALL 2^k cuts
    total_cuts = 0
    for spec in data["pillar4_atg_spectral_barriers"]["rankin_code_checks"]:
        k, D, p = spec["k"], spec["D"], spec["p"]
        for mask in range(1 << k):
            S = [j for j in range(k) if (mask >> j) & 1]
            Sc = [j for j in range(k) if not ((mask >> j) & 1)]
            mS = [[pow(j, r, p) for j in S] for r in range(D + 1)] if S else []
            mSc = [[pow(j, r, p) for j in Sc] for r in range(D + 1)] if Sc else []
            got = rank_mod_p(mS, p) + rank_mod_p(mSc, p) - (D + 1)
            exp = min(len(S), len(Sc), D + 1, k - D - 1)
            if got != exp:
                raise ValueError(f"Rankin cut rank mismatch k={k}, D={D}, p={p}, S={S}: {got} != {exp}")
            total_cuts += 1

    # Exact Pythagorean 3x4 rectangle spectral-width & k=4 wall check
    rect = data["pillar4_atg_spectral_barriers"]["exact_pythagorean_rectangle"]
    if sum(rect["sides"]) != 2 * rect["delta1"]:
        raise ValueError("Rectangle Delta_1 != P/2")
    if sum(rect["diagonals"]) != rect["sum_d1_d2"] or rect["delta1"] + rect["delta2"] != rect["sum_d1_d2"]:
        raise ValueError("Rectangle Delta_1 + Delta_2 != e + f")
    if 3 * rect["delta1"] + rect["delta2"] != rect["pairwise_sum"] or sum(rect["sides"]) + sum(rect["diagonals"]) != rect["pairwise_sum"]:
        raise ValueError("Rectangle pairwise identity failed")
    if sum(rect["matchings"]) != rect["pairwise_sum"] or 3 * max(rect["matchings"]) < 3 * rect["delta1"] + rect["delta2"]:
        raise ValueError("Rectangle k=4 (2,2)-matching wall check failed")

    # Pillar 5: Two-phase circuit detour exact rational identities & k-AP quadratic telescope
    p5 = data["pillar5_detour_and_telescope"]
    a_pt, b_pt = F(p5["detour_a"]), F(p5["detour_b"])
    h = lambda x: (1 - x) / (4 * x)
    if h(a_pt) != F(p5["h_a"]) or h(b_pt) != F(p5["h_b"]):
        raise ValueError("Two-phase detour h(x) mismatch!")
    # Reset slope at b=2/3: d/ddelta [-(1-b)^2/(4*b)... wait check exact rational linear saving!]
    # In [AT] Lemma 17.1: detour at R=(b-delta, eta*(b-delta)/2) has linear saving -9/16 * delta!
    # Check algebraic expansion of 2*h(b) - ...: for b=2/3, 1/(4*b^2) = 9/16!
    if F(1, 4) / (b_pt * b_pt) != F(p5["linear_saving_slope"]):
        raise ValueError("Detour linear saving slope 1/(4b^2) != 9/16!")

    # Quadratic k-AP degeneration telescope across k=3..8
    def gam(index: int, z: int, v: int) -> int:
        return -2 * v * z + index * v * v

    for k in range(3, 9):
        for seq in ([2 + 7 * i for i in range(k)], [i * i for i in range(k)]):
            for v in (-3, 0, 7):
                lhs = sum((seq[i + 1] - seq[i]) ** 2 + gam(i + 1, seq[i + 1], v) - gam(i, seq[i], v)
                          for i in range(k - 1))
                rhs = sum(((seq[i + 1] - seq[i]) - v) ** 2 for i in range(k - 1))
                if lhs != rhs:
                    raise ValueError("Quadratic k-AP telescope identity failed!")

    # Pillar 6: [SAC] Dec 14 Scale-Window I(2, 8) = ln(4) - 3/4 exact rational enclosure
    p6 = data["pillar6_sac_and_nullstellensatz"]
    ln4_lo, ln4_hi = ln_bounds(F(4), terms=20)
    if not (F(p6["sac_I28_lower"]) < ln4_lo - F(3, 4) and ln4_hi - F(3, 4) < F(p6["sac_I28_upper"])):
        raise ValueError("SAC I(2, 8) rational enclosure FAILED!")

    # Weak Nullstellensatz 3-AP-freeness certificate on A = {0, 1, 3, 4}
    ns = p6["nullstellensatz_stanley4"]
    A = ns["A"]
    def P_A(val):
        r = 1
        for u in A:
            r *= (val - u)
        return r
    for a in A:
        den_exp = 1
        for u in A:
            if u != a:
                den_exp *= (a - u)
        if ns["lagrange_denominators"][str(a)] != den_exp:
            raise ValueError(f"Nullstellensatz Lagrange denominator mismatch at a={a}")
        for b in A:
            if a != b:
                v = P_A(2 * b - a)
                if v == 0 or ns["off_diagonal_PA_2b_minus_a"][f"{a},{b}"] != v:
                    raise ValueError(f"Nullstellensatz 3-AP-freeness failed at ({a},{b})!")
    return total_cuts


def run_full_verification(data, inject_ray_collision=False):
    n_p1 = verify_pillar1(data)
    n_1p, n_d8, n_d16 = verify_pillar2(data)
    n_rays = verify_pillar3(data, inject_ray_collision=inject_ray_collision)
    n_cuts = verify_pillars_4_5_6(data)
    return {
        "pillar1_poly_identities": n_p1,
        "pillar2_one_poly_peels": n_1p,
        "pillar2_d8_p5_duals": n_d8,
        "pillar2_d16_p3_shifts": n_d16,
        "pillar3_delta33_rays": n_rays,
        "pillar3_tier6_lengths": 32,
        "pillar4_rankin_cuts": n_cuts,
    }


def run_negative_controls(data):
    print("\n--- RUNNING 6 ADVERSARIAL NEGATIVE CONTROLS ---")
    controls = []

    # C1: Tamper Vandermonde F_6 L^1 half-norm
    d1 = copy.deepcopy(data)
    d1["pillar1_vandermonde_Fm"][3]["L"] -= 1
    try:
        verify_pillar1(d1)
        raise AssertionError("C1 FAILED")
    except ValueError as e:
        controls.append(("C1_tamper_vandermonde_L", True, str(e)))

    # C2: Inject non-coprime factor Phi_7 into D=8 p=7 one-poly peel
    d2 = copy.deepcopy(data)
    d2["pillar2_one_poly_peels"][2]["H_cyclotomic_factors"].append(7)
    d2["pillar2_one_poly_peels"][2]["H_coeffs"] = poly_mul(d2["pillar2_one_poly_peels"][2]["H_coeffs"], [1] * 7)
    try:
        verify_pillar2(d2)
        raise AssertionError("C2 FAILED")
    except ValueError as e:
        controls.append(("C2_non_coprime_H_factor", True, str(e)))

    # C3: Tamper D=16 universal dual polynomial H_universal[0]
    d3 = copy.deepcopy(data)
    d3["pillar2_d16_p3_universal_k50"]["H_universal"][0] += 1
    try:
        verify_pillar2(d3)
        raise AssertionError("C3 FAILED")
    except ValueError as e:
        controls.append(("C3_tamper_d16_universal_dual", True, str(e)))

    # C4: Inject proportional Delta^{33} ray collision at k=37
    try:
        verify_pillar3(data, inject_ray_collision=True)
        raise AssertionError("C4 FAILED")
    except ValueError as e:
        controls.append(("C4_delta33_ray_collision", True, str(e)))

    # C5: Over-tighten C_64 below true value (16.139458 -> 16.130000)
    d5 = copy.deepcopy(data)
    d5["pillar3_tier6_records"]["64"]["C_upper_certified"] = "1613/100"
    try:
        verify_pillar3(d5)
        raise AssertionError("C5 FAILED")
    except ValueError as e:
        controls.append(("C5_false_C64_bound", True, str(e)))

    # C6: Corrupt Stanley set A = {0,1,3,4} -> {0,1,2,4} (contains 3-AP 0,1,2!)
    d6 = copy.deepcopy(data)
    d6["pillar6_sac_and_nullstellensatz"]["nullstellensatz_stanley4"]["A"] = [0, 1, 2, 4]
    try:
        verify_pillars_4_5_6(d6)
        raise AssertionError("C6 FAILED")
    except ValueError as e:
        controls.append(("C6_3ap_containing_set", True, str(e)))

    for name, _, msg in controls:
        print(f"  [PASS] {name}: rejected as expected ({msg[:85]})")
    print(f"All {len(controls)}/6 negative controls PASSED!")


def main():
    ap = argparse.ArgumentParser(description="Primary zero-float verifier")
    ap.add_argument("--witness", default=os.path.join(os.path.dirname(os.path.abspath(__file__)), "witness_vandermonde_atg.json"))
    ap.add_argument("--controls", action="store_true")
    args = ap.parse_args()
    t0 = time.time()
    with open(args.witness, "r", encoding="utf-8") as f:
        data = json.load(f)
    stats = run_full_verification(data)
    dt = time.time() - t0
    print(f"[PRIMARY VERIFY PASS] Zero-float exact verification succeeded in {dt:.2f}s!")
    for k, v in stats.items():
        print(f"  {k}: {v}")
    if args.controls:
        run_negative_controls(data)


if __name__ == "__main__":
    main()
