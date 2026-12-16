#!/usr/bin/env python3
"""Generate 3 publication-grade 300-DPI figures for the Vandermonde-Cyclotomic & ATG paper."""
import json
import os
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

ROOT = r"Z:\[Vibe Coded (AI)]\ANTIGRAVITY\erdos-142-vandermonde-cyclotomic-and-atg-barriers"
FIG_DIR = os.path.join(ROOT, "paper", "figures")
os.makedirs(FIG_DIR, exist_ok=True)

with open(os.path.join(ROOT, "witness_vandermonde_atg.json"), "r", encoding="utf-8") as f:
    W = json.load(f)

plt.rcParams.update({
    "font.family": "serif",
    "font.size": 9.5,
    "axes.titlesize": 10.5,
    "axes.labelsize": 9.5,
    "legend.fontsize": 8.2,
    "xtick.labelsize": 8.5,
    "ytick.labelsize": 8.5,
    "axes.spines.top": False,
    "axes.spines.right": False,
    "figure.dpi": 300,
})

# ==============================================================================
# FIGURE 1: Repeated-Root (z+1)^b Exponential Convergence & Vandermonde F_m(z)
# ==============================================================================
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.5, 4.0))

# Panel A: L(D, {2^b})^(1/D) vs b/D for D=8, 16, 32
def poly_mul(a, b):
    res = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b): res[i + j] += x * y
    return res

def poly_pow(p, e):
    res = [1]
    for _ in range(e): res = poly_mul(res, p)
    return res

colors = {8: "#2b6cb0", 16: "#d97706", 32: "#059669"}
for D in [8, 16, 32]:
    bs = list(range(0, D + 1))
    xs = [b / D for b in bs]
    ys = []
    base = poly_pow([-1, 1], D + 1)
    cur = list(base)
    for b in bs:
        L = sum(c for c in cur if c > 0)
        ys.append(L ** (1.0 / D))
        cur = poly_mul(cur, [1, 1])
    ax1.plot(xs, ys, "-o", markersize=2.6 if D == 32 else 3.5, linewidth=1.6, color=colors[D], label=f"$D = {D}$")

ax1.axhline(2.0, color="#6b7280", linestyle="--", linewidth=1.1, label="O'Bryant baseline ($2.000$)")
ax1.axhline(np.sqrt(3), color="#dc2626", linestyle=":", linewidth=1.3, label=r"Optimum $\sqrt{3} \approx 1.732$ ($b = D/3$)")
ax1.axvline(1/3, color="#dc2626", linestyle=":", linewidth=0.9, alpha=0.55)
ax1.set_xlabel(r"Multiplicity ratio $b / D$ in $(z+1)^b(z-1)^{D+1}$")
ax1.set_ylabel(r"Exponential base $L(D, \{2^b\})^{1/D}$")
ax1.set_title(r"(A) Repeated-Root $(z+1)^b$ Breaks $2^D \to (\sqrt{3})^D$")
ax1.set_xlim(-0.02, 1.02)
ax1.set_ylim(1.68, 2.04)
ax1.grid(True, alpha=0.25)
ax1.legend(loc="upper center", bbox_to_anchor=(0.50, 0.96), frameon=True, framealpha=0.95)

# Panel B: Vandermonde-Hadamard F_m(z) effective base vs m
ms = [ent["m"] for ent in W["pillar1_vandermonde_Fm"]]
L_bases = [ent["L"] ** (1.0 / ent["ord_at_1"]) for ent in W["pillar1_vandermonde_Fm"]]
had_bases = [m ** (1.0 / (m - 1)) for m in ms]
ax2.plot(ms, L_bases, "s-", color="#1d4ed8", linewidth=1.9, markersize=5.5, label=r"Exact $L(F_m)^{1/\binom{m}{2}}$")
ax2.plot(ms, had_bases, "--^", color="#7c3aed", linewidth=1.4, markersize=4.5, label=r"Hadamard $m^{1/(m-1)}$")
ax2.axhline(2.0, color="#6b7280", linestyle="--", linewidth=1.1, label="O'Bryant ($2.000$)")
ax2.axhline(np.sqrt(3), color="#dc2626", linestyle=":", linewidth=1.2, label=r"Pure $(z+1)^{D/3}$ ($\sqrt{3}$)")
for m, val in zip([3, 5, 7, 9], [L_bases[0], L_bases[2], L_bases[4], L_bases[6]]):
    ax2.annotate(f"{val:.3f}", (m, val), textcoords="offset points", xytext=(0, -13), ha="center", fontsize=8, color="#1e3a8a")
ax2.set_xlabel(r"Vandermonde matrix order $m$ in $F_m(z) = \prod_{q=1}^{m-1}(1-z^q)^{m-q}$")
ax2.set_ylabel(r"Effective base per zero order at $z=1$")
ax2.set_title(r"(B) Vandermonde–Hadamard $F_m(z) \Rightarrow C_k = O(k^{2/5}\log^2 k)$")
ax2.set_xticks(ms)
ax2.set_ylim(1.22, 2.08)
ax2.grid(True, alpha=0.25)
ax2.legend(loc="upper right", frameon=True, framealpha=0.92)

fig.tight_layout(pad=1.2)
fig.savefig(os.path.join(FIG_DIR, "fig1_repeated_root_vandermonde.png"), dpi=300)
plt.close(fig)

# ==============================================================================
# FIGURE 2: First Complete Tier-6 World Records (k=33..64) & D=8/D=16 Gains
# ==============================================================================
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.5, 4.0))

ks = list(range(33, 65))
c_vals = [float(W["pillar3_tier6_records"][str(k)]["C_decimal"]) for k in ks]
ob6 = 6.0 * (2.0 ** 2.5)

ax1.axhline(ob6, color="#6b7280", linestyle="--", linewidth=1.3, label=f"O'Bryant uniform ({ob6:.3f})")
ax1.step(ks, c_vals, where="mid", color="#0f766e", linewidth=2.0, label="New certified Tier-6 $C_k^{\\mathrm{cert}}$")
ax1.scatter(ks, c_vals, color="#0f766e", s=16, zorder=4)
ax1.fill_between(ks, c_vals, ob6, step="mid", color="#14b8a6", alpha=0.14)

annotations = [
    (33, c_vals[0], f"$C_{{33}}<21.091$\n($-37.9\\%$)", (3, 12)),
    (46, c_vals[46-33], r"$k=46$: $\rho_8=\frac{1}{34}$", (-26, -26)),
    (50, c_vals[50-33], r"$k=50$: $\rho_{16}=\frac{1}{6561}$", (-24, -26)),
    (64, c_vals[-1], f"$C_{{64}}<16.1395$\n($-52.5\\%$)", (-52, 16)),
]
for kx, cy, txt, off in annotations:
    ax1.annotate(txt, xy=(kx, cy), xytext=off, textcoords="offset points",
                 fontsize=7.6, arrowprops=dict(arrowstyle="->", color="#374151", lw=0.8))

ax1.set_xlabel("Progression length $k$ (Tier 6, $n = \\lceil \\log_2 k \\rceil = 6$)")
ax1.set_ylabel("Certified Rankin constant $C_k^{\\mathrm{cert}}$")
ax1.set_title(r"(A) First Complete Sharpened Tier-6 Waterfall ($33 \leq k \leq 64$)")
ax1.set_xlim(32, 65.5)
ax1.set_ylim(14.5, 36.2)
ax1.grid(True, alpha=0.25)
ax1.legend(loc="upper right", frameon=True, framealpha=0.92)

# Panel B: Multiplicative Density Gain 2^D / L across D=8 and D=16 milestones
labels_b = [
    "O'Bryant\n($2^{-D}$)",
    "Simple\n$(z+1)$",
    "Repeated\n$(z+1)^b$",
    "1-Poly Peel\n($k\\geq 46/50$)",
    "Sliced Dual\n($\\rho_8=\\frac{1}{26}$,\n$\\rho_{16}=\\frac{1}{6561}$)",
]
gains_d8  = [1.0, 256/126, 256/84, 256/34, 256/26]
gains_d16 = [1.0, 65536/24310, 65536/6946, 65536/6946, 65536/6561]
x = np.arange(len(labels_b))
w = 0.36
b1 = ax2.bar(x - w/2, gains_d8, w, color="#2563eb", alpha=0.88, label="$D = 8$ ($2^8 = 256$)")
b2 = ax2.bar(x + w/2, gains_d16, w, color="#ea580c", alpha=0.88, label="$D = 16$ ($2^{16} = 65{,}536$)")
for bars in (b1, b2):
    for bar in bars:
        h = bar.get_height()
        ax2.text(bar.get_x() + bar.get_width()/2, h + 0.18, f"{h:.2f}x", ha="center", va="bottom", fontsize=7.3)
ax2.set_xticks(x)
ax2.set_xticklabels(labels_b, fontsize=7.8)
ax2.set_ylabel("Multiplicative density gain $2^D \\cdot \\rho_D$")
ax2.set_title("(B) Stage Density Breakthroughs vs. O'Bryant Baseline")
ax2.set_ylim(0, 11.4)
ax2.grid(True, axis="y", alpha=0.25)
ax2.legend(loc="upper left", frameon=True, framealpha=0.92)

fig.tight_layout(pad=1.2)
fig.savefig(os.path.join(FIG_DIR, "fig2_tier6_world_records.png"), dpi=300)
plt.close(fig)

# ==============================================================================
# FIGURE 3: ATG Euclidean Spectral-Width No-Go Barrier & [SAC] Scale-Window Law
# ==============================================================================
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.5, 4.0))

# Panel A: Normalized spectral width H(T_{C_{k,1,M}}; x) / (Delta_1 * log2 M) = 1 + Delta_2/Delta_1
geoms = [
    "$k=3$\nTriangle\n(Exact)",
    "$k=4$\nSquare\n($\\sqrt{2}$)",
    "$k=4$\n3-4-5 Rect.\n($10/7$)",
    "$k=5$\nReg. Pent.\n($\\varphi$)",
    "$k=6$\nReg. Hex.\n($\\sqrt{3}$)",
]
# Check exact ratios for regular k-gon:
# k=3: Delta_2 = 0 -> ratio = 1.000
# k=4 square: (e+f)/(P/2) = 2*sqrt(2)/2 = sqrt(2) = 1.4142
# k=4 3-4-5 rect: 10/7 = 1.4286
# k=5 reg pent: (D/2)/(P/2) = diag/side = (1+sqrt(5))/2 = 1.6180
# k=6 reg hex: diagonals of step 2 have length sqrt(3)*s (6 of them), step 3 have length 2*s (3 of them).
# Wait: check regular hexagon Delta_1 + Delta_2!
# In a regular hexagon of side 1: vertices at angles j*pi/3.
# Compute exact Delta_1, Delta_2 by analytical Cauchy-Crofton / projection over theta in [0, 2pi]:
thetas = np.linspace(0, 2*np.pi, 36000, endpoint=False)
hex_pts = np.array([[np.cos(j*np.pi/3), np.sin(j*np.pi/3)] for j in range(6)])
proj = np.sort(np.cos(thetas)[:, None]*hex_pts[:, 0] + np.sin(thetas)[:, None]*hex_pts[:, 1], axis=1)
# E[u_max - u_min] * pi/2 = Delta_1 (in 2D: sqrt(2pi)/2 * E[|N(0,1)|] = 1, and E[|cos theta|] = 2/pi -> factor pi/2)
d1_hex = (np.pi / 2) * np.mean(proj[:, 5] - proj[:, 0])
d2_hex = (np.pi / 2) * np.mean(proj[:, 4] - proj[:, 1])
ratio_hex = (d1_hex + d2_hex) / d1_hex  # = sqrt(3) = 1.73205!

ratios = [1.0, np.sqrt(2), 10/7, (1 + np.sqrt(5))/2, ratio_hex]
bar_cols = ["#059669", "#dc2626", "#dc2626", "#b91c1c", "#991b1b"]
bars = ax1.bar(range(len(geoms)), ratios, color=bar_cols, alpha=0.85, width=0.58)
ax1.axhline(1.0, color="#111827", linestyle="--", linewidth=1.2, label="Diagonal baseline $H(D_{[k]}(M))$ ($= 1.0$)")
for bar, r in zip(bars, ratios):
    ax1.text(bar.get_x() + bar.get_width()/2, r + 0.03, f"{r:.3f}", ha="center", va="bottom", fontsize=8.2, fontweight="bold")
ax1.set_xticks(range(len(geoms)))
ax1.set_xticklabels(geoms, fontsize=8.0)
ax1.set_ylabel(r"Ratio $H(T_{C_{k,1,M}}; x) / H(D_{[k]}(M); x)$")
ax1.set_title(r"(A) Euclidean $k \geq 4$ No-Go Wall on Rankin Codes")
ax1.set_ylim(0, 1.98)
ax1.grid(True, axis="y", alpha=0.25)
ax1.legend(loc="upper left", frameon=True, framealpha=0.92)

# Panel B: [SAC] Dec 14 Scale-Window I(2, 8) = ln(4) - 3/4 on log-r axis
rs = np.geomspace(1.0, 8.0, 500)
rs_shade = np.geomspace(2.0, 8.0, 400)
ax2.plot(rs, np.ones_like(rs), color="#1e3a8a", linewidth=1.8, label="Window height $= 1$")
ax2.plot(rs, 2.0 / rs, color="#9a3412", linewidth=1.9, label=r"Threshold curve $\beta / r = 2 / r$")
ax2.fill_between(rs_shade, 2.0 / rs_shade, 1.0, color="#0d9488", alpha=0.28,
                 label=r"Increment $I(2,8) = \ln 4 - \frac{3}{4} \approx 0.63629$")
ax2.axvline(2.0, color="#374151", linestyle="--", linewidth=1.0)
ax2.axvline(8.0, color="#1e3a8a", linestyle="-", linewidth=1.2)
ax2.axvline(1.0, color="#1e3a8a", linestyle="-", linewidth=1.2)
ax2.set_xscale("log", base=2)
ax2.set_xticks([1, 2, 4, 8])
ax2.set_xticklabels(["1", "2", "4", "8"])
ax2.set_xlim(0.92, 8.8)
ax2.set_ylim(0.0, 1.35)
ax2.set_xlabel(r"Scale $r$ (logarithmic axis, Haar measure $dr/r$)")
ax2.set_ylabel("Window height")
ax2.set_title(r"(B) Simultaneous Adelic Scale-Window $I(2, 8)$ ([SAC] Fig. 1.1)")
ax2.grid(True, alpha=0.25)
ax2.legend(loc="upper right", frameon=True, framealpha=0.92)

fig.tight_layout(pad=1.2)
fig.savefig(os.path.join(FIG_DIR, "fig3_atg_spectral_barriers.png"), dpi=300)
plt.close(fig)

print("Generated all 3 publication-quality 300-DPI figures successfully!")
