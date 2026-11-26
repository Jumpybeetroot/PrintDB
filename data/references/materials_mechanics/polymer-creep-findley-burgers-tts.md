---
id: references/materials_mechanics/polymer-creep-findley-burgers-tts
schema_version: 1
record_type: reference
domain: materials_mechanics
title: Polymer Creep & Stress Relaxation Models (Findley Power Law, Burgers, Time-Temperature Superposition)
summary: Findley power-law and Burgers four-element creep models with published parameters for polycarbonate and FFF-printed PLA, creep-to-relaxation conversion, WLF and Arrhenius time-temperature shifting, and a series-spring estimate of belt-tension and screw-preload retention in printed parts.
tags:
  - creep
  - stress-relaxation
  - viscoelasticity
  - findley
  - burgers
  - wlf
  - time-temperature-superposition
  - chamber
  - printsim
verification: datasheet
used_by:
  - printsim
variables:
  - symbol: "\\varepsilon(t)"
    unit: dimensionless
    description: Creep strain under constant stress at time t
  - symbol: "\\varepsilon_0, m, n"
    unit: "dimensionless, s^-n, dimensionless"
    description: Findley time-independent strain, power-law coefficient and time exponent
  - symbol: "E_1, \\eta_1"
    unit: "Pa, Pa*s"
    description: Burgers Maxwell-branch spring modulus and dashpot viscosity
  - symbol: "E_2, \\eta_2"
    unit: "Pa, Pa*s"
    description: Burgers Kelvin-Voigt-branch spring modulus and dashpot viscosity
  - symbol: "J(t), E_{rel}(t)"
    unit: "1/Pa, Pa"
    description: Creep compliance and stress-relaxation modulus
  - symbol: "a_T"
    unit: dimensionless
    description: Time-temperature shift factor relative to a reference temperature
  - symbol: "r(t)"
    unit: dimensionless
    description: Retained stiffness ratio J(0)/J(t) of the creeping part
  - symbol: "C_0"
    unit: dimensionless
    description: Initial stiffness share k_el / (k_el + k_p) of the elastic element in series with the polymer part
constants:
  wlf_c1_at_tg_ratio: 17.44
  wlf_c2_at_tg_k: 51.6
  gas_constant_j_per_mol_k: 8.314
  pc_findley_exponent_24c_ratio: 0.27
  pc_findley_exponent_75c_ratio: 0.34
  pc_findley_exponent_median_ratio: 0.35
  fff_tough_pla_0deg_100pct_burgers_e1_gpa: 1.53
  fff_tough_pla_0deg_100pct_burgers_e2_gpa: 12.2
  fff_tough_pla_0deg_100pct_burgers_eta1_gpa_s: 25200.0
  fff_tough_pla_0deg_100pct_burgers_eta2_gpa_s: 1880.0
  fff_tough_pla_90deg_100pct_burgers_e1_gpa: 2.01
  fff_tough_pla_90deg_100pct_burgers_e2_gpa: 10.8
  fff_tough_pla_90deg_100pct_burgers_eta1_gpa_s: 30800.0
  fff_tough_pla_90deg_100pct_burgers_eta2_gpa_s: 1560.0
  molded_tough_pla_burgers_e1_gpa: 1.79
  molded_tough_pla_burgers_e2_gpa: 15.1
  molded_tough_pla_burgers_eta1_gpa_s: 14500.0
  molded_tough_pla_burgers_eta2_gpa_s: 1190.0
related_ids:
  - references/materials_mechanics/mahieux-reifsnider-polymer-temp
  - references/dynamics/belt-stiffness-resonance
  - materials/generic-abs
  - materials/generic-asa
  - materials/generic-pc
  - materials/generic-pla
  - materials/generic-pa12-cf15
  - assemblies/gantries/voron-stock-abs-xy-joints-pair
  - references/materials_mechanics/bolted-joint-preload-stiffness
  - references/materials_mechanics/heat-set-inserts-printed-plastic
  - references/materials_mechanics/timing-belt-drive-statics
  - references/materials_mechanics/fff-orthotropic-laminate-infill
sources:
  - type: paper
    title: Caplan & Brinson (1982), Nonlinear Viscoelastic Characterization of Polycarbonate, NASA Contractor Report 166351
    url: https://ntrs.nasa.gov/api/citations/19820018516/downloads/19820018516.pdf
    accessed: "2026-11-26"
    notes: "Eq. 12-14 Findley power law with hyperbolic-sine stress dependence and stress-independent exponent; three-point fit Eq. 15-18; polycarbonate creep 24-95 C with exponent 0.27 (24 C) rising to 0.34 (75 C) in the parameter tables and a median 0.35 over stress levels."
  - type: paper
    title: Gebrehiwot, Espinosa-Leal, Andersson & Remes (2023), On the Short-Term Creep and Recovery Behaviors of Injection Molded and Additive-Manufactured Tough Polylactic Acid Polymer, J. Mater. Eng. Perform. 32, 10412-10430 (CC BY)
    url: https://acris.aalto.fi/ws/portalfiles/portal/128779050/s11665-023-08278-6.pdf
    accessed: "2026-11-26"
    notes: "Burgers creep compliance (Eq. 4-9) and Table 5 regression constants for FFF tough PLA (0.1 mm layers, 70-100 percent infill, 0/45/90 deg) and injection-moulded samples; 1 h creep + 30 min recovery at room temperature. DOI 10.1007/s11665-023-08278-6."
  - type: paper
    title: Roylance (2001), Engineering Viscoelasticity, MIT 3.11 course notes
    url: https://ocw.mit.edu/courses/3-11-mechanics-of-materials-fall-1999/d173f95347f59d59dd9b7387ab4303e7_MIT3_11F99_visco.pdf
    accessed: "2026-11-26"
    notes: "Eq. 47-50 shift factor, Arrhenius form with R = 8.314 J/(mol K) and WLF with 17.4 / 51.6 at T_ref = T_g; Laplace-plane relation between creep compliance and relaxation modulus."
  - type: paper
    title: Wikipedia, Time-temperature superposition and Williams-Landel-Ferry equation
    url: https://en.wikipedia.org/wiki/Time%E2%80%93temperature_superposition
    accessed: "2026-11-26"
    notes: "E(t,T) = E(t/a_T, T0); WLF constants 17.44 / 51.6 K at T_g (WLF article https://en.wikipedia.org/wiki/Williams%E2%80%93Landel%E2%80%93Ferry_equation), validity roughly T_g to T_g + 100 C, Arrhenius form below T_g, thermorheological-simplicity conditions. Cross-check of the Roylance notes."
updated: "2026-11-26"
---

## Overview

`references/materials_mechanics/mahieux-reifsnider-polymer-temp` gives the instantaneous modulus of a polymer versus temperature. This reference adds the time axis: how strain grows under a sustained load (creep), how a fixed deformation sheds force (stress relaxation), how temperature rescales time, and what that means for the two sustained loads printed printer parts carry, belt tension and screw preload.

## Governing Equations

### 1. Findley Power Law (long-term creep)
$$
\varepsilon(t) = \varepsilon_0 + m\,t^{\,n}, \qquad \varepsilon_0 = \varepsilon_0'\sinh\frac{\sigma}{\sigma_e}, \qquad m = m'\sinh\frac{\sigma}{\sigma_m}
$$
$n$ is taken as independent of stress; $\varepsilon_0'$, $m'$, $\sigma_e$, $\sigma_m$ are constants at a given temperature and moisture state. In the linear range the compliance is $J(t) = J_0\,[1 + (t/\tau)^n]$. From three readings at $t_1 < t_2 < t_3$ with $t_2/t_1 = t_3/t_2$:
$$
n = \frac{\log\!\left[(\varepsilon_3-\varepsilon_2)/(\varepsilon_2-\varepsilon_1)\right]}{\log(t_2/t_1)}
$$

### 2. Burgers Four-Element Model (short-term creep and recovery)
Maxwell element ($E_1$, $\eta_1$) in series with a Kelvin–Voigt element ($E_2$, $\eta_2$):
$$
J(t) = \frac{1}{E_1} + \frac{t}{\eta_1} + \frac{1}{E_2}\left(1 - e^{-E_2 t/\eta_2}\right)
$$
The three terms are instantaneous elasticity, irrecoverable viscous flow and delayed elasticity with retardation time $\eta_2/E_2$.

### 3. Creep to Relaxation
In the Laplace domain $s^2\,\bar{E}_{rel}(s)\,\bar{J}(s) = 1$. For a pure power law $J = A\,t^{\,n}$ this inverts exactly (derived, using $\Gamma(1+n)\Gamma(1-n) = n\pi/\sin n\pi$):
$$
E_{rel}(t)\,J(t) = \frac{\sin n\pi}{n\pi}
$$
which is 0.98 at $n = 0.1$ and 0.88 at $n = 0.27$, so the quasi-elastic shortcut $E_{rel}(t) \approx 1/J(t)$ is accurate to about 10 % for structural thermoplastics below $T_g$.

### 4. Time–Temperature Superposition
For a thermorheologically simple polymer, $E_{rel}(t, T) = E_{rel}(t/a_T, T_0)$ and $J(t,T) = J(t/a_T, T_0)$.
- Glassy state (below $T_g$, where printed structural parts must operate), Arrhenius: $\log_{10} a_T = \dfrac{E_a}{2.303\,R}\left(\dfrac{1}{T} - \dfrac{1}{T_0}\right)$, with $E_a$ fitted to data.
- From $T_g$ to about $T_g + 100\ \text{K}$, WLF: $\log_{10} a_T = \dfrac{-17.44\,(T - T_g)}{51.6 + (T - T_g)}$.

### 5. Tension / Preload Retention with a Series Elastic Element (derived, quasi-elastic)
A printed part of initial stiffness $k_p$ loaded through an elastic element $k_{el}$ (belt, screw) at fixed total displacement retains
$$
\frac{F(t)}{F_0} = \frac{r}{r\,(1-C_0) + C_0}, \qquad r(t) = \frac{J(0)}{J(t)}, \qquad C_0 = \frac{k_{el}}{k_{el} + k_p}
$$
A soft series element ($C_0 \to 0$: long belt, spring washer, sprung tensioner) keeps its force while the plastic creeps; a stiff one ($C_0 \to 1$: short steel screw through plastic) loses force in proportion to $r$.

## Published Parameters

| Material / condition | Model | Parameters | Test |
| :--- | :--- | :--- | :--- |
| Polycarbonate (bulk specimens) | Findley | $n = 0.27$ (24 °C) to $0.34$ (75 °C); median 0.35 over stress | Creep at 24–95 °C |
| FFF tough PLA, 100 % infill, 0° | Burgers | $E_1 = 1.53$, $E_2 = 12.2\ \text{GPa}$; $\eta_1 = 25200$, $\eta_2 = 1880\ \text{GPa·s}$ | 1 h creep, room temp. |
| FFF tough PLA, 100 % infill, 90° | Burgers | $E_1 = 2.01$, $E_2 = 10.8\ \text{GPa}$; $\eta_1 = 30800$, $\eta_2 = 1560\ \text{GPa·s}$ | same |
| Injection-moulded tough PLA | Burgers | $E_1 = 1.79$, $E_2 = 15.1\ \text{GPa}$; $\eta_1 = 14500$, $\eta_2 = 1190\ \text{GPa·s}$ | same |

No fitted Findley or Burgers constants for printed ABS, ASA, PC or PA-CF were found in an accessible source; for those, fit $\varepsilon_0$, $m$, $n$ to a filament maker's creep curve or a bench test.

## Assumptions & Valid Domain

- Linear viscoelasticity only holds at low stress; the PLA study saw nonlinear and secondary creep above roughly 7.5–15 MPa depending on infill direction, and the polycarbonate study a linear limit near 26 MPa (3800 psi) at room temperature that falls with temperature.
- Burgers constants fitted to a 1 h test must not be extrapolated: the $t/\eta_1$ term grows without bound and badly over-predicts long-term creep. Use the power law for hours-to-months estimates.
- WLF with "universal" constants is only a first guess and does not apply below $T_g$; semi-crystalline and fibre-filled filaments (PA-CF, PET-CF, PPS-CF) are not thermorheologically simple across their transitions.
- Moisture (nylons) and physical ageing shift creep curves as strongly as temperature and are not modelled here.

## Simulation Notes (`printsim` / `kalico`)

- Model slow loss of belt tension or clamp load with section 5, using $r(t)$ from a power law at chamber temperature (time rescaled by $a_T$) and the instantaneous modulus from the Mahieux–Reifsnider reference.
- Because $10^{n}$ is the strain-increment growth per decade of time, most relaxation that will ever matter in a print happens in the first heat soak; re-tension after it.

## Worked Example

**Stiffness retained by printed PLA (Burgers, 0°, 100 % infill, within the fitted hour).** $J(0) = 1/1.53 = 0.654\ \text{GPa}^{-1}$. At $t = 3600\ \text{s}$: $J = 0.654 + 3600/25200 + (1/12.2)(1 - e^{-12.2\times3600/1880}) = 0.654 + 0.143 + 0.082 = 0.878\ \text{GPa}^{-1}$, so $r = 0.744$ (at 600 s: $r = 0.863$). Retardation time $\eta_2/E_2 = 154\ \text{s}$.

**Retention.** With $r = 0.744$: a belt of stiffness $EA/L = 16900/1.4 = 1.2\times10^{4}\ \text{N/m}$ on a mount of $2\times10^{5}\ \text{N/m}$ has $C_0 = 0.057$ and keeps $0.744/(0.744\times0.943 + 0.057) = 98.1\,\%$ of its tension. An M3 screw clamping a 6 mm printed lug ($C_0 = 0.93$) keeps only $75.8\,\%$; at $r = 0.5$ the two cases keep 95 % and 52 %.

**Power-law time scale.** With $n = 0.27$ the time-dependent strain grows by $10^{0.27} = 1.86$ per decade; doubling it takes $2^{1/0.27} = 13\times$ longer.

**WLF.** At $T = T_g + 10\ \text{K}$: $\log_{10} a_T = -17.44\times10/61.6 = -2.83$, i.e. relaxation runs about 680 times faster than at $T_g$; at $T_g + 5\ \text{K}$ about 35 times.
