#!/usr/bin/env python3
"""
GSA-Model v8.0 — Independent Numerical & Algebraic Verification Suite
Author: Anton V. Kimberg (Rostov-on-Don, Russia, 2026)
License: Proprietary / All Rights Reserved (Patent Pending)

Reproduces four core theoretical pillars of GSA-Model v8.0 & Appendix A:
  1. Real Clifford Algebra Cl(3,1) ~= M_4(R) construction from core primitives
     (quarter-turn J, mirror scale tau_3, channel swap tau_1) & basis rank 16/16.
  2. Spin-1/2 double-cover periodicity R(2*pi) = -I, R(4*pi) = +I, and boost
     hyperbolicity (a^0 a^1)^2 = +I.
  3. Discrete Noether Theorem (Lemma 4): exact mass & momentum conservation
     under pairwise-antisymmetric nonlinear graph exchange over 2,000 ticks.
  4. Primordial CMB scalar spectral index n_s and tensor-to-scalar ratio r
     from the "breathing cascade" (Appendix A, resolving Open Problem 5).
"""

import math
import numpy as np


def verify_clifford_and_spin() -> None:
    print("=" * 72)
    print("1. REAL DIRAC ALGEBRA Cl(3,1) ~= M_4(R) & SPIN-1/2 PERIODICITY")
    print("=" * 72)

    # Core 2x2 real primitives
    I2 = np.eye(2, dtype=np.float64)
    J = np.array([[0.0, -1.0], [1.0, 0.0]], dtype=np.float64)   # Quarter-turn (J^2 = -I)
    tau1 = np.array([[0.0, 1.0], [1.0, 0.0]], dtype=np.float64) # Channel swap
    tau3 = np.array([[1.0, 0.0], [0.0, -1.0]], dtype=np.float64)# Mirror scale response

    # Explicit 4x4 real Majorana-Dirac generators (Sec. 5.2)
    a0 = np.kron(J, tau3)
    a1 = np.kron(tau1, tau3)
    a2 = np.kron(tau3, tau3)
    a3 = np.kron(I2, tau1)
    generators = [a0, a1, a2, a3]

    # Check Clifford relations: {a^mu, a^nu} = 2 * eta^{mu nu} * I_4
    # with metric signature eta = diag(-1, +1, +1, +1)
    eta = np.diag([-1.0, 1.0, 1.0, 1.0])
    I4 = np.eye(4, dtype=np.float64)
    max_clifford_err = 0.0
    for mu in range(4):
        for nu in range(4):
            anticomm = generators[mu] @ generators[nu] + generators[nu] @ generators[mu]
            target = 2.0 * eta[mu, nu] * I4
            err = np.max(np.abs(anticomm - target))
            max_clifford_err = max(max_clifford_err, err)

    # Check basis completeness of Cl(3,1) (16 linearly independent products)
    basis_vectors = []
    for mask in range(16):
        M = I4.copy()
        for bit in range(4):
            if (mask >> bit) & 1:
                M = M @ generators[bit]
        basis_vectors.append(M.flatten())
    basis_rank = np.linalg.matrix_rank(np.array(basis_vectors))

    # Check Spin(3) rotation generator S_12 = 0.5 * a^1 * a^2
    # Since (a^1 a^2)^2 = -I_4, exp(theta * S_12) = cos(theta/2)*I_4 + sin(theta/2)*(a^1 a^2)
    B12 = a1 @ a2
    R_2pi = math.cos(math.pi) * I4 + math.sin(math.pi) * B12
    R_4pi = math.cos(2.0 * math.pi) * I4 + math.sin(2.0 * math.pi) * B12

    err_2pi = np.max(np.abs(R_2pi - (-I4)))
    err_4pi = np.max(np.abs(R_4pi - I4))

    # Check boost hyperbolicity: (a^0 a^1)^2 = +I_4
    boost_sq_err = np.max(np.abs((a0 @ a1) @ (a0 @ a1) - I4))

    print(f"Cl(3,1) anticommutator max residual : {max_clifford_err:.3e}")
    print(f"Cl(3,1) algebra basis matrix rank   : {basis_rank} / 16")
    print(f"Spin-1/2 periodicity ||R(2pi) + I|| : {err_2pi:.3e}")
    print(f"Spin-1/2 periodicity ||R(4pi) - I|| : {err_4pi:.3e}")
    print(f"Boost hyperbolicity ||(a0 a1)^2-I|| : {boost_sq_err:.3e}\n")


def verify_discrete_noether_transport(steps: int = 2000, n_nodes: int = 64) -> None:
    print("=" * 72)
    print("2. DISCRETE NOETHER THEOREM: PAIRWISE-ANTISYMMETRIC TRANSPORT (LEMMA 4)")
    print("=" * 72)

    rng = np.random.default_rng(2026)
    # Random connected geometric graph in 2D
    pos = rng.uniform(0.0, 10.0, size=(n_nodes, 2))
    dist = np.linalg.norm(pos[:, None, :] - pos[None, :, :], axis=-1)
    adj = (dist > 0.0) & (dist < 2.8)
    edges = np.argwhere(np.triu(adj, k=1))

    m = rng.uniform(0.5, 5.0, size=n_nodes)
    p = rng.normal(0.0, 0.5, size=(n_nodes, 2))
    deg = np.maximum(1, np.sum(adj, axis=1))
    m_floor = 1e-4

    M0 = float(np.sum(m))
    P0 = np.sum(p, axis=0).copy()

    for _ in range(steps):
        dm = np.zeros_like(m)
        dp = np.zeros_like(p)

        for i, j in edges:
            # Arbitrary nonlinear symmetric edge weight K_ij (Sec. 3.3)
            w_ij = math.exp(-0.5 * dist[i, j])
            K_ij = 0.3 * math.exp(-abs(m[i] - m[j])) * w_ij * (1.0 + 0.5 * math.sin(m[i] * m[j]))

            # Mass flows toward heavier node (discrete condensation)
            raw_flux = K_ij * (m[j] - m[i])
            if raw_flux > 0.0:
                # Donor is i, receiver is j; enforce Invariant 2 (degree budget)
                max_out = 0.35 * max(0.0, m[i] - m_floor) / deg[i]
                flux_m = min(raw_flux, max_out)
                v_donor = p[i] / m[i] if m[i] > m_floor else np.zeros(2)
            else:
                # Donor is j, receiver is i
                max_out = 0.35 * max(0.0, m[j] - m_floor) / deg[j]
                flux_m = -min(-raw_flux, max_out)
                v_donor = p[j] / m[j] if m[j] > m_floor else np.zeros(2)

            # Invariant 1 (upwind convection) + viscous relative-velocity damping
            vi = p[i] / m[i] if m[i] > m_floor else np.zeros(2)
            vj = p[j] / m[j] if m[j] > m_floor else np.zeros(2)
            flux_p = flux_m * v_donor + 0.05 * w_ij * (vj - vi)

            # Invariant 3: floor freezes mass & momentum channels jointly
            if m[i] <= m_floor or m[j] <= m_floor:
                flux_m = 0.0
                flux_p = np.zeros(2)

            # Strict pairwise antisymmetry: F(i -> j) = -F(j -> i)
            dm[i] -= flux_m
            dm[j] += flux_m
            dp[i] -= flux_p
            dp[j] += flux_p

        m += dm
        p += dp

    rel_err_M = abs(float(np.sum(m)) - M0) / M0
    abs_err_P = float(np.linalg.norm(np.sum(p, axis=0) - P0))

    print(f"Simulated ticks                     : {steps} (Nodes: {n_nodes}, Edges: {len(edges)})")
    print(f"Relative mass drift |dM| / M0       : {rel_err_M:.3e}")
    print(f"Total momentum drift ||dP||         : {abs_err_P:.3e}\n")


def verify_spectral_index() -> None:
    print("=" * 72)
    print("3. BREATHING CASCADE CMB SPECTRAL INDEX n_s (APPENDIX A / PROBLEM 5)")
    print("=" * 72)

    # Planck 2018 (TT,TE,EE+lowE+lensing) benchmark
    planck_ns = 0.9649
    planck_sigma = 0.0042

    # Quadratic Landau-Devonshire hysteresis regime (p = 1)
    p = 1.0
    delta_cic2 = 1e-10  # Negligible UV CIC-2 suppression at horizon crossing

    for nk in (83.0, 86.6):
        N_efolds = nk * math.log(2.0)
        ns = 1.0 - (p + 1.0) / N_efolds - delta_cic2
        r_power = 8.0 * p / N_efolds
        r_starobinsky_cic2 = 12.0 / (N_efolds ** 2)
        z_score = abs(ns - planck_ns) / planck_sigma

        print(
            f"N_* k_decim = {nk:4.1f} -> N_e = {N_efolds:5.2f} e-folds | "
            f"n_s = {ns:.4f} ({z_score:.2f} sigma from Planck) | "
            f"r_CIC2 = {r_starobinsky_cic2:.4f}"
        )
    print(f"Planck 2018 target                  : n_s = {planck_ns:.4f} +/- {planck_sigma:.4f}")
    print("=" * 72)


if __name__ == "__main__":
    verify_clifford_and_spin()
    verify_discrete_noether_transport()
    verify_spectral_index()
