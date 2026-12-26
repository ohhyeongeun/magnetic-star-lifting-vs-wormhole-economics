# Magnetic-Ring Star Lifting vs. Traversable Wormhole Extraction: Why Solid-Body Scooping Fails and When Five Minutes of Exotic Matter Would Outcost a Century of Solar Harvest

**Author:** Hyeon-Geun Oh (`오현근` / `吳賢根`)  
**Affiliation:** Department of Land Management, College of Humanities and Social Sciences, Cheongju University, Cheongju, Republic of Korea  
**ORCID:** https://orcid.org/0009-0007-6327-2520  
**Version:** revised after v0.1.0 (Working Paper; DOI release pending)  
**Date:** December 22, 2026  

---

## Abstract

We formalize and quantitatively evaluate a three-part astroengineering thesis originally posed in Korean: that stellar matter cannot be harvested by mechanical solid-body scooping, that megascale magnetic-ring pinching (*Huff-n-Puff* star lifting) paired with an external collector provides the physically viable pathway, and that maintaining a traversable wormhole for even five minutes (300 s) would exceed the energy value of a century's worth of extracted solar plasma. Using standard SI physical constants (CODATA 2018 / IAU 2015 nominal values), we compute the radiative, gravitational, and magnetohydrodynamic barriers to mechanical extraction; evaluate magnetic pressure $P_B = B^2 / (2\mu_0)$, plasma beta, and 100-year mass-energy yields across six star-lifting power allocations; and compare those yields against the characteristic Morris–Thorne exotic-energy scale, and discuss energy-condition and quantum-inequality results that limit the comparison. Under an industrial baseline star lifter consuming $1\%$ of solar luminosity ($0.01\,L_\odot$) at $10\%$ lifting efficiency, a 100-year harvest yields $6.33 \times 10^{21}\ \mathrm{kg}$ ($1.06 \times 10^{-3}\,M_\oplus$), equivalent to $E_{\mathrm{rest}} = 5.69 \times 10^{38}\ \mathrm{J}$ (or $E_{\mathrm{fusion}} = 2.91 \times 10^{36}\ \mathrm{J}$ in H$\to$He fusion potential). By contrast, the characteristic exotic-energy scale $|E_{\mathrm{MT}}| = c^4 r_0 / G$ for a $1\ \mathrm{m}$ wormhole throat is $1.21 \times 10^{44}\ \mathrm{J}$—exceeding the 100-year rest-mass yield by a factor of $2.13 \times 10^5$ and the fusion yield by $4.16 \times 10^7$—while a $1\ \mathrm{km}$ throat reaches $1.21 \times 10^{47}\ \mathrm{J}$ ($2.13 \times 10^8\times$ $E_{\mathrm{rest}}$). The third part of the thesis therefore holds *if* the wormhole costs an energy of order $c^4 r_0/G$. That scale is not a lower bound: geometries with arbitrarily small *integrated* energy-condition violation exist (Visser, Kar, & Dadhich, 2003), and for them the ordering can reverse. We distinguish model calculations from empirical measurements and document all code and reproducibility metadata.

**Keywords:** star lifting, magnetic pinch, solar plasma extraction, traversable wormholes, exotic matter, quantum inequalities, astroengineering economics

---

## 1. Introduction

Extracting raw matter from a main-sequence star—commonly known as *star lifting*—offers the largest local baryonic resource base in a planetary system, predominantly hydrogen and helium for fusion fuel, stellar lifetime extension, or megastructure construction (Criswell, 1985; Beech, 2008). This working paper translates and tests an intuitive engineering thesis originally formulated by the author in Korean:

> *"어케 퍼오긴 가서 삽으로 떠올순 없잖아 자석들로 고리를 만들어서 눌러준 다음에 포집기로 가져와야해 웜홀로 퍼올수도 있기야 하겟지만 그랫다간 거기서 100년동안 퍼올리는 물질보다 5분 유지비가 더 비쌀듯"*  
> *(Translation: "How would you even scoop it up? You can't go there with a shovel. You have to build rings of magnets to squeeze it and bring it to a collector. Sure, you could pull it through a wormhole, but keeping it open for 5 minutes would probably cost more than 100 years of harvested material.")*

This paper is a companion conceptual study to the author's earlier repository on solar star-lifting budgets and far-future computation, `stellar-lifting-aestivation-limits-paper` (`v0.1.0`, DOI release pending; Oh, 2026). All numerical estimates presented below are reproducible **model calculations and theoretical scaling estimates** computed from standard SI constants via `scripts/compare_lifting_vs_wormhole.py`, not empirical observations.

### 1.1 Reference Physical Constants

All calculations adopt CODATA 2018 / IAU 2015 nominal values:

- Gravitational constant: $G = 6.67430 \times 10^{-11}\ \mathrm{m^3\,kg^{-1}\,s^{-2}}$
- Speed of light: $c = 2.99792458 \times 10^8\ \mathrm{m\,s^{-1}}$
- Reduced Planck constant: $\hbar = 1.054571817 \times 10^{-34}\ \mathrm{J\,s}$
- Vacuum permeability: $\mu_0 = 4\pi \times 10^{-7}\ \mathrm{H\,m^{-1}}$
- Solar mass, radius, luminosity, effective temperature: $M_\odot = 1.98847 \times 10^{30}\ \mathrm{kg}$, $R_\odot = 6.957 \times 10^8\ \mathrm{m}$, $L_\odot = 3.828 \times 10^{26}\ \mathrm{W}$, $T_{\mathrm{eff}} = 5772\ \mathrm{K}$
- Derived solar surface parameters: $g_\odot = 274.208\ \mathrm{m\,s^{-2}}$, $v_{\mathrm{esc}} = 617.68\ \mathrm{km\,s^{-1}}$, $\varepsilon_{\mathrm{esc}} = G M_\odot / R_\odot = 1.9077 \times 10^{11}\ \mathrm{J\,kg^{-1}}$, radiant flux $F_\odot = 6.294 \times 10^7\ \mathrm{W\,m^{-2}}$.

---

## 2. Physical Impossibility of Mechanical "Scooping"

A naive solid-body mechanical scoop inserted into the solar photosphere or chromosphere fails simultaneously on four physical fronts:

1. **Thermal Survival and Radiative Equilibrium:** At $1\,R_\odot$, the outgoing bolometric flux is $F_\odot = L_\odot / (4\pi R_\odot^2) \approx 6.294 \times 10^7\ \mathrm{W\,m^{-2}}$, giving an unshielded blackbody equilibrium temperature of $T_{\mathrm{eff}} = 5772\ \mathrm{K}$. This exceeds the melting or sublimation point of every known condensed-matter material (e.g., tungsten melts at $3695\ \mathrm{K}$ and graphite sublimates near $3900\ \mathrm{K}$ at low pressure). Active cooling cannot survive direct immersion without radiating away heat to a sink colder than the surrounding $4\pi$-steradian photospheric/coronal environment.
2. **Gravitational Extraction Work:** Surface gravity reaches $g_\odot \approx 274.2\ \mathrm{m\,s^{-2}}$ ($\approx 28\,g_\oplus$). Lifting 1 kg of solar matter from $R_\odot$ to infinity requires a minimum specific gravitational work of
   $$\varepsilon_{\mathrm{esc}} = \frac{G M_\odot}{R_\odot} \approx 1.9077 \times 10^{11}\ \mathrm{J\,kg^{-1}},$$
   corresponding to an escape speed $v_{\mathrm{esc}} \approx 617.7\ \mathrm{km\,s^{-1}}$—roughly five orders of magnitude larger than chemical bond energies and latent heats of vaporization ($\sim 10^6\ \mathrm{J\,kg^{-1}}$).
3. **Ionized Plasma State and MHD Coupling:** Solar atmospheric matter is a hot, partially to fully ionized hydrogen-helium plasma with high electrical conductivity and very large magnetic Reynolds number ($R_m \gg 1$). Rather than behaving as a granular solid that can be shoveled, it obeys magnetohydrodynamics (MHD) in the frozen-in flux regime: bulk forces are best exerted non-contact via electromagnetic fields.
4. **Hydrodynamic and Granular Ram Pressure:** Photospheric gas pressure ($\sim 10^4\ \mathrm{Pa}$) combined with convective granulation and supersonic/Alfvénic dynamic flows rapidly erodes, ablates, and destabilizes any rigid mechanical leading edge.

Consequently, non-contact electromagnetic manipulation is not merely an optimization over mechanical scooping—it is a physical necessity.

---

## 3. Magnetic-Ring Star Lifting (*Huff-n-Puff* Pinch & Collector)

### 3.1 Magnetic Pressure and Plasma Beta

Criswell (1985) and Beech (2008) describe electromagnetic star-lifting architectures—most notably the *Huff-n-Puff* concept—in which ring-shaped arrays of superconducting/megascale coils or particle-beam current loops encircle the star at low altitude. By modulating the ring current, the magnetic field cyclically compresses ("pinches") the stellar atmosphere while supporting the ring against solar gravity via magnetic levitation, driving ionized plasma outward along open polar magnetic nozzles toward a distant magnetic/electrostatic collector station.

The governing magnetic pressure is:

$$P_B = \frac{B^2}{2\mu_0}.$$

Comparing $P_B$ against representative solar atmospheric gas pressures ($P_{\mathrm{gas}} \sim 10^4\ \mathrm{Pa}$ in the photosphere, $\sim 1\ \mathrm{Pa}$ in the lower chromosphere, and $\sim 10^{-2}\ \mathrm{Pa}$ in the quiet corona) yields the plasma beta $\beta = P_{\mathrm{gas}} / P_B$ (Table 1).

| $B$ (T) | $P_B$ (Pa) | $P_B$ (atm) | $\beta_{\mathrm{photosphere}}$ | $\beta_{\mathrm{chromosphere}}$ | $\beta_{\mathrm{corona}}$ |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 0.01 | $3.98 \times 10^1$ | $3.93 \times 10^{-4}$ | $2.51 \times 10^2$ | $2.51 \times 10^{-2}$ | $2.51 \times 10^{-4}$ |
| 0.1 | $3.98 \times 10^3$ | $3.93 \times 10^{-2}$ | $2.51$ | $2.51 \times 10^{-4}$ | $2.51 \times 10^{-6}$ |
| 0.3 | $3.58 \times 10^4$ | $3.53 \times 10^{-1}$ | $2.79 \times 10^{-1}$ | $2.79 \times 10^{-5}$ | $2.79 \times 10^{-7}$ |
| 1.0 | $3.98 \times 10^5$ | $3.93$ | $2.51 \times 10^{-2}$ | $2.51 \times 10^{-6}$ | $2.51 \times 10^{-8}$ |
| 3.0 | $3.58 \times 10^6$ | $3.53 \times 10^1$ | $2.79 \times 10^{-3}$ | $2.79 \times 10^{-7}$ | $2.79 \times 10^{-9}$ |
| 10.0 | $3.98 \times 10^7$ | $3.93 \times 10^2$ | $2.51 \times 10^{-4}$ | $2.51 \times 10^{-8}$ | $2.51 \times 10^{-10}$ |
| 30.0 | $3.58 \times 10^8$ | $3.53 \times 10^3$ | $2.79 \times 10^{-5}$ | $2.79 \times 10^{-9}$ | $2.79 \times 10^{-11}$ |
| 100.0 | $3.98 \times 10^9$ | $3.93 \times 10^4$ | $2.51 \times 10^{-6}$ | $2.51 \times 10^{-10}$ | $2.51 \times 10^{-12}$ |

Even at $B = 1\ \mathrm{T}$, magnetic pressure dominates photospheric thermal pressure by a factor of $\sim 40$ ($\beta \approx 0.025$), demonstrating why magnetic confinement and nozzle redirection are physically viable at field strengths already achieved in terrestrial superconducting magnets.

### 3.2 100-Year Harvest Yields and Energy Leverage

For an input power $P_{\mathrm{in}} = f_L L_\odot$ converted into gravitational lifting power at efficiency $\eta$, the steady-state mass-extraction rate is:

$$\dot{M} = \frac{\eta f_L L_\odot}{\varepsilon_{\mathrm{esc}}} = \frac{\eta f_L L_\odot R_\odot}{G M_\odot}.$$

Over $t_{100} = 100\ \mathrm{yr} = 3.15576 \times 10^9\ \mathrm{s}$, the harvested mass is $M_{100} = \dot{M} t_{100}$, carrying a theoretical full rest-mass equivalent $E_{\mathrm{rest}} = M_{100} c^2$ and a realistic hydrogen-to-helium fusion potential (assuming solar hydrogen mass fraction $X = 0.73$ and $\sim 0.7\%$ conversion efficiency) of $E_{\mathrm{fusion}} = 0.007 X M_{100} c^2$ ($\varepsilon_{\mathrm{fus}} \approx 4.593 \times 10^{14}\ \mathrm{J\,kg^{-1}}$). Table 2 summarizes six model scenarios computed by `scripts/compare_lifting_vs_wormhole.py`.

| Scenario | $f_L$ | $\eta$ | $\dot{M}$ ($\mathrm{kg\,s^{-1}}$) | $M_{100}$ ($\mathrm{kg}$) | $M_{100}$ ($M_\oplus$) | $E_{\mathrm{rest}}$ (J) | $E_{\mathrm{fusion}}$ (J) | Fusion Gain ($E_{\mathrm{fus}}/E_{\mathrm{in}}$) |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Natural Solar Wind (baseline) | — | — | $1.50 \times 10^9$ | $4.73 \times 10^{18}$ | $7.93 \times 10^{-7}$ | $4.25 \times 10^{35}$ | $2.17 \times 10^{33}$ | — |
| Prototype | $10^{-4}$ | 0.10 | $2.01 \times 10^{10}$ | $6.33 \times 10^{19}$ | $1.06 \times 10^{-5}$ | $5.69 \times 10^{36}$ | $2.91 \times 10^{34}$ | $240.7\times$ |
| **Industrial (Baseline)** | **$10^{-2}$** | **0.10** | **$2.01 \times 10^{12}$** | **$6.33 \times 10^{21}$** | **$1.06 \times 10^{-3}$** | **$5.69 \times 10^{38}$** | **$2.91 \times 10^{36}$** | **$240.7\times$** |
| High-Output | $10^{-1}$ | 0.10 | $2.01 \times 10^{13}$ | $6.33 \times 10^{22}$ | $1.06 \times 10^{-2}$ | $5.69 \times 10^{39}$ | $2.91 \times 10^{37}$ | $240.7\times$ |
| Optimistic Max | $10^{-1}$ | 0.50 | $1.00 \times 10^{14}$ | $3.17 \times 10^{23}$ | $5.30 \times 10^{-2}$ | $2.85 \times 10^{40}$ | $1.45 \times 10^{38}$ | $1203.7\times$ |
| Dyson-Limit Theoretical | $1.0$ | 1.00 | $2.01 \times 10^{15}$ | $6.33 \times 10^{24}$ | $1.06$ | $5.69 \times 10^{41}$ | $2.91 \times 10^{39}$ | $2407.5\times$ |

Even at $\eta = 10\%$ efficiency, the fusion energy content of lifted plasma exceeds the gravitational lifting work by a factor of $\sim 241\times$ (and full rest-mass equivalence by $\sim 4.71 \times 10^4\times$), establishing strong thermodynamic leverage for magnetic star lifting.

![Magnetic Pinch Pressure and 100-Year Harvest](figures/fig2_magnetic_pressure_and_throughput.png)

### 3.3 Collector Thermodynamics and Engineering Bottlenecks

Unlike the lifting ring, the collector operates at cooler heliocentric distances where diffuse plasma plumes expand, decelerate, and neutralize. Key engineering bottlenecks include:

- **Coil Thermal Management & Radiation Hardening:** Maintaining superconducting or high-current-density normal-conducting rings near the photosphere requires extreme reflective shielding, active radiative cooling oriented away from the Sun, or pulsed beam-sustained current loops (Criswell, 1985).
- **Magnetic Reconnection & MHD Instabilities:** Rapid pinching triggers kink, sausage, and tearing instabilities that degrade nozzle collimation and return plasma to the chromosphere.
- **Angular Momentum & Orbital Drift:** Extracting asymmetric plasma jets transfers torque to the lifting rings and host star; counter-rotating polar or multi-ring geometries are required for long-term stability.
- **Plume Dispersion & Collection Efficiency:** Because the plasma jet travels across astronomical distances at hundreds of $\mathrm{km\,s^{-1}}$, charge exchange and magnetic expansion reduce capture fraction unless staged magnetic funnels decelerate the stream.

---

## 4. Traversable Wormhole Extraction Economics (5-Minute Window)

### 4.1 General-Relativistic Throat Constraints

In the static, spherically symmetric Morris–Thorne metric (Morris & Thorne, 1988),

$$ds^2 = -e^{2\Phi(r)} c^2 dt^2 + \frac{dr^2}{1 - b(r)/r} + r^2 (d\theta^2 + \sin^2\theta\,d\phi^2),$$

maintaining a traversable throat at $r = r_0$ requires the flare-out condition $b'(r_0) < 1$. Through the Einstein field equations, this demands violation of the null energy condition (NEC): $\rho c^2 + p_r < 0$, i.e., *exotic matter* with negative effective energy density in the frame of null geodesics (Visser, 1995).

### 4.2 Static vs. Dynamical 5-Minute Energy Proxies

We compute three order-of-magnitude benchmarks for a wormhole throat of radius $r_0$. None of them is a lower bound (Section 4.3).

1. **Characteristic Scale ($|E_{\mathrm{MT}}|$):**
   $$|M_{\mathrm{MT}}(r_0)| = \frac{c^2}{G} r_0, \qquad |E_{\mathrm{MT}}(r_0)| = \frac{c^4}{G} r_0.$$
   For $r_0 = 1\ \mathrm{m}$, $|M_{\mathrm{MT}}| \approx 1.35 \times 10^{27}\ \mathrm{kg}$ ($6.77 \times 10^{-4}\,M_\odot$) and $|E_{\mathrm{MT}}| \approx 1.21 \times 10^{44}\ \mathrm{J}$. For $r_0 = 1\ \mathrm{km}$, $|M_{\mathrm{MT}}| \approx 0.677\,M_\odot$ and $|E_{\mathrm{MT}}| \approx 1.21 \times 10^{47}\ \mathrm{J}$.
2. **Flat Cut-and-Paste Thin Shell:** Joining two copies of flat space at $r_0$ gives a surface energy density $-c^4/(2\pi G r_0)$ and a total of $-2c^4 r_0/G$ ($2.42 \times 10^{44}\ \mathrm{J}$ in magnitude at $r_0 = 1\ \mathrm{m}$). The total does not depend on the shell thickness, so making the layer thinner does not by itself reduce it. (Version 0.1.0 wrongly scaled the energy down in proportion to thickness.)
3. **Assumed 5-Minute Turnover ($E_{\mathrm{dyn}}$):** *If* all the exotic matter had to be replaced on the light-crossing timescale $t_c = r_0 / c$, then over $\tau = 300\ \mathrm{s}$ it undergoes $N_{300} = 300\,\mathrm{s}/(r_0/c)$ cycles. The throat radius cancels identically:
   $$E_{\mathrm{dyn}}(300\,\mathrm{s}) = |E_{\mathrm{MT}}(r_0)| \cdot \frac{\tau}{r_0 / c} = \frac{c^5}{G}\,\tau \approx 1.09 \times 10^{55}\ \mathrm{J},$$
   which is simply the fundamental general-relativistic luminosity scale ($c^5 / G \approx 3.63 \times 10^{52}\ \mathrm{W}$) multiplied by 300 seconds. This is an assumed pessimistic scenario, not a derived cost: a static solution needs no refresh.

| Throat Radius $r_0$ (m) | Static $\|M_{\mathrm{MT}}\|$ ($M_\odot$) | Static $\|E_{\mathrm{MT}}\|$ (J) | Flat Thin Shell (J) | Light-Crossing $t_c$ (s) | $E_{\mathrm{dyn}}$ (300 s, J) | FR Shell Proxy $\sqrt{r_0 \ell_P}$ (m) |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 0.01 | $6.77 \times 10^{-6}$ | $1.21 \times 10^{42}$ | $2.42 \times 10^{42}$ | $3.34 \times 10^{-11}$ | $1.09 \times 10^{55}$ | $4.02 \times 10^{-19}$ |
| **1.0** | **$6.77 \times 10^{-4}$** | **$1.21 \times 10^{44}$** | **$2.42 \times 10^{44}$** | **$3.34 \times 10^{-9}$** | **$1.09 \times 10^{55}$** | **$4.02 \times 10^{-18}$** |
| 10.0 | $6.77 \times 10^{-3}$ | $1.21 \times 10^{45}$ | $2.42 \times 10^{45}$ | $3.34 \times 10^{-8}$ | $1.09 \times 10^{55}$ | $1.27 \times 10^{-17}$ |
| 100.0 | $6.77 \times 10^{-2}$ | $1.21 \times 10^{46}$ | $2.42 \times 10^{46}$ | $3.34 \times 10^{-7}$ | $1.09 \times 10^{55}$ | $4.02 \times 10^{-17}$ |
| **1000.0** | **$0.677$** | **$1.21 \times 10^{47}$** | **$2.42 \times 10^{47}$** | **$3.34 \times 10^{-6}$** | **$1.09 \times 10^{55}$** | **$1.27 \times 10^{-16}$** |
| $10^5$ | $67.7$ | $1.21 \times 10^{49}$ | $2.42 \times 10^{49}$ | $3.34 \times 10^{-4}$ | $1.09 \times 10^{55}$ | $1.27 \times 10^{-15}$ |
| $6.96 \times 10^8$ ($R_\odot$) | $4.71 \times 10^5$ | $8.42 \times 10^{52}$ | $1.68 \times 10^{53}$ | $2.32$ | $1.09 \times 10^{55}$ | $1.06 \times 10^{-13}$ |

### 4.3 Ford–Roman Quantum Inequalities and the Visser–Kar–Dadhich Caveat

Two critical theoretical nuances must be stated honestly:

1. **Ford–Roman Quantum Inequalities (Ford & Roman, 1996):** Quantum field theory limits the magnitude and duration of negative energy densities sampled along timelike geodesics (e.g., $\hat{\rho}(\tau) \ge -\frac{3\hbar}{32\pi^2 c^3 \tau^4}$ for a massless scalar field with Lorentzian sampling in flat spacetime). For a macroscopic wormhole throat supported by quantum negative energy, the negative energy must typically be compressed into an extraordinarily thin layer far below the throat radius (scaling as $\sim \sqrt{r_0 \ell_P} \sim 10^{-18}\text{--}10^{-16}\ \mathrm{m}$ for $r_0 = 1\text{--}1000\ \mathrm{m}$), severely constraining practical stability and throughput.
2. **Arbitrarily Small Integrated Violations (Visser, Kar, & Dadhich, 2003):** Mathematically, one can construct piecewise static wormhole metrics where the *volume integral* quantifier $\int (\rho + p_r)\,dV$ of NEC-violating matter is arbitrarily small. The scale $c^4 r_0/G$ is therefore not a minimum, and the comparison in Section 5 reverses for any geometry whose integrated exotic energy falls below $4.7 \times 10^{-6}$ (against $E_{\mathrm{rest}}$) or $2.4 \times 10^{-8}$ (against $E_{\mathrm{fusion}}$) of that scale at $r_0 = 1\ \mathrm{m}$. Minimizing the total integrated exotic mass does push the geometry toward extreme pressure gradients, fine-tuned surrounding ordinary-matter shells, and unverified quantum stability. Crucially, no known physical mechanism exists to synthesize, trap, or sustain macroscopic exotic matter at all—let alone in an industrial plasma-extraction loop.

---

## 5. Head-to-Head Comparison: 100 Years Harvested vs. 5 Minutes Open

![100-Year Star Lifting vs. 5-Minute Wormhole Energy Scale](figures/fig1_lifting_vs_wormhole_energy.png)

Comparing the **Industrial Baseline** star lifter ($1\%\,L_\odot$, $\eta = 0.10$, 100-year harvest) against the wormhole characteristic scale $c^4 r_0/G$ yields the ratios below. They hold only if the real requirement is of that order; Section 4.3 explains why it could be far smaller.

- **$r_0 = 1\ \mathrm{m}$ Static Scale / 100-yr $E_{\mathrm{rest}}$:** $2.13 \times 10^5\times$ (over $212{,}000\times$ larger)
- **$r_0 = 1\ \mathrm{m}$ Static Scale / 100-yr $E_{\mathrm{fusion}}$:** $4.16 \times 10^7\times$ (over $41.6\text{ million}\times$ larger)
- **$r_0 = 1\ \mathrm{km}$ Static Scale / 100-yr $E_{\mathrm{rest}}$:** $2.13 \times 10^8\times$
- **$r_0 = 1\ \mathrm{km}$ Static Scale / 100-yr $E_{\mathrm{fusion}}$:** $4.16 \times 10^{10}\times$
- **Dyson-Limit (100% $L_\odot$, 100% eff.) vs. $r_0 = 1\ \mathrm{m}$ Static:** Even capturing *every watt* of the Sun's luminosity for a full century at 100% efficiency falls short of a single 1 m throat's static characteristic scale by a factor of **$212.6\times$** (and short of a 1 km throat by **$2.13 \times 10^5\times$**).
- **Assumed 5-Minute Turnover / 100-yr $E_{\mathrm{rest}}$:** $1.91 \times 10^{16}\times$.

Moreover, mass throughput through a $1\ \mathrm{m}$ throat at illustrative near-photospheric density ($\rho = 10^{-4}\ \mathrm{kg\,m^{-3}}$) and flow speed ($v = 10^5\ \mathrm{m\,s^{-1}}$) moves only $\sim 9.4 \times 10^3\ \mathrm{kg}$ in 5 minutes—completely negligible compared to $6.33 \times 10^{21}\ \mathrm{kg}$ harvested over 100 years by magnetic-ring star lifting.

---

## 6. Limitations, Open Engineering Problems, and Epistemic Notes

1. **Order-of-Magnitude Nature:** All star-lifting efficiencies ($\eta$), power allocations ($f_L$), and wormhole turnover assumptions are illustrative model parameters, not empirical engineering specifications.
2. **Negative Energy vs. Positive Power Bill:** General-relativistic exotic mass-energy ($|E_{\mathrm{MT}}|$) is a geometric stress-energy requirement rather than an ordinary electrical utility bill. Because no known physical reactor generates macroscopic negative energy, the energy comparison compares physical scales. It is neither a bound nor a literal cost.
3. **Unresolved Star-Lifting Engineering:** Megascale coil survivability, autonomous MHD stabilization against coronal mass ejections, radiative heat rejection near $1\,R_\odot$, and multi-AU plasma collector capture fractions remain unsolved engineering challenges.
4. **Prior Related Work Note:** This repository builds conceptually on `https://github.com/ohhyeongeun/stellar-lifting-aestivation-limits-paper` (`v0.1.0`), which currently has a pending DOI release and no minted Zenodo DOI.

---

## 7. AI-Assistance Disclosure

This working paper, its mathematical formatting, the reproducible Python simulation and plotting script (`scripts/compare_lifting_vs_wormhole.py`), the LaTeX manuscript (`paper/paper.tex`), and the Korean summary (`SUMMARY_KO.md`) were drafted and edited with AI assistance based on the author's original thesis, conceptual framing, and repository requirements. All cited references were verified against published bibliographic metadata with no fabricated DOIs or citations. The author retains full responsibility for the final content, interpretation, and scholarly accuracy.

In the revision of 26 December 2026, Claude (Anthropic) was used to check the bibliographic records against Crossref, and to draft the added source notes, keywords and limitations.

---

## 8. References

1. Beech, M. (2008). *Rejuvenating the Sun and Avoiding Other Global Catastrophes*. Astronomers' Universe. New York: Springer. https://doi.org/10.1007/978-0-387-68129-0
2. Criswell, D. R. (1985). Solar System Industrialization: Implications for Interstellar Migrations. In B. R. Finney & E. M. Jones (Eds.), *Interstellar Migration and the Human Experience* (pp. 50–87). Berkeley, CA: University of California Press. ISBN 0-520-05898-4.
3. Ford, L. H., & Roman, T. A. (1996). Quantum field theory constrains traversable wormhole geometries. *Physical Review D*, 53(10), 5496–5507. https://doi.org/10.1103/PhysRevD.53.5496
4. Morris, M. S., & Thorne, K. S. (1988). Wormholes in spacetime and their use for interstellar travel: A tool for teaching general relativity. *American Journal of Physics*, 56(5), 395–412. https://doi.org/10.1119/1.15620
5. Oh, H.-G. (2026). *stellar-lifting-aestivation-limits-paper* (`v0.1.0`, DOI release pending). GitHub. https://github.com/ohhyeongeun/stellar-lifting-aestivation-limits-paper
6. Visser, M. (1995). *Lorentzian Wormholes: From Einstein to Hawking*. Woodbury, NY: American Institute of Physics. ISBN 978-1-56396-394-0.
7. Visser, M., Kar, S., & Dadhich, N. (2003). Traversable Wormholes with Arbitrarily Small Energy Condition Violations. *Physical Review Letters*, 90(20), 201102. https://doi.org/10.1103/PhysRevLett.90.201102
