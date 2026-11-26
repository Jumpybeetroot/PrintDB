---
id: references/dynamics/friction-stribeck-lugre-stick-slip
schema_version: 1
record_type: reference
domain: dynamics
title: Friction Models for Motion Axes — Coulomb + Viscous, Stribeck Curve, LuGre Dynamic Model, Stick-Slip & Equivalent Damping
summary: Static friction laws with a Stribeck velocity term, the LuGre bristle-state model and its steady state and small-signal limit, stick-slip conditions for a spring-driven mass, Coulomb friction expressed as an amplitude-dependent equivalent damping ratio of a vibrating axis, and how linear-guideway seal drag and preload enter the friction force.
tags:
  - friction
  - stribeck
  - lugre
  - stick-slip
  - coulomb-damping
  - linear-rail
  - seal-drag
  - damping
  - printsim
  - kalico
verification: datasheet
used_by:
  - printsim
  - kalico
variables:
  - symbol: "F_C, F_S"
    unit: N
    description: Coulomb (kinetic) friction level and static (break-away) level, F_S >= F_C
  - symbol: "F_v, v_S"
    unit: "N*s/m, m/s"
    description: Viscous friction coefficient and Stribeck velocity (speed scale over which friction falls from F_S to F_C)
  - symbol: "z"
    unit: m
    description: LuGre internal state, average bristle deflection
  - symbol: "\\sigma_0, \\sigma_1"
    unit: "N/m, N*s/m"
    description: LuGre bristle (pre-sliding) stiffness and bristle damping coefficient
  - symbol: "g(v)"
    unit: m
    description: Steady-state bristle deflection as a function of sliding speed
  - symbol: "X"
    unit: m
    description: Vibration amplitude of the axis at the friction interface
  - symbol: "\\zeta_{\\text{eq}}"
    unit: dimensionless
    description: Equivalent viscous damping ratio of Coulomb friction at amplitude X
  - symbol: "S, \\mu_r"
    unit: "N, dimensionless"
    description: Load-independent guideway resistance from wipers, seals and grease (PrintDB seal_drag_n) and guideway friction coefficient
constants:
  hiwin_guideway_friction_coefficient_ratio: 0.004
  hiwin_load_dominated_friction_threshold_pct: 10
  hiwin_mg_z1_preload_max_fraction_of_c_dyn_ratio: 0.02
  olsson_illustrative_stribeck_velocity_mm_per_s: 10
related_ids:
  - references/materials_mechanics/hertzian-linear-rail-contact
  - references/materials_mechanics/rolling-element-life-load-rating
  - references/dynamics/damping-models-rayleigh-modal-conversions
  - references/dynamics/belt-stiffness-resonance
  - references/dynamics/time-integration-newmark-hht-generalized-alpha
  - references/dynamics/system-identification-least-squares-kalman
  - references/materials_mechanics/leadscrew-ballscrew-z-axis
  - references/fluid_cooling/filament-drive-buckling-bowden-friction
  - components/linear_rails/ldo-mgn12h
  - components/linear_rails/ldo-mgn9h
  - components/linear_rails/hiwin-mgn12h
  - components/linear_rails/hiwin-hgh15ca
  - assemblies/toolheads/voron-stealthburner-cw2-revo-baseline
sources:
  - type: paper
    title: Olsson (1996), Control Systems with Friction, doctoral thesis, Department of Automatic Control, Lund Institute of Technology
    url: https://lup.lub.lu.se/search/files/4768278/8840259.pdf
    accessed: "2026-11-26"
    notes: Classical static models with stiction (eq. 2.6); Stribeck parameterisation F(v) = F_C + (F_S - F_C) exp(-|v/v_S|^delta_S) + F_v v with delta_S = 1 (Tustin), 0.5 to 1 (Bo and Pavelescu) and 2 (Armstrong-Helouvry) (eq. 2.7); LuGre model dz/dt = v - |v| z / g(v), F = sigma_0 z + sigma_1 dz/dt + F_v v, g(v) from eq. 3.5 and steady state eq. 3.3; linearisation at rest as a spring sigma_0 with damper sigma_1 + F_v (eqs. 3.13-3.14); Table 3.1 illustrative parameters; Example 4.1 stick-slip set-up and the statement that no limit cycle occurs when F_S = F_C.
  - type: paper
    title: Stribeck curve (Wikipedia)
    url: https://en.wikipedia.org/wiki/Stribeck_curve
    accessed: "2026-11-26"
    notes: Boundary, mixed and hydrodynamic lubrication regimes; Hersey number (viscosity times speed over load per unit length) as the abscissa.
  - type: paper
    title: West Virginia University MAE 340 Vibrations, Section 2.7 Other Forms of Damping (lecture slides)
    url: https://community.wvu.edu/~bpbettig/MAE340/Lecture_2_7_other_forms_of_damping.pdf
    accessed: "2026-11-26"
    notes: Equivalent viscous coefficient of Coulomb damping c_eq = 4 mu N / (pi omega X), chosen to dissipate the same energy per cycle, valid for steady-state response with F_0 much larger than mu N.
  - type: paper
    title: Coulomb damping (Wikipedia)
    url: https://en.wikipedia.org/wiki/Coulomb_damping
    accessed: "2026-11-26"
    notes: Free vibration with dry friction decays linearly with slope 2 mu m g omega_n / (pi k) (equivalent to 4 F / k per cycle) at unchanged frequency, and can stop away from the original rest position.
  - type: datasheet
    title: HIWIN GmbH, Linear Guideways catalogue (GW-11-7-EN-2401-K), section 2.6.1 Frictional resistance and Table 3.75 MG preload identifiers
    url: https://www.albeco.com.pl/pl/katalog/preview/hiwin-linear-guideways-accessories.pdf
    accessed: "2026-11-26"
    notes: F = mu x W + S (eq. F 2.8) with friction coefficient about 0.004; at loads of 10 percent or less of the dynamic load rating most resistance comes from wipers, grease and friction between rolling elements; MGN/MGW preload Z1 is 0 to 0.02 C_dyn, Z0 is 0 to 3 um reduced play.
updated: "2026-11-26"
---

## Overview

Friction on a printer axis is small against belt and inertia forces, yet it sets three things a linear model misses: a dead band in which the carriage can rest away from its commanded position, an amplitude-dependent contribution to the damping of the axis resonance, and the possibility of jerky motion at very low speed. This file gives the static laws, the LuGre dynamic model used when direction reversals matter, and the guideway formula that ties them to the `seal_drag_n` and `preload` fields of PrintDB `linear_rails` records.

## Governing Equations

### 1. Coulomb, Viscous and Static Friction
$$
F = F_C\,\operatorname{sgn}(v) + F_v\,v \quad (v \ne 0), \qquad |F| \le F_S \quad (v = 0)
$$
At rest the friction force equals the applied force up to the break-away level $F_S$.

### 2. Stribeck Curve
Between boundary and full-film lubrication the sliding force falls with speed before the viscous term takes over:
$$
F_{ss}(v) = \left[F_C + (F_S - F_C)\,e^{-|v/v_S|^{\delta_S}}\right]\operatorname{sgn}(v) + F_v\,v
$$
$\delta_S = 1$ is Tustin's form, $\delta_S = 2$ the Gaussian form used below.

### 3. LuGre Dynamic Model
$$
\dot z = v - \frac{|v|}{g(v)}\,z, \qquad g(v) = \frac{1}{\sigma_0}\left[F_C + (F_S - F_C)\,e^{-(v/v_S)^2}\right], \qquad F = \sigma_0 z + \sigma_1 \dot z + F_v v
$$
At constant speed $z_{ss} = g(v)\operatorname{sgn}(v)$, so $F = \sigma_0 g(v)\operatorname{sgn}(v) + F_v v$, which is exactly the curve of Section 2. Linearised at rest the interface is a spring $\sigma_0$ in parallel with a damper $\sigma_1 + F_v$: a mass $m$ held only by friction has
$$
\omega_0 = \sqrt{\sigma_0/m}, \qquad \zeta_0 = \frac{\sigma_1 + F_v}{2\sqrt{\sigma_0 m}}
$$
and the pre-sliding displacement before break-away is of order $F_S/\sigma_0$.

### 4. Stick-Slip of a Spring-Driven Mass
For $m\ddot x = k(y - x) - F$ with the drive end moving at $\dot y = v_0$ (the belt or screw as spring $k$):
- **Local criterion (derivation):** perturbing steady sliding gives $m\,\delta\ddot x + \left(c + F_{ss}'(v_0)\right)\delta\dot x + k\,\delta x = 0$, so sliding is unstable wherever the Stribeck slope is more negative than the other damping $c$. For $\delta_S = 2$ the steepest slope is $-0.858\,(F_S - F_C)/v_S$ at $v = v_S/\sqrt2$.
- **Break-away criterion (derivation):** with a sudden drop from $F_S$ to $F_C$ the mass leaves rest with the spring over-stretched by $(F_S - F_C)/k$, overshoots, and sticks again if its velocity returns to zero. Without damping it always does. With damping ratio $\zeta$ it does so only below
$$
v_c = \kappa(\zeta)\,\frac{F_S - F_C}{\sqrt{k m}}, \qquad \kappa = 2.03,\ 1.23,\ 0.79,\ 0.43 \ \text{for}\ \zeta = 0.02,\ 0.05,\ 0.1,\ 0.2
$$
($\kappa$ evaluated numerically from the damped free response). No limit cycle occurs if $F_S = F_C$.

### 5. Coulomb Friction as Equivalent Damping
A friction force $F_C$ dissipates $4 F_C X$ per cycle of amplitude $X$; a viscous damper dissipates $\oint c\dot x\,dx = \pi c\,\omega X^2$. Equating the two:
$$
c_{\text{eq}} = \frac{4 F_C}{\pi\,\omega\,X}, \qquad \zeta_{\text{eq}} = \frac{c_{\text{eq}}}{2 m \omega_n} = \frac{2 F_C}{\pi k X} \quad (\omega = \omega_n)
$$
Free vibration decays linearly by $4F_C/k$ per cycle and stops anywhere inside the dead band $|x| \le F_S/k$.

### 6. Linear Guideway Resistance
$$
F_{\text{rail}} = \mu_r\,W + S, \qquad \mu_r \approx 0.004
$$
$W$ is the load on the block and $S$ the load-independent resistance. HIWIN states that below 10 % of the dynamic load rating $S$ (wipers, grease, ball-to-ball friction) dominates.

## Assumptions & Valid Domain

- $\zeta_{\text{eq}}$ assumes near-sinusoidal motion with the driving force well above $F_C$; it grows without bound as $X \to F_C/k$, where the motion sticks and the linearisation fails.
- The LuGre parameters $\sigma_0$, $\sigma_1$, $v_S$ and the ratio $F_S/F_C$ for miniature recirculating-ball guideways were not found in any source opened here. Olsson's Table 3.1 set ($F_C = 1$, $F_S = 2$, $\sigma_0 = 10^5$, $v_S = 0.01$, $\sigma_1 = 2\sqrt{10^5}$, $F_v = 0.4$ in SI units for a unit mass) is illustrative only.
- HIWIN gives no formula for the friction added by preload. Treating the preload as an internal load $W$ (an inference) bounds it at $\mu_r \times 0.02\,C_{\text{dyn}}$ for class Z1.
- PrintDB `seal_drag_n` values carry no stated measurement protocol in the records; they stand in for $S$ and should be treated as nominal. Belt-tooth, idler-bearing and motor detent losses are not included.

## Simulation Notes (`printsim` / `kalico`)

- A constant friction force per axis is a Section 1 model. Build it from the rail records instead: $S$ per carriage from `seal_drag_n`, plus $\mu_r W$ from carried weight and belt-induced moment loads, summed over all carriages on the axis.
- The LuGre state relaxes with time constant $g(v)/|v|$ ($10^{-4}$ s for Olsson's parameters at 0.1 m/s), far below the axis period, so it needs an implicit or sub-stepped integrator (`references/dynamics/time-integration-newmark-hht-generalized-alpha`). Use it only where reversals or dwell matter; otherwise Section 2 with a smoothed sign function is enough.
- Friction damping is amplitude dependent (Section 5): a resonance test at low excitation reads a higher damping ratio than one at high excitation. Fit $\zeta$ at an amplitude representative of printing (`references/dynamics/system-identification-least-squares-kalman`).

## Worked Example

X axis of the 0.382 kg `assemblies/toolheads/voron-stealthburner-cw2-revo-baseline` on one `components/linear_rails/ldo-mgn12h` carriage (`seal_drag_n` 0.5 N, preload Z1, $C_{\text{dyn}} = 3720$ N), belt stiffness $k = 6.76\times10^4$ N/m and $f_n = 66.95$ Hz from `references/dynamics/belt-stiffness-resonance`. Recomputed in Python.
- **Guideway force:** weight load $W = 0.382 \times 9.807 = 3.75$ N (0.1 % of $C_{\text{dyn}}$, far below the 372 N threshold), so $\mu_r W = 0.015$ N. Preload bound $0.004 \times 0.02 \times 3720 = 0.30$ N. With $S = 0.5$ N the total lies between 0.52 and 0.81 N; $F_C = 0.5$ N is used below.
- **Dead band:** $F_C/k = 7.4$ µm either side of the commanded position.
- **Free decay:** $4F_C/k = 29.6$ µm per cycle.
- **Equivalent damping at 66.95 Hz:** $X = 200$ µm → $\zeta_{\text{eq}} = 0.024$ ($c_{\text{eq}} = 7.6$ N·s/m); 100 µm → 0.047; 50 µm → 0.094; 20 µm → 0.235 (spring force only 1.35 N, so the approximation is already poor). For scale, $\zeta = 0.1$ on this axis is $c = 32.1$ N·s/m.
- **Stick-slip:** $\sqrt{km} = 160.7$ N·s/m. Each 0.1 N of static-over-kinetic excess gives $v_c = 0.79 \times 0.1/160.7 = 0.49$ mm/s at $\zeta = 0.1$, so a belt axis sticks and slips only at speeds far below printing speed. By the local criterion, with $c = 32.1$ N·s/m and an assumed $v_S = 0.01$ m/s, steady sliding is stable at every speed as long as the excess is below $32.1 \times 0.01/0.858 = 0.37$ N.
- **LuGre check on Olsson's parameters:** integrating the state equation at 1, 10 and 50 mm/s returns 1.990, 1.372 and 1.020 N, equal to Section 2. The Stribeck slope is negative up to 26.8 mm/s, steepest ($-85.4$ N·s/m) at 7.07 mm/s; $\omega_0 = 316$ rad/s and $\zeta_0 = 1.0$ for a unit mass.
