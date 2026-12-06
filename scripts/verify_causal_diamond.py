#!/usr/bin/env python3
"""
GSA-Model v8.0 — Causal Diamond & Lorentz Boost Invariance Verification (Lemma 7)
Author: Anton V. Kimberg (Rostov-on-Don, Russia, 2026)
License: Proprietary / All Rights Reserved (Patent Pending)

Reproduces the three numerical verifications of Lemma 7 (Sec. 2):
  1. Exact element-by-element invariance of causal covering links (Hasse diagram)
     in a 1+1D Lorentz-invariant causal diamond under a Lorentz boost (beta = 0.6).
  2. Invariance of mean causal in-degree and Lorentz-boost scaling of coordinate
     link intervals E[dt'] = gamma * E[dt] with zero spatial bias E[dx] = 0.
  3. Exact identity (residual 0.0) between asynchronous event-driven scheduling
     over causal dependencies and synchronous leapfrog wave evolution.
"""

import math
import numpy as np


def sprinkle_causal_diamond(n_points: int = 1200, T_span: float = 16.0, seed: int = 42) -> np.ndarray:
    """
    Generates a uniform Poisson sprinkling inside a 1+1D Alexandrov interval
    (causal diamond) defined in null coordinates u = (t + x)/sqrt(2), v = (t - x)/sqrt(2).
    Because du * dv = dt * dx, uniform sampling in [0, L_null]^2 is strictly Lorentz-invariant.
    """
    rng = np.random.default_rng(seed)
    L_null = T_span / math.sqrt(2.0)
    u = rng.uniform(0.0, L_null, size=n_points)
    v = rng.uniform(0.0, L_null, size=n_points)

    t = (u + v) / math.sqrt(2.0)
    x = (u - v) / math.sqrt(2.0)
    events = np.column_stack((t, x))
    # Sort by coordinate time for convenience (algorithm relies only on light cones)
    return events[np.argsort(events[:, 0])]


def lorentz_boost_1d(events: np.ndarray, beta: float = 0.6) -> np.ndarray:
    """Applies a 1+1D Lorentz boost with velocity beta = v/c (c = 1)."""
    gamma = 1.0 / math.sqrt(1.0 - beta * beta)
    t, x = events[:, 0], events[:, 1]
    t_prime = gamma * (t - beta * x)
    x_prime = gamma * (x - beta * t)
    return np.column_stack((t_prime, x_prime))


def extract_covering_links(events: np.ndarray) -> tuple[np.ndarray, set[tuple[int, int]]]:
    """
    Computes the causal partial order P (x < y iff dt > |dx|) and extracts the
    covering relations (links: x < y with no intermediate z such that x < z < y)
    using light-cone inequalities alone.
    """
    t = events[:, 0]
    x = events[:, 1]
    dt = t[None, :] - t[:, None]
    dx = np.abs(x[None, :] - x[:, None])

    # Strict causal precedence matrix C[i, j] = True iff event i precedes event j
    causal = (dt > dx) & (dt > 0.0)

    # Number of intervening events in Alexandrov interval [i, j]: (C @ C)[i, j]
    intervening = causal.astype(np.int32) @ causal.astype(np.int32)
    links_mask = causal & (intervening == 0)

    link_pairs = set(map(tuple, np.argwhere(links_mask)))
    return links_mask, link_pairs


def verify_boost_invariance(n_points: int = 1200, beta: float = 0.6) -> None:
    print("=" * 72)
    print("1. CAUSAL DIAMOND POISSON SPRINKLING & LORENTZ BOOST INVARIANCE (LEMMA 7)")
    print("=" * 72)

    events_rest = sprinkle_causal_diamond(n_points=n_points, T_span=16.0, seed=42)
    events_boost = lorentz_boost_1d(events_rest, beta=beta)

    links_rest_mask, links_rest = extract_covering_links(events_rest)
    links_boost_mask, links_boost = extract_covering_links(events_boost)

    sym_diff = links_rest.symmetric_difference(links_boost)
    mean_in_deg_rest = float(np.mean(np.sum(links_rest_mask, axis=0)))
    mean_in_deg_boost = float(np.mean(np.sum(links_boost_mask, axis=0)))

    # Coordinate link intervals
    idx_i, idx_j = np.where(links_rest_mask)
    dt_rest = events_rest[idx_j, 0] - events_rest[idx_i, 0]
    dx_rest = events_rest[idx_j, 1] - events_rest[idx_i, 1]
    dt_boost = events_boost[idx_j, 0] - events_boost[idx_i, 0]

    gamma = 1.0 / math.sqrt(1.0 - beta * beta)
    ratio_dt = float(np.mean(dt_boost) / np.mean(dt_rest))

    assert len(sym_diff) == 0, f"Lorentz invariance broken: {len(sym_diff)} differing links!"
    assert abs(mean_in_deg_rest - mean_in_deg_boost)  None:
    print("=" * 72)
    print("2. EVENT-DRIVEN SCHEDULING === SYNCHRONOUS LEAPFROG (RESIDUAL 0.0)")
    print("=" * 72)

    gamma_d = 0.02
    C = 1.0  # Exact dispersion in 1+1D (Lemma 2a)

    # Initial Gaussian pulse at n = 0 and n = 1
    x = np.arange(nx, dtype=np.float64)
    phi0 = np.exp(-0.5 * ((x - nx / 2.0) / 4.0) ** 2)
    phi1 = np.exp(-0.5 * ((x - nx / 2.0 - 1.0) / 4.0) ** 2)

    # 1) Synchronous coordinate-slice leapfrog
    phi_sync = np.zeros((nt, nx), dtype=np.float64)
    phi_sync[0] = phi0
    phi_sync[1] = phi1
    for n in range(1, nt - 1):
        for i in range(nx):
            im = (i - 1) % nx
            ip = (i + 1) % nx
            lap = phi_sync[n, ip] + phi_sync[n, im] - 2.0 * phi_sync[n, i]
            phi_sync[n + 1, i] = (2.0 - gamma_d) * phi_sync[n, i] - (1.0 - gamma_d) * phi_sync[n - 1, i] + C * lap

    # 2) Asynchronous event-driven execution ordered strictly by causal ancestry
    phi_event = {}
    in_degree = {}
    dependents = {}

    for i in range(nx):
        phi_event[(0, i)] = float(phi0[i])
        phi_event[(1, i)] = float(phi1[i])

    for n in range(1, nt - 1):
        for i in range(nx):
            ev = (n + 1, i)
            parents = [(n, (i - 1) % nx), (n, i), (n, (i + 1) % nx), (n - 1, i)]
            in_degree[ev] = len(parents)
            for p in parents:
                dependents.setdefault(p, []).append(ev)

    # Ready queue initialized with executed boundary events at depth 0 and 1
    ready = [(0, i) for i in range(nx)] + [(1, i) for i in range(nx)]
    executed_count = 0

    while ready:
        curr = ready.pop(0)
        for child in dependents.get(curr, []):
            in_degree[child] -= 1
            if in_degree[child] == 0:
                cn, ci = child
                im = (ci - 1) % nx
                ip = (ci + 1) % nx
                lap = phi_event[(cn - 1, ip)] + phi_event[(cn - 1, im)] - 2.0 * phi_event[(cn - 1, ci)]
                phi_event[child] = (
                    (2.0 - gamma_d) * phi_event[(cn - 1, ci)]
                    - (1.0 - gamma_d) * phi_event[(cn - 2, ci)]
                    + C * lap
                )
                ready.append(child)
                executed_count += 1

    phi_event_arr = np.array([[phi_event[(n, i)] for i in range(nx)] for n in range(nt)])
    max_residual = float(np.max(np.abs(phi_sync - phi_event_arr)))

    assert max_residual == 0.0, f"Event scheduling diverged from leapfrog: {max_residual}"

    print(f"Executed causal events              : {executed_count}")
    print(f"Max |Phi_event - Phi_leapfrog|      : {max_residual:.1f} (bit-exact identity)")
    print("=" * 72)


if __name__ == "__main__":
    verify_boost_invariance()
    verify_event_scheduling_vs_leapfrog()
