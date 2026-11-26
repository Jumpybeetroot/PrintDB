---
id: references/fluid_cooling/blower-types-specific-speed-compressibility
schema_version: 1
record_type: reference
domain: fluid_cooling
title: Axial Fan vs. Centrifugal vs. CPAP Blower — Specific Speed, Stall, Stacking, Hose Loss & Compressibility Check
summary: Why radial impellers hold pressure (Euler work and specific speed), axial-fan stall, combined series/parallel operating points against a quadratic system, friction in a remote CPAP hose, and the Mach-number test for when incompressible fan math stops being valid.
tags:
  - blower
  - cpap
  - axial-fan
  - specific-speed
  - stall
  - compressible-flow
  - cooling
  - printsim
verification: datasheet
used_by:
  - printsim
variables:
  - symbol: "N_s"
    unit: dimensionless
    description: Specific speed omega*sqrt(Q)/(dp/rho)^(3/4) at the best-efficiency point
  - symbol: "\\omega, N"
    unit: "rad/s, RPM"
    description: Impeller angular speed
  - symbol: "u_2"
    unit: m/s
    description: Impeller tip (outlet) blade speed, omega*D/2
  - symbol: "c_{2u}"
    unit: m/s
    description: Tangential (swirl) component of the absolute air velocity leaving the impeller
  - symbol: "\\text{Ma}"
    unit: dimensionless
    description: Mach number u/c
  - symbol: "c"
    unit: m/s
    description: Speed of sound in air
  - symbol: "L_h, D_h"
    unit: m
    description: Remote hose length and inside diameter
constants:
  speed_of_sound_air_0c_m_per_s: 331.3
  speed_of_sound_air_20c_m_per_s: 343
  incompressible_mach_limit_ratio: 0.3
  density_change_at_mach_limit_pct: 5
  air_heat_capacity_ratio: 1.4
related_ids:
  - references/fluid_cooling/fan-pq-operating-point
  - components/fans/wonsmart-ws7040-24-v200
  - components/fans/gdstime-gdb5015-24v-dual-ball
  - components/fans/sunon-mf40102vx-1000u-a99
  - references/electromechanical/bldc-fan-electrical-model
sources:
  - type: paper
    title: Turner (1996), All You Need to Know About Fans, Electronics Cooling magazine
    url: https://www.electronics-cooling.com/1996/05/all-you-need-to-know-about-fans/
    accessed: "2026-11-26"
    notes: Fan vs. blower flow/pressure character, aerodynamic stall and the fan curve, series and parallel operation (doubling only at shut-off or free delivery, unstable regions), fan laws including diameter and density, system curve dP = K*rho*G^N with N between 1 and 2.
  - type: paper
    title: Specific speed (Wikipedia)
    url: https://en.wikipedia.org/wiki/Specific_speed
    accessed: "2026-11-26"
    notes: Dimensionless N_s = n*sqrt(Q)/(gH)^(3/4) at best efficiency; low specific speed = radial, high head, low flow; high = axial, high flow, low head.
  - type: paper
    title: Euler's pump and turbine equation (Wikipedia)
    url: https://en.wikipedia.org/wiki/Euler%27s_pump_and_turbine_equation
    accessed: "2026-11-26"
    notes: Theoretical specific work Y_th = c_2u*u_2 - c_1u*u_1.
  - type: paper
    title: Compressible flow (Wikipedia)
    url: https://en.wikipedia.org/wiki/Compressible_flow
    accessed: "2026-11-26"
    notes: Flows are treated as incompressible below Mach 0.3, where the velocity-induced density change is about 5 percent.
  - type: paper
    title: Speed of sound (Wikipedia)
    url: https://en.wikipedia.org/wiki/Speed_of_sound
    accessed: "2026-11-26"
    notes: c = 331.3 m/s * sqrt(1 + theta/273.15) for dry air (theta in deg C); about 343 m/s at 20 C.
  - type: paper
    title: Darcy friction factor formulae (Wikipedia)
    url: https://en.wikipedia.org/wiki/Darcy_friction_factor_formulae
    accessed: "2026-11-26"
    notes: Blasius smooth-pipe friction factor used for the hose estimate.
updated: "2026-11-26"
---

## Overview

Axial fans, 5015-style centrifugal blowers and remote CPAP turbines all obey the P-Q operating-point model in `references/fluid_cooling/fan-pq-operating-point`, but they sit at very different points of the pressure-versus-flow trade. This file explains the trade (impeller work and specific speed), the stall behaviour that makes axial fans a poor match for restrictive ducts, how stacked fans actually combine against a real system curve, what a metre of small-bore hose costs a CPAP blower, and when air can no longer be treated as incompressible.

## Governing Equations

### 1. Impeller Work — Why Radial Machines Make Pressure
Euler's turbomachine equation gives the ideal pressure rise from the change in swirl across the impeller:
$$
\Delta p_{\text{th}} = \rho\left(u_2\,c_{2u} - u_1\,c_{1u}\right) \;\le\; \rho\,u_2^2 \quad (\text{no inlet swirl},\ c_{2u} \le u_2)
$$
A centrifugal wheel discharges at its full tip radius, so the whole tip speed is available; an axial rotor works at one mean radius with a small swirl change. Pressure capability scales as $\rho\,u_2^2 = \rho\,(\omega D/2)^2$, which is why a small CPAP turbine must spin at tens of thousands of RPM. The upper bound $c_{2u} = u_2$ is the idealised radial-blade case; real wheels deliver a fraction of it.

### 2. Specific Speed
Evaluated at the best-efficiency point, with head $gH$ replaced by $\Delta p/\rho$ for a fan:
$$
N_s = \frac{\omega\,\sqrt{Q}}{\left(\Delta p/\rho\right)^{3/4}}
$$
Low $N_s$ designs are radial (high pressure, low flow); high $N_s$ designs are axial (high flow, low pressure).

### 3. Similarity Laws Including Diameter and Density
For geometrically similar machines:
$$
Q \propto N D^3, \qquad \Delta p \propto \rho\,N^2 D^2, \qquad P_{\text{shaft}} \propto \rho\,N^3 D^5
$$

### 4. Stall
Reading an axial fan curve from free delivery toward shut-off, blade angle of attack rises until the flow separates. Past that point the fan still delivers air, at higher static pressure and lower flow, but with a pronounced noise increase. Operating points should sit on the high-flow side of the stall region.

### 5. Stacked Fans Against a Quadratic System (derived)
With the linear fan approximation and $\Delta P_{\text{sys}} = R\,Q^2$, $n_p$ identical fans in parallel and $n_s$ in series give
$$
n_s\,\Delta P_{\max}\left(1 - \frac{Q}{n_p\,Q_{\max}}\right) = R\,Q^2
\;\Rightarrow\;
Q^* = \frac{-b + \sqrt{b^2 + 4 R\,n_s \Delta P_{\max}}}{2R}, \quad b = \frac{n_s\,\Delta P_{\max}}{n_p\,Q_{\max}}
$$
Flow doubles for parallel fans only at free delivery, and pressure doubles for series fans only at shut-off; in between the gain is set by $R$. Combined curves of multiple fans also contain unstable regions that this algebra does not predict.

### 6. Remote Hose Friction (CPAP)
A hose of inside diameter $D_h$ and length $L_h$ adds a Darcy–Weisbach term to the system curve, with the Blasius smooth-wall friction factor for turbulent flow below $\text{Re} = 10^5$:
$$
\Delta p_{\text{hose}} = f_D\,\frac{L_h}{D_h}\,\frac{\rho v^2}{2}, \qquad f_D = 0.3164\,\text{Re}^{-1/4} \;\Rightarrow\; \Delta p_{\text{hose}} \propto \frac{Q^{1.75}\,L_h}{D_h^{4.75}}
$$

### 7. Compressibility Check
$$
\text{Ma} = \frac{u}{c}, \qquad c \approx 331.3\sqrt{1 + \frac{\theta}{273.15}}\ \text{m/s} \quad (\theta\ \text{in}\ ^\circ\text{C})
$$
Flow may be treated as incompressible for $\text{Ma} < 0.3$. Combining $dp = c^2 d\rho$ with a dynamic pressure $\rho u^2/2$ gives the velocity-induced density change $\Delta\rho/\rho \approx \text{Ma}^2/2$ (4.5 percent at $\text{Ma} = 0.3$); the static compression across a blower is $\Delta\rho/\rho \approx \Delta p/(\gamma\,p_{\text{atm}})$ for an isentropic process.

## Assumptions & Valid Domain

- Section 1 bounds the pressure rise; it does not predict a datasheet value, which depends on blade angle, slip and losses.
- $N_s$ is only meaningful at the best-efficiency point, which fan datasheets rarely state. Comparing machines requires a consistent convention for where on the curve it is evaluated.
- The hose estimate assumes a smooth bore. Corrugated or spiral-reinforced hose has a far larger effective roughness (HVAC flexible duct is tabulated at 0.9–3.0 mm; see `references/fluid_cooling/duct-pressure-loss-system-curve`), and every bend adds a minor loss.
- Below $\text{Ma} = 0.3$ and for pressure rises of a few percent of atmospheric, the incompressible affinity laws hold to within the accuracy of a datasheet curve. A 6–7 kPa CPAP blower sits at the edge of that range.

## Simulation Notes (`printsim` / `kalico`)

- For a remote blower, add the hose term to the duct $R_{\text{duct}}$; because it scales as $Q^{1.75}$ rather than $Q^2$, either iterate $f_D$ or accept a few percent error by lumping it into $K_{\text{loss}}$.
- Use the tip-speed bound $u_2 \ge \sqrt{\Delta p_{\max}/\rho}$ as a plausibility check on fan records: a claimed static pressure implies a minimum impeller diameter at the stated RPM.
- In hot chambers $c$ rises with $\sqrt{T}$, so Mach numbers fall slightly while density, pressure rise and mass flow drop.

## Worked Example

`components/fans/wonsmart-ws7040-24-v200` ($\Delta p_{\max} = 6500\ \text{Pa}$, $Q_{\max} = 15\ \text{CFM} = 7.08\times10^{-3}\ \text{m}^3/\text{s}$, $45\,000\ \text{RPM} = 4712\ \text{rad/s}$, 12 mm ID outlet), air at $\rho = 1.204\ \text{kg/m}^3$:
- Tip-speed bound: $u_2 \ge \sqrt{6500/1.204} = 73.5\ \text{m/s}$, so $\text{Ma}_{\text{tip}} \ge 73.5/343 = 0.21$ and the impeller diameter is at least $2 u_2/\omega = 31\ \text{mm}$. Static compression: $6500/(1.4 \times 101\,325) = 4.6\%$ density rise at shut-off.
- Specific speed, taking the mid-point of the linear curve ($Q_{\max}/2$, $\Delta p_{\max}/2$) as a stand-in for best efficiency: $N_s = 4712\sqrt{3.54\times10^{-3}}/(3250/1.204)^{3/4} = 0.75$. The same convention applied to `components/fans/gdstime-gdb5015-24v-dual-ball` ($6000\ \text{RPM}$, $5.36\ \text{CFM}$, $301.4\ \text{Pa}$) gives $N_s = 0.60$: both are low-specific-speed radial machines, and the CPAP unit reaches its far higher pressure through tip speed, not a different impeller type. (The fan record's shut-off pressure was corrected from 47.1 Pa on 2026-11-26; the old value gave an implausible $N_s = 2.4$ for a radial blower.)
- Hose: $1\ \text{m}$ of smooth 12 mm bore at $Q = 3.0\times10^{-3}\ \text{m}^3/\text{s}$ with air at $300\ \text{K}$ ($\rho = 1.177$, $\nu = 1.568\times10^{-5}$): $v = 26.5\ \text{m/s}$, $\text{Re} = 20\,300$, $f_D = 0.0265$, $\Delta p_{\text{hose}} = 0.0265 \times 83.3 \times 413 \approx 915\ \text{Pa}$ — about three times the entire shut-off pressure of the 5015.
- Operating point of the WS7040 (linear curve) into that hose plus a 12 mm open discharge ($\xi = 1$): $Q^* \approx 4.29\times10^{-3}\ \text{m}^3/\text{s}$ (9.1 CFM) at $\Delta P^* \approx 2.56\ \text{kPa}$, exit velocity $37.9\ \text{m/s}$, $\text{Ma} = 0.11$.
- Stacking the 5015 on the restrictive duct of the existing example ($R = 9.41\times10^{8}$): one fan $5.06\times10^{-4}\ \text{m}^3/\text{s}$; two in parallel $5.35\times10^{-4}$ (+6%); two in series $6.84\times10^{-4}$ (+35%). On a low-resistance system ($R = 10^{6}$) the ranking reverses: parallel +89%, series +1%.
