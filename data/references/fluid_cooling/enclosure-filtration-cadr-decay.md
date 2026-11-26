---
id: references/fluid_cooling/enclosure-filtration-cadr-decay
schema_version: 1
record_type: reference
domain: fluid_cooling
title: Enclosure Air Filtration — Packed-Bed (Ergun) Pressure Drop, Fan Operating Point, CADR & Well-Mixed Decay
summary: Ergun pressure drop through an activated-carbon pellet bed, filter-plus-fan operating point, clean-air delivery rate as single-pass efficiency times flow, and the well-mixed chamber balance giving equivalent air changes per hour, decay time and steady-state concentration for printer VOC and ultrafine-particle emissions.
tags:
  - enclosure
  - filtration
  - activated-carbon
  - hepa
  - cadr
  - voc
  - airflow
  - printsim
verification: datasheet
used_by:
  - printsim
variables:
  - symbol: "\\Delta p"
    unit: Pa
    description: Pressure drop across the filter bed or media
  - symbol: "v_s"
    unit: m/s
    description: Superficial (face) velocity Q/A_face
  - symbol: "D_p, \\epsilon, L"
    unit: "m, dimensionless, m"
    description: Equivalent spherical pellet diameter, bed void fraction, and bed depth
  - symbol: "\\eta_f"
    unit: dimensionless
    description: Single-pass removal efficiency of the filter for a given pollutant
  - symbol: "\\text{CADR}"
    unit: m^3/s
    description: Clean air delivery rate, eta_f*Q
  - symbol: "V"
    unit: m^3
    description: Free air volume of the enclosure
  - symbol: "E"
    unit: "ug/s or particles/s"
    description: Pollutant emission rate of the printer
  - symbol: "C(t)"
    unit: "ug/m^3 or particles/m^3"
    description: Well-mixed chamber concentration
constants:
  ergun_viscous_coefficient_ratio: 150
  ergun_inertial_coefficient_ratio: 1.75
  random_packed_sphere_porosity_ratio: 0.37
  ufp_emission_worst_case_particles_per_min: 6.1e10
  styrene_emission_worst_case_ug_per_min: 50
  caprolactam_emission_worst_case_ug_per_min: 183
  lactide_emission_worst_case_ug_per_min: 4
  hepa_air_cleaner_ufp_single_pass_efficiency_assumed_pct: 60
  carbon_filter_voc_single_pass_efficiency_assumed_pct: 70
  sealed_filtered_enclosure_voc_removal_measured_pct: 90
  sealed_filtered_enclosure_ufp_removal_measured_pct: 80
  air_dynamic_viscosity_300k_pa_s: 1.846e-5
related_ids:
  - references/fluid_cooling/fan-pq-operating-point
  - components/fans/gdstime-gdb5015-24v-dual-ball
  - materials/generic-abs
  - materials/generic-asa
  - references/thermal/enclosure-chamber-heat-balance
sources:
  - type: paper
    title: Ergun equation (Wikipedia, citing Ergun 1952, Chem. Eng. Prog. 48)
    url: https://en.wikipedia.org/wiki/Ergun_equation
    accessed: "2026-11-26"
    notes: Friction-factor form f_p = 150/Gr_p + 1.75 and the explicit pressure-drop form; equivalent Darcy–Forchheimer permeabilities.
  - type: paper
    title: Kozeny–Carman equation (Wikipedia)
    url: https://en.wikipedia.org/wiki/Kozeny%E2%80%93Carman_equation
    accessed: "2026-11-26"
    notes: Laminar limit of Ergun; porosity about 0.37 for randomly packed spheres; sphericity correction.
  - type: paper
    title: Air changes per hour (Wikipedia)
    url: https://en.wikipedia.org/wiki/Air_changes_per_hour
    accessed: "2026-11-26"
    notes: ACPH = 3600 s * Q/V; dC/dt = -ACH*C with solution C0*exp(-ACH*t); equivalent air changes eACH = CADR/V.
  - type: paper
    title: Clean air delivery rate (Wikipedia)
    url: https://en.wikipedia.org/wiki/Clean_air_delivery_rate
    accessed: "2026-11-26"
    notes: CADR as removal fraction times airflow through the device; rating applies to particles and to a new filter.
  - type: paper
    title: Azimi, Fazli & Stephens (2017), Predicting Concentrations of Ultrafine Particles and Volatile Organic Compounds Resulting from Desktop 3D Printer Operation and the Impact of Potential Control Strategies, J. Industrial Ecology 21(S1), DOI 10.1111/jiec.12578
    url: https://stacks.cdc.gov/view/cdc/207601/cdc_207601_DS1.pdf
    accessed: "2026-11-26"
    notes: Table 1 emission rates and the worst-case values modelled (6.1e10 particles/min UFP, 183 ug/min caprolactam, 50 ug/min styrene, 4 ug/min lactide); CADR of 100 and 300 m^3/h obtained as 60 percent single-pass efficiency times 167 and 500 m^3/h; 70 percent VOC efficiency assumed for carbon-impregnated filters; pilot sealed enclosure with recirculating gas and particle filtration measured at about 90 percent total-VOC and 80 percent UFP removal.
  - type: paper
    title: Engineering ToolBox — Dry Air Properties (1 atm)
    url: https://www.engineeringtoolbox.com/dry-air-properties-d_973.html
    accessed: "2026-11-26"
    notes: Dynamic viscosity 1.846e-5 kg/(m*s) and density 1.177 kg/m^3 at 300 K.
updated: "2026-11-26"
---

## Overview

A recirculating enclosure filter is a fan pushing chamber air through a particle filter and a bed of activated-carbon pellets. Its effectiveness is not set by the fan's free-air rating but by the flow that survives the filter's pressure drop, multiplied by the filter's single-pass efficiency. That product, the clean air delivery rate, together with the chamber volume fixes how fast VOC and ultrafine-particle concentrations decay and the level they settle at while printing.

## Governing Equations

### 1. Packed Carbon Bed — Ergun Equation
For a bed of depth $L$, pellet equivalent diameter $D_p$ and void fraction $\epsilon$ at superficial velocity $v_s = Q/A_{\text{face}}$:
$$
\Delta p = \underbrace{\frac{150\,\mu\,L}{D_p^2}\frac{(1-\epsilon)^2}{\epsilon^3}}_{a}\,v_s + \underbrace{\frac{1.75\,L\,\rho}{D_p}\frac{(1-\epsilon)}{\epsilon^3}}_{b}\,v_s^2
$$
The first (viscous, Kozeny–Carman) term dominates at low modified Reynolds number $\text{Gr}_p = \rho v_s D_p/[(1-\epsilon)\mu]$; the second is inertial. Randomly packed spheres have $\epsilon \approx 0.37$.

### 2. Fibrous Media (HEPA) as a Darcy Element
Fine fibrous media are modelled here as a purely viscous (Darcy) element, i.e. the linear term of Section 1 alone; this is a modelling assumption to be replaced by the filter's measured curve when available. With a rated point $(\Delta p_{\text{rated}}, v_{\text{rated}})$ from the filter datasheet:
$$
\Delta p_{\text{media}} \approx \Delta p_{\text{rated}}\,\frac{v_s}{v_{\text{rated}}}
$$

### 3. Filter System Curve and Operating Point
Stacked elements add, giving a system curve with both linear and quadratic terms, solved against the fan curve of `references/fluid_cooling/fan-pq-operating-point`:
$$
\Delta P_{\text{fan}}(Q^*) = \sum_k\left[a_k\frac{Q^*}{A_k} + b_k\left(\frac{Q^*}{A_k}\right)^2\right] + R_{\text{duct}}\,(Q^*)^2
$$

### 4. Clean Air Delivery Rate
$$
\text{CADR} = \eta_f\,Q^*
$$
evaluated per pollutant, since $\eta_f$ of a particle filter for gases and of a carbon bed for ultrafine particles are different numbers (CADR ratings themselves are defined for particles only).

### 5. Well-Mixed Chamber Balance
With emission rate $E$, leakage flow $Q_{\text{leak}}$ to the room, and a first-order wall-loss rate $k_{\text{dep}}$:
$$
V\frac{dC}{dt} = E - \left(Q_{\text{leak}} + \text{CADR} + k_{\text{dep}}V\right)C
$$
$$
\Lambda = \frac{Q_{\text{leak}} + \text{CADR}}{V} + k_{\text{dep}}, \qquad C(t) = C_{ss} + (C_0 - C_{ss})\,e^{-\Lambda t}, \qquad C_{ss} = \frac{E}{\Lambda V}
$$
$\text{CADR}/V$ is the equivalent air-change rate (eACH); $\text{ACH} = 3600\,Q/V$ per hour for $Q$ in m³/s. After the source stops, the time to fall to a fraction $\phi$ of the starting level is $t_\phi = \ln(1/\phi)/\Lambda$. The rate at which pollutant escapes to the room is $Q_{\text{leak}}\,C$.

## Assumptions & Valid Domain

- Ergun applies to a uniformly packed bed of roughly equal particles with the bed much wider than a pellet; a thin bed only a few pellets deep may bypass along the walls and deviate from the prediction. Cylindrical pellets need an equivalent diameter and sphericity correction.
- Single-pass efficiency is the weak link. The 70 percent VOC figure is an assumption made by Azimi et al. for carbon-impregnated filters, not a property of a thin pellet tray; carbon efficiency depends on residence time, compound, humidity and loading, and falls toward zero as the bed saturates. CADR values are defined for a new filter.
- The well-mixed model ignores gradients; a small enclosure stirred by its fans is plausibly close to mixed, but the concentration at a door gap when it is opened is the instantaneous $C$, not an average.
- Particle dynamics (coagulation, deposition, condensation growth) are folded into a single $k_{\text{dep}}$; ultrafine-particle number is not conserved the way VOC mass is.
- Emission rates span orders of magnitude between filaments and printers; the constants are the worst-case values one modelling study adopted.

## Simulation Notes (`printsim` / `kalico`)

- Build the filter system curve from Sections 1–3 and solve it with the same operating-point routine used for part-cooling ducts; the linear terms mean the solution is no longer the pure quadratic of the fan file.
- Hot chambers lower air density (less inertial drop) and raise viscosity (more viscous drop); recompute $a$ and $b$ at chamber temperature.
- A useful derived output is the purge time $t_{0.1} = \ln(10)/\Lambda$ before the door should be opened after a print.

## Worked Example

One `components/fans/gdstime-gdb5015-24v-dual-ball` (linear curve, $Q_{\max} = 2.53\times10^{-3}\ \text{m}^3/\text{s}$, $\Delta P_{\max} = 301.4\ \text{Pa}$) drawing chamber air at $300\ \text{K}$ ($\mu = 1.846\times10^{-5}\ \text{Pa·s}$, $\rho = 1.177\ \text{kg/m}^3$) through an assumed $80 \times 80\ \text{mm}$ tray ($A_{\text{face}} = 6.4\times10^{-3}\ \text{m}^2$) of $D_p = 4\ \text{mm}$ pellets, $L = 30\ \text{mm}$ deep, $\epsilon = 0.37$; no HEPA stage, no duct loss; chamber free volume $V = 0.1\ \text{m}^3$.
- $a = 150 \times 1.846\times10^{-5} \times 0.03 \times 0.63^2/(0.004^2 \times 0.37^3) = 40.7\ \text{Pa/(m/s)}$; $b = 1.75 \times 0.03 \times 1.177 \times 0.63/(0.004 \times 0.37^3) = 192\ \text{Pa/(m/s)}^2$.
- Solving $301.4\,(1 - Q/2.53\times10^{-3}) = a\,v_s + b\,v_s^2$ gives $Q^* = 2.22\times10^{-3}\ \text{m}^3/\text{s}$ ($8.0\ \text{m}^3/\text{h}$, 88 percent of free delivery), $v_s = 0.347\ \text{m/s}$, $\Delta p = 14.1 + 23.1 = 37.2\ \text{Pa}$, $\text{Gr}_p = 140$ (inertial term larger than viscous).
- With $\eta_f = 0.70$ for VOCs: $\text{CADR} = 5.6\ \text{m}^3/\text{h}$ and $\text{eACH} = 5.6/0.1 = 56\ \text{h}^{-1}$. Purge to 10 percent after printing: $t_{0.1} = \ln 10/56\ \text{h} = 2.5\ \text{min}$; to 1 percent: $4.9\ \text{min}$.
- Steady state while printing a worst-case styrene emitter ($E = 50\ \mu\text{g/min} = 3000\ \mu\text{g/h}$), sealed chamber, no wall loss: $C_{ss} = 3000/5.6 \approx 540\ \mu\text{g/m}^3$. Without the filter and with $1\ \text{h}^{-1}$ of leakage ($0.1\ \text{m}^3/\text{h}$) it would be $30\,000\ \mu\text{g/m}^3$.
- A second fan in parallel raises $Q^*$ to $3.63\times10^{-3}\ \text{m}^3/\text{s}$ (+64 percent): against this shallow tray the single fan already runs near free delivery, so its flow capacity, not the bed, is the limit. A deeper bed or an added HEPA stage moves the balance back toward the filter.
- The fan record's shut-off pressure was corrected from 47.1 Pa to 301.4 Pa on 2026-11-26 (`community_reported`). With the old value this example gave $Q^* = 1.48\times10^{-3}\ \text{m}^3/\text{s}$, $\text{CADR} = 3.7\ \text{m}^3/\text{h}$ and only +29 percent from a second fan, so the conclusions here depend strongly on that one input.
