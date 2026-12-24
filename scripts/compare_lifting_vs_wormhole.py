#!/usr/bin/env python3
"""
Quantitative comparison of magnetic-ring star lifting (100-year harvest)
versus traversable wormhole maintenance cost (5-minute window).

All model calculations are derived from standard SI physical constants
(CODATA 2018 / IAU 2015 nominal values). Order-of-magnitude assumptions
are explicitly parameterized and saved alongside outputs for full
reproducibility.
"""

from __future__ import annotations

import csv
import json
import math
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

# ---------------------------------------------------------------------------
# Fundamental physical and solar constants (SI)
# ---------------------------------------------------------------------------
G = 6.67430e-11           # m^3 kg^-1 s^-2 (CODATA 2018)
C = 2.99792458e8          # m s^-1 (exact)
HBAR = 1.054571817e-34    # J s (exact)
MU_0 = 4.0 * math.pi * 1e-7  # H m^-1
SIGMA_SB = 5.670374419e-8 # W m^-2 K^-4 (exact)
K_B = 1.380649e-23        # J K^-1 (exact)
M_P = 1.67262192369e-27   # kg

M_SUN = 1.98847e30        # kg (IAU 2015 nominal)
R_SUN = 6.957e8           # m  (IAU 2015 nominal)
L_SUN = 3.828e26          # W  (IAU 2015 nominal)
T_EFF_SUN = 5772.0        # K  (IAU 2015 nominal)
M_EARTH = 5.97217e24      # kg

SEC_PER_YEAR = 365.25 * 86400.0
T_HARVEST_YR = 100.0
T_HARVEST_S = T_HARVEST_YR * SEC_PER_YEAR
T_WORMHOLE_S = 300.0      # 5 minutes

# Solar derived quantities
G_SUN = G * M_SUN / (R_SUN ** 2)
V_ESC_SUN = math.sqrt(2.0 * G * M_SUN / R_SUN)
EPS_ESC_SUN = G * M_SUN / R_SUN
FLUX_SUN = L_SUN / (4.0 * math.pi * R_SUN ** 2)
X_HYDROGEN = 0.73
FUSION_EFF = 0.007        # pp-chain H -> He rest-mass conversion fraction
EPS_FUSION = FUSION_EFF * X_HYDROGEN * (C ** 2)  # J/kg of bulk solar plasma
L_PLANCK = math.sqrt(HBAR * G / (C ** 3))

# Natural solar wind baseline (~1.5e9 kg/s)
MDOT_SOLAR_WIND = 1.5e9   # kg/s

ROOT = Path(__file__).resolve().parent.parent
DATA_DIR = ROOT / "data"
FIG_DIR = ROOT / "figures"


def compute_star_lifting_scenarios() -> list[dict]:
    """Compute 100-year magnetic-ring star-lifting yields."""
    scenarios = [
        {"name": "Natural Solar Wind (baseline)", "f_L": 0.0, "eta": 1.0, "mdot_override": MDOT_SOLAR_WIND},
        {"name": "Prototype (0.01% L_sun, 10% eff.)", "f_L": 1e-4, "eta": 0.10, "mdot_override": None},
        {"name": "Industrial (1% L_sun, 10% eff.)", "f_L": 1e-2, "eta": 0.10, "mdot_override": None},
        {"name": "High-Output (10% L_sun, 10% eff.)", "f_L": 1e-1, "eta": 0.10, "mdot_override": None},
        {"name": "Optimistic Max (10% L_sun, 50% eff.)", "f_L": 1e-1, "eta": 0.50, "mdot_override": None},
        {"name": "Dyson-Limit Theoretical (100% L_sun, 100% eff.)", "f_L": 1.0, "eta": 1.0, "mdot_override": None},
    ]

    rows = []
    for sc in scenarios:
        p_in = sc["f_L"] * L_SUN
        if sc["mdot_override"] is not None:
            mdot = sc["mdot_override"]
            p_lift = mdot * EPS_ESC_SUN
            p_in = p_lift
        else:
            p_lift = p_in * sc["eta"]
            mdot = p_lift / EPS_ESC_SUN

        m_100 = mdot * T_HARVEST_S
        e_rest_100 = m_100 * (C ** 2)
        e_fus_100 = m_100 * EPS_FUSION
        e_in_100 = p_in * T_HARVEST_S
        gain_fus = e_fus_100 / e_in_100 if e_in_100 > 0 else float("nan")
        gain_rest = e_rest_100 / e_in_100 if e_in_100 > 0 else float("nan")

        rows.append({
            "scenario": sc["name"],
            "f_L": sc["f_L"],
            "eta": sc["eta"],
            "power_input_W": p_in,
            "mass_rate_kg_s": mdot,
            "mass_100yr_kg": m_100,
            "mass_100yr_M_sun": m_100 / M_SUN,
            "mass_100yr_M_earth": m_100 / M_EARTH,
            "E_rest_100yr_J": e_rest_100,
            "E_fusion_100yr_J": e_fus_100,
            "E_input_100yr_J": e_in_100,
            "fusion_energy_leverage": gain_fus,
            "rest_mass_energy_leverage": gain_rest,
        })
    return rows


def compute_magnetic_pressure_table() -> list[dict]:
    """Compute magnetic pressure P_B = B^2 / (2 mu_0) and plasma beta."""
    p_gas_photosphere = 1.0e4  # Pa (representative solar photosphere order of magnitude)
    p_gas_chromosphere = 1.0   # Pa (representative lower chromosphere)
    p_gas_corona = 1.0e-2      # Pa (representative quiet corona)

    b_values = [0.01, 0.1, 0.3, 1.0, 3.0, 10.0, 30.0, 100.0]
    rows = []
    for b in b_values:
        p_b = (b ** 2) / (2.0 * MU_0)
        rows.append({
            "B_tesla": b,
            "P_B_Pa": p_b,
            "P_B_atm": p_b / 101325.0,
            "beta_photosphere": p_gas_photosphere / p_b,
            "beta_chromosphere": p_gas_chromosphere / p_b,
            "beta_corona": p_gas_corona / p_b,
        })
    return rows


def compute_wormhole_estimates() -> list[dict]:
    """
    Compute order-of-magnitude Morris-Thorne exotic mass-energy requirements
    and light-crossing turnover proxies over tau = 300 s (5 minutes).

    Models included:
    - Classical static throat scale: |E_MT| = (c^4 / G) * r_0
      (|M_MT| = (c^2 / G) * r_0).
      This is a characteristic scale of some Morris-Thorne geometries, not a lower
      bound: Visser, Kar & Dadhich (2003) construct traversable wormholes whose
      integrated energy-condition violation is arbitrarily small.
    - Flat cut-and-paste thin shell: |E_shell| = 2 (c^4 / G) * r_0. The surface energy
      density -c^4 / (2 pi G r_0) does not depend on the shell thickness, so
      concentrating exotic matter in a thinner layer does not by itself lower the total.
    - Dynamical refresh over 300 s: N_300 = 300 s / (r_0 / c). This is an assumption
      (full replacement every light-crossing time); a static solution needs no refresh.
    - Plasma mass-flow capacity upper bound at throat for reference density
      rho_plasma = 1e-4 kg/m^3 (dense chromospheric/photospheric plasma) and
      thermal/pinch flow speed v_flow = 1e5 m/s.
    """
    radii_m = [0.01, 1.0, 10.0, 100.0, 1000.0, 1.0e5, 6.957e8]
    rho_ref = 1.0e-4   # kg/m^3 (illustrative near-photospheric plasma)
    v_flow = 1.0e5     # m/s

    rows = []
    for r0 in radii_m:
        m_mt = (C ** 2 / G) * r0
        e_mt = m_mt * (C ** 2)
        t_cross = r0 / C
        n_refresh_300 = T_WORMHOLE_S / t_cross
        e_dyn_300 = e_mt * n_refresh_300

        # Flat (zero exterior mass) cut-and-paste shell: 4 pi r0^2 * c^4 / (2 pi G r0)
        e_shell_flat = 2.0 * e_mt

        # Ford-Roman quantum inequality shell scale proxy (dimensional estimate: sqrt(r0 * l_P))
        delta_fr_proxy = math.sqrt(r0 * L_PLANCK)
        e_qi_density_300 = (3.0 * HBAR) / (32.0 * (math.pi ** 2) * (C ** 3) * (T_WORMHOLE_S ** 4))

        # Throat cross-sectional mass flow in 5 minutes (unobstructed plasma proxy)
        area = math.pi * (r0 ** 2)
        mdot_wh = rho_ref * v_flow * area
        m_wh_300 = mdot_wh * T_WORMHOLE_S

        rows.append({
            "throat_radius_m": r0,
            "M_exotic_static_kg": m_mt,
            "M_exotic_static_M_sun": m_mt / M_SUN,
            "E_exotic_static_J": e_mt,
            "E_exotic_flat_thin_shell_J": e_shell_flat,
            "t_light_crossing_s": t_cross,
            "N_refresh_5min": n_refresh_300,
            "E_exotic_dynamic_5min_proxy_J": e_dyn_300,
            "FR_shell_thickness_proxy_m": delta_fr_proxy,
            "FR_neg_energy_density_300s_J_m3": e_qi_density_300,
            "plasma_mass_5min_kg_proxy": m_wh_300,
        })
    return rows


def generate_figures(lifting_rows: list[dict], mag_rows: list[dict], wh_rows: list[dict]) -> None:
    FIG_DIR.mkdir(parents=True, exist_ok=True)
    plt.rcParams.update({
        "font.size": 10,
        "axes.titlesize": 11.5,
        "axes.labelsize": 10.5,
        "legend.fontsize": 9,
        "figure.dpi": 200,
    })

    # --- Figure 1: Energy Comparison (log10 J) ---
    fig, ax = plt.subplots(figsize=(9.5, 5.2))

    # Reference horizontal lines for 100-year magnetic star-lifting yields
    baseline_row = lifting_rows[2]   # 1% L_sun, 10% eff
    dyson_row = lifting_rows[5]      # 100% L_sun, 100% eff

    radii = np.array([r["throat_radius_m"] for r in wh_rows])
    e_static = np.array([r["E_exotic_static_J"] for r in wh_rows])
    e_dyn = np.array([r["E_exotic_dynamic_5min_proxy_J"] for r in wh_rows])

    ax.loglog(radii, e_static, "o-", color="#b91c1c", linewidth=2.2, markersize=6,
              label=r"Wormhole characteristic scale $c^4 r_0 / G$ (not a lower bound)")
    ax.loglog(radii, e_dyn, "^:", color="#7f1d1d", linewidth=1.8, markersize=5,
              label=r"Assumed full refresh each $r_0/c$ for 300 s: $c^5 (300\,\mathrm{s})/G$")

    ax.axhline(baseline_row["E_rest_100yr_J"], color="#1d4ed8", linestyle="-", linewidth=2.0,
               label=r"Star lifting 100 yr $E_{\mathrm{rest}}$ (1% $L_\odot$, $\eta=0.10$)")
    ax.axhline(baseline_row["E_fusion_100yr_J"], color="#2563eb", linestyle="--", linewidth=1.6,
               label=r"Star lifting 100 yr $E_{\mathrm{fusion}}$ (1% $L_\odot$, $\eta=0.10$)")
    ax.axhline(dyson_row["E_rest_100yr_J"], color="#0f766e", linestyle="-.", linewidth=1.8,
               label=r"Theoretical 100 yr $E_{\mathrm{rest}}$ (100% $L_\odot$, $\eta=1.0$)")

    ax.set_xlabel("Wormhole Throat Radius $r_0$ (m)")
    ax.set_ylabel("Characteristic Energy (J)")
    ax.set_title("100-Year Magnetic Star-Lifting Yield vs. 5-Minute Wormhole Exotic-Energy Scale")
    ax.grid(True, which="both", alpha=0.25, linestyle="--")
    ax.legend(loc="lower right", frameon=True, framealpha=0.92, fontsize=8.3)
    ax.set_ylim(1e33, 1e62)

    fig.tight_layout()
    fig.savefig(FIG_DIR / "fig1_lifting_vs_wormhole_energy.png", bbox_inches="tight")
    plt.close(fig)

    # --- Figure 2: Magnetic Pressure vs. Solar Atmospheric Layers & Lifting Mass ---
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11.0, 4.6))

    b_arr = np.linspace(0.01, 100.0, 400)
    p_b_arr = (b_arr ** 2) / (2.0 * MU_0)

    ax1.loglog(b_arr, p_b_arr, color="#1d4ed8", linewidth=2.2, label=r"$P_B = B^2 / (2\mu_0)$")
    ax1.axhline(1e4, color="#b45309", linestyle="--", linewidth=1.5, label=r"Photosphere $P_{\mathrm{gas}} \sim 10^4$ Pa")
    ax1.axhline(1.0, color="#059669", linestyle="-.", linewidth=1.5, label=r"Lower chromosphere $\sim 1$ Pa")
    ax1.axhline(1e-2, color="#6d28d9", linestyle=":", linewidth=1.6, label=r"Quiet corona $\sim 10^{-2}$ Pa")
    ax1.set_xlabel("Magnetic Field Strength $B$ (T)")
    ax1.set_ylabel("Pressure (Pa)")
    ax1.set_title("Magnetic Pinch Pressure vs. Solar Layers")
    ax1.grid(True, which="both", alpha=0.25, linestyle="--")
    ax1.legend(loc="upper left", fontsize=8.2, frameon=True)

    # Right panel: 100-year harvested mass by scenario
    short_labels = ["Solar\nWind", "Proto.\n0.01% $L_\\odot$", "Indust.\n1% $L_\\odot$",
                    "High\n10% $L_\\odot$", "Opt. Max\n10% / 50%", "Dyson\n100% $L_\\odot$"]
    masses = [r["mass_100yr_kg"] for r in lifting_rows]
    colors = ["#64748b", "#93c5fd", "#3b82f6", "#1d4ed8", "#0f766e", "#064e3b"]
    bars = ax2.bar(short_labels, masses, color=colors, edgecolor="#1e293b", linewidth=0.6)
    ax2.set_yscale("log")
    ax2.set_ylabel("100-Year Harvested Mass (kg)")
    ax2.set_title("100-Year Mass Harvest Across Power Allocations")
    ax2.grid(True, axis="y", which="both", alpha=0.25, linestyle="--")
    ax2.set_ylim(1e18, 1e26)

    for bar, val in zip(bars, masses):
        ax2.text(bar.get_x() + bar.get_width() / 2.0, val * 1.4,
                 f"{val:.1e}", ha="center", va="bottom", fontsize=7.5, rotation=0)

    fig.tight_layout()
    fig.savefig(FIG_DIR / "fig2_magnetic_pressure_and_throughput.png", bbox_inches="tight")
    plt.close(fig)


def main() -> None:
    DATA_DIR.mkdir(parents=True, exist_ok=True)
    lifting_rows = compute_star_lifting_scenarios()
    mag_rows = compute_magnetic_pressure_table()
    wh_rows = compute_wormhole_estimates()

    # Key headline ratios (Industrial 1% L_sun, 10% eff. vs 1 m and 1 km throat)
    ind = lifting_rows[2]
    dyson = lifting_rows[5]
    wh_1m = next(r for r in wh_rows if abs(r["throat_radius_m"] - 1.0) < 1e-9)
    wh_1km = next(r for r in wh_rows if abs(r["throat_radius_m"] - 1000.0) < 1e-9)

    summary = {
        "constants": {
            "G_m3_kg_s2": G,
            "c_m_s": C,
            "hbar_J_s": HBAR,
            "mu_0_H_m": MU_0,
            "M_sun_kg": M_SUN,
            "R_sun_m": R_SUN,
            "L_sun_W": L_SUN,
            "T_eff_sun_K": T_EFF_SUN,
            "g_sun_m_s2": G_SUN,
            "v_esc_sun_m_s": V_ESC_SUN,
            "eps_esc_J_kg": EPS_ESC_SUN,
            "flux_sun_W_m2": FLUX_SUN,
            "eps_fusion_J_kg": EPS_FUSION,
            "t_harvest_s": T_HARVEST_S,
            "t_wormhole_s": T_WORMHOLE_S,
            "l_planck_m": L_PLANCK,
        },
        "headline_comparisons": {
            "industrial_100yr_mass_kg": ind["mass_100yr_kg"],
            "industrial_100yr_mass_M_earth": ind["mass_100yr_M_earth"],
            "industrial_100yr_E_rest_J": ind["E_rest_100yr_J"],
            "industrial_100yr_E_fusion_J": ind["E_fusion_100yr_J"],
            "wh_1m_static_E_J": wh_1m["E_exotic_static_J"],
            "wh_1m_dynamic_5min_E_J": wh_1m["E_exotic_dynamic_5min_proxy_J"],
            "wh_1km_static_E_J": wh_1km["E_exotic_static_J"],
            "wh_1km_dynamic_5min_E_J": wh_1km["E_exotic_dynamic_5min_proxy_J"],
            "ratio_wh1m_static_to_ind_E_rest": wh_1m["E_exotic_static_J"] / ind["E_rest_100yr_J"],
            "ratio_wh1m_static_to_ind_E_fusion": wh_1m["E_exotic_static_J"] / ind["E_fusion_100yr_J"],
            "ratio_wh1km_static_to_ind_E_rest": wh_1km["E_exotic_static_J"] / ind["E_rest_100yr_J"],
            "ratio_wh1km_static_to_ind_E_fusion": wh_1km["E_exotic_static_J"] / ind["E_fusion_100yr_J"],
            "ratio_wh1m_dyn5m_to_ind_E_rest": wh_1m["E_exotic_dynamic_5min_proxy_J"] / ind["E_rest_100yr_J"],
            "break_even_fraction_of_static_scale_1m_E_rest": ind["E_rest_100yr_J"] / wh_1m["E_exotic_static_J"],
            "break_even_fraction_of_static_scale_1m_E_fusion": ind["E_fusion_100yr_J"] / wh_1m["E_exotic_static_J"],
            "ratio_wh1m_static_to_dyson_E_rest": wh_1m["E_exotic_static_J"] / dyson["E_rest_100yr_J"],
            "ratio_wh1km_static_to_dyson_E_rest": wh_1km["E_exotic_static_J"] / dyson["E_rest_100yr_J"],
        },
        "star_lifting_scenarios": lifting_rows,
        "magnetic_pressure_table": mag_rows,
        "wormhole_estimates": wh_rows,
    }

    with open(DATA_DIR / "results.json", "w", encoding="utf-8") as f:
        json.dump(summary, f, indent=2)

    for fname, rows in [
        ("star_lifting_scenarios.csv", lifting_rows),
        ("magnetic_pressure_table.csv", mag_rows),
        ("wormhole_estimates.csv", wh_rows),
    ]:
        with open(DATA_DIR / fname, "w", newline="", encoding="utf-8") as f:
            writer = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
            writer.writeheader()
            writer.writerows(rows)

    generate_figures(lifting_rows, mag_rows, wh_rows)
    print("HEADLINE SUMMARY:")
    print(json.dumps(summary["headline_comparisons"], indent=2))
    print(f"g_sun = {G_SUN:.3f} m/s^2, v_esc = {V_ESC_SUN:.2f} m/s, flux = {FLUX_SUN:.3e} W/m^2")
    print(f"eps_esc = {EPS_ESC_SUN:.4e} J/kg, eps_fusion = {EPS_FUSION:.4e} J/kg")
    print(f"Wrote outputs to {DATA_DIR} and {FIG_DIR}")


if __name__ == "__main__":
    main()
