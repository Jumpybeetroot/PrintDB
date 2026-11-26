---
id: references/fluid_cooling/impinging-jet-part-cooling
schema_version: 1
record_type: reference
domain: fluid_cooling
title: Part-Cooling Convection — Impinging Jets (Martin) & Bead-in-Crossflow (Churchill–Bernstein)
summary: Area-averaged Nusselt correlations for single round and slot nozzles impinging on a surface, cylinder-in-crossflow convection for a freshly extruded bead, and the resulting convective coefficient range for printer duct exit velocities.
tags:
  - part-cooling
  - impinging-jet
  - nusselt
  - convection
  - airflow
  - printsim
verification: datasheet
used_by:
  - printsim
variables:
  - symbol: "\\text{Re}"
    unit: dimensionless
    description: Jet Reynolds number U*D_h/nu based on mean nozzle exit velocity and nozzle hydraulic diameter
  - symbol: "D, S"
    unit: m
    description: Round nozzle exit diameter; slot hydraulic diameter S = 2B (twice the slot width B)
  - symbol: "H"
    unit: m
    description: Nozzle-exit-to-target distance
  - symbol: "r, x"
    unit: m
    description: Radius (round jet) or half-length from the jet axis (slot jet) of the target area over which Nu is averaged
  - symbol: "\\overline{\\text{Nu}}"
    unit: dimensionless
    description: Area-averaged Nusselt number h*D_h/k
  - symbol: "h"
    unit: W/(m^2*K)
    description: Area-averaged convective heat transfer coefficient
  - symbol: "k, \\nu, \\text{Pr}"
    unit: "W/(m*K), m^2/s, dimensionless"
    description: Air thermal conductivity, kinematic viscosity, and Prandtl number at film temperature
constants:
  air_thermal_conductivity_300k_w_per_mk: 0.02624
  air_kinematic_viscosity_300k_m2_per_s: 1.568e-5
  air_prandtl_300k_ratio: 0.707
  air_thermal_conductivity_325k_w_per_mk: 0.02816
  air_kinematic_viscosity_325k_m2_per_s: 1.807e-5
  air_prandtl_325k_ratio: 0.701
  jet_fully_turbulent_reynolds_ratio: 3000
  jet_laminar_reynolds_ratio: 1000
related_ids:
  - references/fluid_cooling/fan-pq-operating-point
  - references/thermal/hotend-lumped-thermal-model
  - components/fans/gdstime-gdb5015-24v-dual-ball
  - materials/generic-pla
  - references/thermal/road-cooling-interlayer-healing
  - references/thermal/semicrystalline-crystallization-kinetics-shrinkage
  - references/electromechanical/bldc-fan-electrical-model
sources:
  - type: paper
    title: Zuckerman & Lior (2006), Jet Impingement Heat Transfer — Physics, Correlations, and Numerical Modeling, Advances in Heat Transfer 39, pp. 565-631
    url: https://www.engineering.upenn.edu/~lior/lior%20papers/Jet%20Impingement%20Heat%20Transfer%20Ch06-P020039.pdf
    accessed: "2026-11-26"
    notes: Section on flow regimes (Re < 1000 laminar, Re > 3000 fully turbulent; example Nu_avg = 19 at Re = 2000 and 212 at Re = 100000 for H/D = 6, target spanning six diameters) and the correlation tables reproducing Martin (1977) for single round and single slot nozzles with validity ranges.
  - type: paper
    title: Altair Flow Simulator Solver Technical Manual — Impingement from a Single Hole (Martin correlation as given in Incropera & DeWitt Eq. 7.75)
    url: https://help.altair.com/flowsim/topics/internal/solver_technical_manual/general_functions_routines/gfr_single_jet_r.htm
    accessed: "2026-11-26"
    notes: Smooth single-expression form F = 2 Re^0.5 (1 + 0.005 Re^0.55)^0.5 and G in terms of A_r = D^2/(4 r^2); limits 2 <= H/D <= 12, 2000 <= Re <= 400000, 0.004 <= A_r <= 0.04.
  - type: paper
    title: F-Chart EES Heat Transfer Library — Single Slot Nozzle impinging jet (after the Heat Exchanger Design Handbook)
    url: https://fchartsoftware.com/ees/heat_transfer_library/impinging%20jets/hs3020.htm
    accessed: "2026-11-26"
    notes: Validity 2 < H/S < 10, 2 < x/S < 25, 3000 < Re < 90000 and check value Nu = 35.41 at Re = 10000, Pr = 0.7, H/S = 10, x/S = 5 (reproduced by Eq. 3 below).
  - type: paper
    title: Churchill–Bernstein equation (Wikipedia, citing Churchill & Bernstein 1977, J. Heat Transfer 99, 300-306)
    url: https://en.wikipedia.org/wiki/Churchill%E2%80%93Bernstein_equation
    accessed: "2026-11-26"
    notes: Surface-averaged cylinder-in-crossflow correlation, valid for Re*Pr >= 0.2, properties at film temperature, accuracy about 20 percent.
  - type: paper
    title: Engineering ToolBox — Dry Air Properties (1 atm)
    url: https://www.engineeringtoolbox.com/dry-air-properties-d_973.html
    accessed: "2026-11-26"
    notes: k, nu, Pr at 300 K and 325 K used in constants and the worked example.
updated: "2026-11-26"
---

## Overview

A part-cooling duct is a submerged air jet striking the freshly deposited layer. The convective coefficient it produces is not a property of the fan: it follows from the duct exit velocity (set by the operating point in `references/fluid_cooling/fan-pq-operating-point`), the outlet hydraulic diameter, and the standoff distance. The standard engineering description is Martin's (1977) area-averaged Nusselt correlations for single round and slot nozzles, tabulated in the Zuckerman & Lior review. A bead that is still suspended (bridges, overhang edges, the strand between nozzle and layer) is better described as a thin cylinder in crossflow.

## Governing Equations

### 1. Jet Reynolds Number and Regime
$$
\text{Re} = \frac{U\,D_h}{\nu}, \qquad D_h = D \ \text{(round)}, \qquad D_h = S = 2B \ \text{(slot of width } B\text{)}
$$
Jets behave as laminar for $\text{Re} < 1000$ and fully turbulent for $\text{Re} > 3000$, with a transition band between. The average coefficient follows from $h = \overline{\text{Nu}}\,k / D_h$ with properties at the film temperature.

### 2. Single Round Nozzle (Martin)
Averaged over a disc of radius $r$ centred on the jet axis:
$$
\frac{\overline{\text{Nu}}}{\text{Pr}^{0.42}} = \frac{D}{r}\;\frac{1 - 1.1\,D/r}{1 + 0.1\,(H/D - 6)\,D/r}\;F(\text{Re})
$$
$$
F = \begin{cases} 1.36\,\text{Re}^{0.574} & 2000 < \text{Re} < 30\,000 \\ 0.54\,\text{Re}^{0.667} & 30\,000 < \text{Re} < 120\,000 \\ 0.151\,\text{Re}^{0.775} & 120\,000 < \text{Re} < 400\,000 \end{cases}
\qquad\text{or}\qquad F \approx 2\,\text{Re}^{1/2}\left(1 + 0.005\,\text{Re}^{0.55}\right)^{1/2}
$$
Valid for $2 \le H/D \le 12$ and $2.5 \le r/D \le 7.5$ (relative nozzle area $A_r = D^2/4r^2$ between 0.004 and 0.04). The geometric factor is the textbook $G(A_r, H/D)$ rewritten with $\sqrt{A_r} = D/2r$.

### 3. Single Slot Nozzle (Martin)
Averaged over a strip extending $\pm x$ from the slot centreline:
$$
\frac{\overline{\text{Nu}}}{\text{Pr}^{0.42}} = \frac{1.53\,\text{Re}^{m}}{x/S + H/S + 1.39}, \qquad m = 0.695 - \left[\frac{x}{S} + \left(\frac{H}{S}\right)^{1.33} + 3.06\right]^{-1}
$$
Valid for $3000 < \text{Re} < 90\,000$, $2 \le H/S \le 10$, $2 \le x/S \le 25$.

### 4. Thin Bead as a Cylinder in Crossflow (Churchill–Bernstein)
For air velocity $U$ normal to a strand of diameter $d$ ($\text{Re}_d = U d / \nu$, valid for $\text{Re}_d \text{Pr} \ge 0.2$):
$$
\overline{\text{Nu}}_d = 0.3 + \frac{0.62\,\text{Re}_d^{1/2}\,\text{Pr}^{1/3}}{\left[1 + (0.4/\text{Pr})^{2/3}\right]^{1/4}}\left[1 + \left(\frac{\text{Re}_d}{282\,000}\right)^{5/8}\right]^{4/5}
$$

### 5. Bead Cooling Time Constant (derived, lumped capacitance)
For a bead of cross-section $A_c$, exposed perimeter $P_{\text{exp}}$, density $\rho_f$ and specific heat $c_{p,f}$, a lumped energy balance gives
$$
\tau_{\text{cool}} = \frac{\rho_f\,c_{p,f}\,A_c}{h\,P_{\text{exp}}}, \qquad \text{Bi} = \frac{h\,h_{\text{layer}}}{k_f}
$$
The lumped form is only trustworthy for $\text{Bi} \lesssim 0.1$; at fan-cooled $h$ a polymer bead is not isothermal through its thickness, and conduction into the previous layer is a parallel path this expression ignores.

## Assumptions & Valid Domain

- Martin's correlations describe a single, unconfined, steady jet striking a flat isothermal plate at right angles. Printer ducts are usually inclined, opposed pairs or rings, and the hot nozzle and heater block sit inside the footprint. Use the result as an order-of-magnitude anchor, not a calibrated value.
- Typical printer geometry often falls outside the fitted ranges: standoff below $H/D_h = 2$, target radius below $r/D = 2.5$, and for 5015-class blowers $\text{Re}$ below 2000–3000. Flag any evaluation outside the stated limits as an extrapolation.
- Churchill–Bernstein assumes a free cylinder with a freely developing boundary layer. A bead lying on the previous layer is shielded on its underside and partly immersed in the wall jet, so the free-cylinder $h$ is an upper bound.
- Correlation scatter is of order 20 percent even inside the valid range.

## Simulation Notes (`printsim` / `kalico`)

- Chain the models: fan P-Q curve and duct system curve give $Q^*$, then $U = Q^*/A_{\text{nozzle}}$, then $\text{Re}$, $\overline{\text{Nu}}$ and $h$. Because $\overline{\text{Nu}} \propto \text{Re}^{0.57\text{–}0.7}$, halving fan speed removes roughly a third of the convective coefficient rather than half.
- Evaluate $k$, $\nu$ and $\text{Pr}$ at the film temperature. In a heated chamber the jet is warmer, which lowers the driving temperature difference much more than it changes $h$.
- Convert to the lumped hotend model's ambient loss term with care: the same jet that cools the part also cools the heater block and nozzle unless a sock or shroud blocks it.

## Worked Example

Round duct outlet $D = 6\ \text{mm}$, standoff $H = 12\ \text{mm}$ ($H/D = 2$), averaging radius $r = 15\ \text{mm}$ ($r/D = 2.5$), air at film temperature $325\ \text{K}$ ($\nu = 1.807\times10^{-5}\ \text{m}^2/\text{s}$, $k = 0.02816\ \text{W/(m·K)}$, $\text{Pr} = 0.701$):
- $U = 10\ \text{m/s}$: $\text{Re} = 10 \times 0.006 / 1.807\times10^{-5} = 3320$; geometric factor $0.4(1 - 0.44)/(1 - 0.16) = 0.2667$; $F = 1.36 \times 3320^{0.574} = 142.8$; $\overline{\text{Nu}} = 0.701^{0.42} \times 0.2667 \times 142.8 = 32.8$; $h = 32.8 \times 0.02816 / 0.006 \approx 154\ \text{W/(m}^2\text{K)}$.
- $U = 30\ \text{m/s}$ (CPAP-class): $\text{Re} = 9961$, $F = 268.3$, $\overline{\text{Nu}} = 61.6$, $h \approx 289\ \text{W/(m}^2\text{K)}$. Tripling velocity raises $h$ by a factor of 1.9.
- Slot outlet $B = 2\ \text{mm}$ ($S = 4\ \text{mm}$), $H/S = 2$, $x/S = 2.5$, $U = 30\ \text{m/s}$: $\text{Re} = 6641$, $m = 0.571$, $\overline{\text{Nu}} = 34.1$, $h \approx 240\ \text{W/(m}^2\text{K)}$.
- Free strand $d = 0.45\ \text{mm}$ in $U = 5\ \text{m/s}$ crossflow: $\text{Re}_d = 124.5$, $\overline{\text{Nu}}_d = 5.73$, $h \approx 358\ \text{W/(m}^2\text{K)}$ — the small diameter, not a high velocity, is what makes thin strands cool quickly.
- Lumped estimate for a $0.45 \times 0.2\ \text{mm}$ PLA bead ($A_c = 0.0814\ \text{mm}^2$, $P_{\text{exp}} \approx 0.65\ \text{mm}$, $\rho_f = 1240\ \text{kg/m}^3$, $c_{p,f} = 1800\ \text{J/(kg·K)}$ from `materials/generic-pla`) at $h = 150\ \text{W/(m}^2\text{K)}$: $\tau_{\text{cool}} \approx 1.9\ \text{s}$ with $\text{Bi} = 150 \times 2\times10^{-4}/0.13 = 0.23$, i.e. already beyond the strict lumped limit.
