---
id: references/thermal/road-cooling-interlayer-healing
schema_version: 1
record_type: reference
domain: thermal
title: Deposited-Road Cooling, Neck Growth & Reptation-Based Interlayer Healing
summary: Lumped-capacity and 1-D conduction models of a freshly deposited road (Li / Sun / Bellehumeur; McIlroy & Olmsted), time above the glass transition, Pokluda viscous-sintering neck growth, and the non-isothermal healing integral (Yang & Pitchumani form) with WLF or Arrhenius relaxation times, with implications for layer time and chamber temperature.
tags:
  - thermal
  - road-cooling
  - interlayer-bonding
  - healing
  - reptation
  - weld-strength
  - layer-time
  - printsim
verification: datasheet
used_by:
  - printsim
variables:
  - symbol: "T(t), T_0, T_\\infty"
    unit: degC
    description: Road (or weld-line) temperature, deposition temperature, and envelope / chamber temperature
  - symbol: "h"
    unit: W/(m^2*K)
    description: Effective surface heat-transfer coefficient of the road (convection, optionally lumped with conduction to the substrate)
  - symbol: "A, P"
    unit: m^2, m
    description: Road cross-sectional area and perimeter
  - symbol: "\\lambda"
    unit: 1/s
    description: Lumped cooling rate hP/(rho c A); its inverse is the road cooling time constant
  - symbol: "v"
    unit: m/s
    description: Print (deposition) speed
  - symbol: "\\alpha"
    unit: m^2/s
    description: Polymer thermal diffusivity k/(rho c)
  - symbol: "\\tau_d(T), t_w(T)"
    unit: s
    description: Reptation (disengagement) time, or empirical welding time, at temperature T
  - symbol: "D_h"
    unit: dimensionless
    description: Degree of healing, interface strength over fully healed strength (0 to 1)
  - symbol: "\\chi / R_g"
    unit: dimensionless
    description: Chain interpenetration depth across the weld in units of the radius of gyration
  - symbol: "\\theta"
    unit: rad
    description: Sintering angle, asin(neck half-width / current particle radius)
  - symbol: "\\Gamma, \\mu, a_0"
    unit: N/m, Pa*s, m
    description: Melt surface tension, zero-shear viscosity, and initial filament radius in the sintering model
constants:
  abs_p400_density_kg_per_m3: 1050
  abs_p400_conductivity_low_w_per_m_k: 0.15
  abs_p400_conductivity_high_w_per_m_k: 0.19
  abs_p400_specific_heat_low_j_per_kgk: 1400
  abs_p400_specific_heat_high_j_per_kgk: 2400
  abs_p400_road_h_low_w_per_m2k: 50
  abs_p400_road_h_high_w_per_m2k: 100
  abs_p400_critical_sintering_temp_c: 200
  abs_p400_viscosity_200c_pa_s: 48000
  abs_p400_viscosity_220c_pa_s: 14000
  abs_p400_viscosity_240c_pa_s: 5100
  abs_p400_surface_tension_240c_n_per_m: 0.029
  pla_natural_convection_h_fitted_w_per_m2k: 25
  pc_wlf_c1_ratio: 3.0
  pc_wlf_c2_c: 160.0
  pc_wlf_reference_temp_c: 260.0
  pc_reptation_time_250c_s: 0.033
  pc_glass_transition_c: 140.0
  pc_diffusivity_alpha0_mm2_per_s: 0.16
  pc_diffusivity_slope_per_c: 0.0013
  peek_reptation_time_400c_s: 0.11
  peek_reptation_activation_energy_kj_per_mol: 57.3
related_ids:
  - references/thermal/semicrystalline-crystallization-kinetics-shrinkage
  - references/thermal/thermal-properties-vs-temperature-pvt
  - references/thermal/hotend-lumped-thermal-model
  - references/thermal/polymer-extrusion-rheology-graetz
  - references/thermal/enclosure-chamber-heat-balance
  - references/thermal/heated-bed-thermal-model
  - references/materials_mechanics/mahieux-reifsnider-polymer-temp
  - materials/generic-abs
  - materials/generic-pc
  - materials/generic-pla
  - materials/victrex-peek-450g
  - references/fluid_cooling/impinging-jet-part-cooling
  - references/fluid_cooling/melt-viscosity-cross-wlf-carreau-yasuda
  - references/fluid_cooling/bead-geometry-volumetric-flow
sources:
  - type: paper
    title: Li, Sun, Bellehumeur & Gu (2002), Investigation of Bond Formation in FDM Process, Solid Freeform Fabrication Symposium
    url: https://utw10945.utweb.utexas.edu/Manuscripts/2002/2002-45-Li.pdf
    accessed: "2026-11-26"
    notes: Section 2 — lumped-capacity road energy balance (Eq. 2), ABS P400 properties (k 0.15-0.19 W/mK and C 1400-2400 J/kgK over 50-250 C, rho 1050 kg/m3), h = 50-100 W/m2K, head speed 38.1 mm/s, 5 s to cool 270 -> 100 C; Section 3 — Pokluda sintering model, viscosities and surface tension.
  - type: paper
    title: Sun, Rizvi, Bellehumeur & Gu (2003), Experimental Study of the Cooling Characteristics of Polymer Filaments in FDM and Impact on the Mesostructures and Properties of Prototypes, Solid Freeform Fabrication Symposium
    url: https://utw10945.utweb.utexas.edu/Manuscripts/2003/2003-29-Bellehumeur.pdf
    accessed: "2026-11-26"
    notes: Eq. 2 non-isothermal degree of healing (their ref. 18 = Yang & Pitchumani, Macromolecules 35, 3213, 2002); Eq. 3 Arrhenius welding time for ABS P400; critical sintering temperature 200 C; healing counted only above Tg.
  - type: paper
    title: McIlroy & Olmsted (2017), Disentanglement Effects on Welding Behaviour of Polymer Melts during the Fused-Filament-Fabrication Method for Additive Manufacturing (arXiv 1703.09295)
    url: https://arxiv.org/pdf/1703.09295
    accessed: "2026-11-26"
    notes: Eqs. 2-5 1-D weld temperature model with alpha(T) = alpha0 (1 - B T); Eqs. 11-12 WLF reptation/Rouse times; Eq. 24 interpenetration integral; Table A.1 polycarbonate parameters (Tg 140 C, alpha0 0.16 mm2/s, B 1.3e-3 per C, C1 3, C2 160, T0 260 C, reptation time 0.033 s at 250 C).
  - type: paper
    title: Anderegg (2018), In-Situ Monitoring and Simulations of the Non-Isothermal Crystallization of FFF Printed Materials, MS thesis, Virginia Tech
    url: https://vtechworks.lib.vt.edu/bitstreams/6abb52e5-5b20-4247-abc7-93424b9f7379/download
    accessed: "2026-11-26"
    notes: Eqs. 2.1-2.5 isothermal t^(1/4) law, Bastien-Gillespie and Yang-Pitchumani non-isothermal forms; Table 4.2 PEEK reptation time 0.11 s at 400 C with Ea 57.3 kJ/mol; Eq. 4.18 crystallinity correction to healing.
  - type: paper
    title: Ramos, Mittermeier & Kiendl (2023), Experimental and numerical investigations on heat transfer in fused filament fabrication 3D-printed specimens (arXiv 2305.04307)
    url: https://arxiv.org/pdf/2305.04307
    accessed: "2026-11-26"
    notes: PLA natural-convection coefficient fitted to thermography, 20-30 W/m2K with 25 W/m2K the best match; cites a 5-60 W/m2K literature range; radiation neglected.
  - type: paper
    title: Seppala, Han, Hillgartner, Davis & Migler (2017), Weld formation during material extrusion additive manufacturing, Soft Matter 13 (NIST publication record)
    url: https://www.nist.gov/publications/weld-formation-during-material-extrusion-additive-manufacturing
    accessed: "2026-11-26"
    notes: Abstract only was accessible — source of the "equivalent isothermal weld time" concept; no equations or values are taken from it.
updated: "2026-11-26"
---

## Overview

Interlayer strength in FFF is set in the first second or so after deposition. A road lands at nozzle temperature on a cooler substrate; the interface jumps to an intermediate temperature and then decays toward the envelope temperature. While it is above $T_g$ (amorphous polymers) two things happen: the contact neck widens by viscous sintering, and chains reptate across the interface. Both stop when the interface vitrifies, so strength is a functional of the weld's temperature history $T(t)$. This record gives the cooling models that produce $T(t)$ and the kinetics that consume it.

## Governing Equations

### 1. Lumped Road Cooling (Li / Sun / Bellehumeur)
Energy balance on a road element of cross-section $A$, perimeter $P$, uniform over the section:
$$
\rho c A\,\frac{\partial T}{\partial t} = A\,\frac{\partial}{\partial x}\!\left(k\frac{\partial T}{\partial x}\right) - hP\,(T - T_\infty)
$$
Neglecting axial conduction, each element cools exponentially from the moment it is laid:
$$
T(t) = T_\infty + (T_0 - T_\infty)\,e^{-\lambda t}, \qquad \lambda = \frac{hP}{\rho c A}
$$
In the nozzle-fixed frame the steady profile behind the nozzle is $T - T_\infty = (T_0 - T_\infty)e^{-mx}$ with (derived from the balance above for constant properties)
$$
m = \frac{\sqrt{v^2 + 4\alpha\lambda} - v}{2\alpha} \;\xrightarrow{\;4\alpha\lambda \ll v^2\;}\; \frac{\lambda}{v}
$$
**Time above a threshold** $T_x$ (e.g. $T_g$ or a critical sintering temperature):
$$
t_x = \frac{1}{\lambda}\ln\frac{T_0 - T_\infty}{T_x - T_\infty}
$$

### 2. 1-D Weld-Line Conduction (McIlroy & Olmsted)
Across two stacked layers of height $H$ ($z \in [-H, H]$, interface at $z = 0$):
$$
\frac{\partial T}{\partial t} = \alpha(T)\,\frac{\partial^2 T}{\partial z^2}, \quad \alpha(T) = \alpha_0(1 - BT), \quad T(0, z) = \begin{cases} T_N, & z > 0 \\ T_a, & z < 0 \end{cases}, \quad T(t, \pm H) = T_a
$$
The interface starts at $(T_N + T_a)/2$ and decays on the scale $H^2/\alpha$.

### 3. Neck Growth by Viscous Sintering (Pokluda et al., as used by Li / Sun)
$$
\frac{d\theta}{dt} = \frac{\Gamma}{a_0\,\mu}\;\frac{2^{-5/3}\cos\theta\,\sin\theta\,(2 - \cos\theta)^{1/3}}{(1 - \cos\theta)\,(1 + \cos\theta)^{1/3}}, \qquad \theta = \sin^{-1}\!\frac{y}{a}
$$
with $y$ the neck half-width and $a$ the current radius. Integrated along $T(t)$ with $\mu(T)$; for ABS P400 growth is negligible below about 200 °C.

### 4. Healing (Reptation) Kinetics
Isothermal: $D_h = \sigma/\sigma_\infty = (t/\tau_r)^{1/4}$ and $G_c/G_{c\infty} = (t/\tau_r)^{1/2}$ for $t < \tau_r$. Non-isothermal (Yang & Pitchumani form, applied to FDM by Sun et al.):
$$
D_h(t) = \left[\int_0^t \frac{dt'}{t_w(T(t'))}\right]^{1/4}, \qquad D_h \le 1
$$
integrated only while $T > T_g$. Equivalent molecular statement (McIlroy & Olmsted):
$$
\frac{\chi}{R_g} = \left[36\int_{t_0}^{t_g} \frac{dt'}{\tau_d(T(t'))}\right]^{1/4}
$$
with bulk strength expected once $\chi \sim R_g$. Relaxation-time laws:
$$
\text{WLF:}\;\; \tau_d(T) = \tau_d^0\exp\!\left[\frac{-C_1 (T - T_0)}{T + C_2 - T_0}\right]; \qquad \text{Arrhenius:}\;\; \tau_r(T) = \tau_r^{*}\exp\!\left[\frac{E_a}{R}\left(\frac{1}{T} - \frac{1}{T_{\text{ref}}}\right)\right]
$$
(natural exponential in the WLF form, as written in the source). Multiplying the integral by $\tau_d(T_{\text{ref}})$ expresses the same history as an *equivalent isothermal weld time* at $T_{\text{ref}}$, the single-number ranking concept introduced by Seppala et al. (only their abstract was accessible, so this definition is the natural one implied by the integral, not a transcription of theirs).

For semi-crystalline polymers Anderegg scales healing by the mobile amorphous fraction on both sides of the interface, $D_h \to \tfrac12\bigl[(1 - X_{c1}/X_{c\infty})(1 - X_{c2}) + (1 - X_{c2}/X_{c\infty})(1 - X_{c1})\bigr] D_h$.

## Assumptions & Valid Domain

- Lumped model requires $\text{Bi} = h\,(A/P)/k \lesssim 0.1$: satisfied for sub-millimetre roads in still or gently moving air, not under an aggressive part-cooling jet.
- $h$ is the dominant uncertainty. Reported values span 5–60 W/(m²K) for natural convection (20–30 fitted for PLA by Ramos et al.), and 50–100 when conduction into the substrate is folded into $h$ as Li et al. do. A lumped road also ignores reheating by the next road and the next layer.
- Sun et al.'s Arrhenius welding time for ABS P400, $t_w = C\exp(Q_d/RT)$ with $Q_d = 388.7$ kJ/mol and $C = 1.080\times10^{-47}$ s, was fitted over a narrow range; the authors themselves call its extrapolation to 170 °C unphysical. It is recorded here for traceability only and is deliberately left out of `constants`.
- $t^{1/4}$ healing assumes instant intimate contact, equilibrium (unoriented) chains and no crystallisation. Nozzle shear leaves the weld partly disentangled and anisotropic, so reaching $\chi \ge R_g$ does not by itself guarantee bulk strength (McIlroy & Olmsted's central result).
- The Pokluda equation is transcribed from PDF text of Li (2002) / Sun (2003) in which the typeset fraction was linearised; it matches the standard published form but should be checked against Pokluda et al., AIChE J. 43 (1997) before use in new code.

## Simulation Notes (`printsim` / `kalico`)

- Minimum-ingredient pipeline: (1) $\lambda$ from road geometry, `density_g_per_cm3`, `specific_heat_j_per_kgk` and a chosen $h$; (2) $T(t)$; (3) accumulate $\int dt/\tau_d(T)$ until $T = T_g$; (4) report $D_h$ and time above $T_g$ per layer.
- Chamber temperature enters twice — as $T_\infty$ in the decay and through the starting interface temperature $(T_N + T_{\text{substrate}})/2$. Because $\tau_d$ varies by orders of magnitude between $T_N$ and $T_g$, raising the substrate/chamber temperature is far more effective than raising nozzle temperature by the same amount.
- Layer time: the *substrate* temperature a new road lands on is the previous layer's temperature after one layer time, $T_\infty + (T_0 - T_\infty)e^{-\lambda t_{\text{layer}}}$ in the lumped picture. Short layer times improve healing but leave the part above $T_g$ (slumping); use $t_x$ with $T_x = T_g$ as the lower bound on layer time for dimensional stability.

## Worked Example

**Road cooling (Li et al. conditions).** ABS P400, $T_0 = 270$ °C, $T_\infty = 70$ °C, $\rho = 1050$, $c = 1900$ (mid-range), elliptical road 0.5 × 0.25 mm (assumed): $A = 0.0982\ \text{mm}^2$, $P = 1.211\ \text{mm}$. With $h = 75$: $\lambda = 75 \times 1.211\times10^{-3}/(1050 \times 1900 \times 9.82\times10^{-8}) = 0.464\ \text{s}^{-1}$ ($1/\lambda = 2.16$ s), time to 100 °C $= \ln(200/30)/0.464 = 4.1$ s (3.1–6.1 s for $h = 100\text{–}50$), consistent with the paper's "5 s". $\text{Bi} = 75 \times (A/P)/0.17 = 0.036$. At $v = 38.1$ mm/s, $m = 12.17\ \text{m}^{-1}$ and $\lambda/v$ differ by 0.003 % — axial conduction is irrelevant.

**Chamber effect.** 0.45 × 0.2 mm rectangular road of `materials/generic-abs` ($\rho = 1040$, $c = 1400$, $T_g = 105$ °C), $T_0 = 250$ °C, $h = 25$: $\lambda = 0.248\ \text{s}^{-1}$. Time above $T_g$: 4.2 s in a 25 °C room, 5.8 s at 60 °C, 9.5 s at 90 °C.

**Weld healing (polycarbonate, McIlroy & Olmsted parameters).** $T_N = 250$ °C, $T_a = 95$ °C, $H = 0.3$ mm, $\alpha_0 = 0.16\ \text{mm}^2/\text{s}$, $B = 1.3\times10^{-3}\ \text{°C}^{-1}$. WLF: $\tau_d^0 = 0.033/e^{0.2} = 0.0270$ s at 260 °C; $\tau_d = 0.163$ s at 200 °C, 1.01 s at 172.5 °C, 219 s at 140 °C. Explicit finite differences (120 cells) of section 2 give the interface starting at 172.5 °C and reaching $T_g = 140$ °C at $t_g = 0.24$ s, with $\int dt/\tau_d = 0.134$, hence $\chi/R_g = (36 \times 0.134)^{1/4} = 1.48$ and an equivalent isothermal weld time at 250 °C of $0.134 \times 0.033 = 4.4$ ms. (The paper reports $t_g \approx 1$ s and $\chi \approx 2R_g$ for its full model, which also includes flow-modified reptation times; $t_g$ scales as $H^2/\alpha$, and this simplified re-computation is not a reproduction of its figures.)
