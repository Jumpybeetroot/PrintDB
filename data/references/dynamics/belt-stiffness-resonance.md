---
id: references/dynamics/belt-stiffness-resonance
schema_version: 1
record_type: reference
domain: dynamics
title: Timing Belt Axial Stiffness & Motion Axis Natural Resonance
summary: Spring stiffness of single and dual-span timing belts, transverse string-pluck tension formula, and fundamental damped natural frequency for 3D printer axes.
tags:
  - belt
  - stiffness
  - resonance
  - vibrations
  - corexy
  - printsim
  - kalico
verification: datasheet
used_by:
  - printsim
  - kalico
variables:
  - symbol: "EA"
    unit: N
    description: Belt specific axial tensile stiffness (force per unit strain, tensile_stiffness_n_per_strain)
  - symbol: "L_1, L_2"
    unit: m
    description: Free belt span lengths on either side of the driven carriage
  - symbol: "k_{\\text{eff}}"
    unit: N/m
    description: Effective linear spring stiffness acting on the moving mass
  - symbol: "m_{\\text{eff}}"
    unit: kg
    description: Effective moving mass of the axis (toolhead m_t on X; m_t + m_g on Y)
  - symbol: "f_n, f_d"
    unit: Hz
    description: Undamped and damped natural resonance frequencies
  - symbol: "\\zeta"
    unit: dimensionless
    description: Modal damping ratio (typically 0.05 to 0.12 for 3D printer belt axes, an unsourced rule of thumb; Klipper/Kalico defaults to 0.10 and Klipper's autotune tests 0.075, 0.10 and 0.15)
  - symbol: "T"
    unit: N
    description: Installed static belt tension
  - symbol: "\\mu"
    unit: kg/m
    description: Belt linear mass density (mass_g_per_m * 1e-3)
constants:
  default_klipper_damping_ratio: 0.1
related_ids:
  - references/kinematics/corexy-motion
  - references/dynamics/input-shaping-zv-mzv-ei
  - components/belts/gates-2gt-6mm-ll
  - assemblies/toolheads/voron-stealthburner-cw2-revo-baseline
sources:
  - type: paper
    title: Mechanical Vibrations (Singiresu S. Rao) — Single-DOF Spring-Mass-Damper & Taut String Theory
    url: https://www.pearson.com/
    accessed: "2026-11-26"
    notes: Textbook pointer only (publisher homepage); not opened in the 2026-11-26 audit. The equations were checked against the open sources listed below.
  - type: datasheet
    title: Gates Light Power & Precision Drive Design Manual (PowerGrip GT2/GT3; distributor-hosted copy)
    url: https://www.maxiparts.com.au/Documents/Supplier/Gates/light-power-and-precision-manual.pdf
    accessed: "2026-11-26"
    notes: "Re-opened 2026-11-26. Table 6 (printed p. 59): LL2MGT06 fiberglass long-length belting carries 3.8 lb at 0.1 % elongation (2.6 lb for 4 mm, 5.7 lb for 9 mm), i.e. EA = 3.8 x 4.4482 / 0.001 = 16.9 kN and EA proportional to width. Table 7 (printed p. 65): minimum static tension 2.1 lb per span for 6 mm 2MGT; Table 8: general value 10 lb. Printed p. 66 describes the sonic (plucked-span) tension method."
  - type: datasheet
    title: Gates Sonic Tension Meter 550C Manual (EMEA) — operating theory and belt unit weights
    url: https://www.gates.com/content/dam/documents-library/operating-manuals/sonic-tension-meter-manual-emea.pdf
    accessed: "2026-11-26"
    notes: "Added 2026-11-26. Section 4: T = 4 x S^2 x M x W x f^2 x 1e-9 (T in N, S span in mm, M unit weight in g/m per mm width, W width in mm, f in Hz), stated to come from transverse string vibration theory, with the caveat that belt bending rigidity can make the reading higher than the true tension. Section 11: PowerGrip GT3 2MGT unit weight 1.4 g/m/mm (8.4 g/m at 6 mm). Supports section 3 and the worked-example mu."
  - type: paper
    title: OpenStax University Physics Volume 1, section 15.5 Damped Oscillations
    url: https://openstax.org/books/university-physics-volume-1/pages/15-5-damped-oscillations
    accessed: "2026-11-26"
    notes: Added 2026-11-26. Natural angular frequency omega_0 = sqrt(k/m) and damped angular frequency sqrt(omega_0^2 - (b/2m)^2); supports section 2.
  - type: paper
    title: OpenStax University Physics Volume 1, section 16.6 Standing Waves and Resonance
    url: https://openstax.org/books/university-physics-volume-1/pages/16-6-standing-waves-and-resonance
    accessed: "2026-11-26"
    notes: Added 2026-11-26. String wave speed v = sqrt(F_T/mu) and fundamental f_1 = v/(2L) for a string fixed at both ends; supports section 3.
  - type: paper
    title: Harmonic oscillator (Wikipedia)
    url: https://en.wikipedia.org/wiki/Harmonic_oscillator
    accessed: "2026-11-26"
    notes: Added 2026-11-26. Damping-ratio form zeta = c / (2 sqrt(m k)) and underdamped frequency omega_1 = omega_0 sqrt(1 - zeta^2); supports f_d in section 2.
  - type: paper
    title: Stiffness (Wikipedia) and Series and parallel springs (Wikipedia)
    url: https://en.wikipedia.org/wiki/Stiffness
    accessed: "2026-11-26"
    notes: Added 2026-11-26. Axial stiffness of a tension element k = A E / L; the companion page https://en.wikipedia.org/wiki/Series_and_parallel_springs gives k_eq = k_1 + k_2 (parallel) and 1/k_eq = 1/k_1 + 1/k_2 (series). Supports sections 1 and 2.
  - type: paper
    title: Wang, Si, Chadha, Allison & Patterson (2018), Nominal Stiffness of GT-2 Rubber-Fiberglass Timing Belts for Dynamic System Modeling and Design, Robotics 7(4), 75 (doi 10.3390/robotics7040075)
    url: https://mdpi-res.com/d_attachment/robotics/robotics-07-00075/article_deploy/robotics-07-00075.pdf
    accessed: "2026-11-26"
    notes: Added 2026-11-26. Eq. 1 k_i(t) = C_sp b / L_i(t) (section stiffness proportional to width, inversely proportional to section length); tensile tests show GT-2 belts are not strictly linear, with a linear model acceptable at low strain. No EA value is taken from it.
  - type: github
    title: Klipper docs/Resonance_Compensation.md and docs/Config_Reference.md ([input_shaper] damping_ratio)
    url: https://raw.githubusercontent.com/Klipper3d/klipper/master/docs/Resonance_Compensation.md
    accessed: "2026-11-26"
    notes: Added 2026-11-26. Damping ratio is usually unknown, so 0.1 is used by default as a good all-round value; the shaper frequency-range table covers roughly 0.075 to 0.15 (the Kalico copy of the same page says 0.05 to 0.2). Config_Reference.md lists damping_ratio_x/y default 0.1. Neither document gives a measured range for belt axes.
  - type: github
    title: Klipper klippy/extras/shaper_calibrate.py — TEST_DAMPING_RATIOS and smoothing-limited max_accel
    url: https://raw.githubusercontent.com/Klipper3d/klipper/master/klippy/extras/shaper_calibrate.py
    accessed: "2026-11-26"
    notes: Added 2026-11-26. TEST_DAMPING_RATIOS = [0.075, 0.1, 0.15]; _get_shaper_smoothing scales as accel x (shaper duration)^2, so the smoothing-limited max_accel scales as shaper frequency squared (the a_max scaling in Simulation Notes).
updated: "2026-11-26"
---

## Overview

In belt-driven 3D printers, axial elasticity of the timing belt(s) acting against the inertia of the dressed toolhead (and X-gantry beam on $Y$) is typically the primary driver of the lowest-frequency ringing mode measured by Klipper/Kalico `SHAPER_CALIBRATE`.

## Governing Equations

### 1. Single & Dual-Span Belt Axial Stiffness
A belt span of length $L$ and axial rigidity $EA$ behaves as a linear spring of stiffness $k = EA / L$. When a carriage sits between two anchored/pulley spans $L_1$ and $L_2$, both spans resist displacement in parallel:
$$
k_{\text{belt}}(x) = EA \left(\frac{1}{L_1(x)} + \frac{1}{L_2(x)}\right)
$$

Stiffness reaches its **minimum** when the carriage is centered ($L_1 = L_2 = L_{\text{total}}/2$), giving $k_{\text{min}} = 4 EA / L_{\text{total}}$.

### 2. Fundamental Natural & Damped Frequency
Combining belt stiffness in series with frame/mount compliance $k_{\text{struct}}$ ($\frac{1}{k_{\text{eff}}} = \frac{1}{k_{\text{belt}}} + \frac{1}{k_{\text{struct}}}$):
$$
f_n = \frac{1}{2\pi}\sqrt{\frac{k_{\text{eff}}}{m_{\text{eff}}}}, \qquad f_d = f_n\sqrt{1 - \zeta^2}
$$

For CoreXY with two parallel belts contributing to $X$ or $Y$ motion, multiply single-belt span stiffness accordingly (accounting for the longer total belt loop path around the perimeter).

### 3. Transverse Belt Pluck Frequency vs. Static Tension (Tuning Formula)
When plucking a free belt span of length $L_{\text{span}}$ to measure tension with a phone/accelerometer:
$$
f_{\text{pluck}} = \frac{1}{2 L_{\text{span}}}\sqrt{\frac{T}{\mu}} \quad \Longleftrightarrow \quad T = 4\,\mu\,L_{\text{span}}^2\,f_{\text{pluck}}^2
$$
This is the relation Gates' sonic tension meter evaluates, written there as $T = 4 S^2 M W f^2 \times 10^{-9}$ with span $S$ in mm, unit weight $M$ in g/m per mm of width and width $W$ in mm ($\mu = M W \times 10^{-3}$ kg/m).

## Assumptions & Valid Domain

- Axial belt stiffness $EA$ is approximately linear within normal printer tensions ($15\text{–}35\ \text{N}$), though tooth shear compliance and idler bearing play reduce real-world $k_{\text{eff}}$ by 15–35% below ideal fiberglass-cord $EA$. Both ranges are unsourced rules of thumb. For reference, Gates lists a minimum static tension of 2.1 lb (9.3 N) and a general value of 10 lb (44.5 N) per span for 6 mm 2MGT belt, and Wang et al. (2018) found GT-2 belt tensile response to be non-linear over its full range, with a linear model adequate at low strain.
- Taut-string pluck formula ignores bending rigidity of the belt (accurate for spans $L_{\text{span}} \ge 120\ \text{mm}$ on 6 mm 2GT belts; this span threshold is unsourced). Gates notes that belt rigidity makes the string formula read higher than the true tension.
- The damping-ratio range quoted for $\zeta$ (0.05 to 0.12) is likewise an unsourced rule of thumb: Klipper documents only its 0.1 default and the values its shaper tuning is evaluated over.

## Simulation Notes (`printsim` / `kalico`)

- **Scaling law for upgrades:** Halving dressed toolhead mass $m_t$ increases X-axis natural frequency by $\sqrt{2}$ ($\approx +41\%$), which roughly **doubles** allowable input-shaper acceleration ($a_{\text{max}} \propto f_n^2$).
- **6 mm vs. 9 mm 2GT belts:** Widening the belt by $1.5\times$ increases $EA$ by $\sim 1.5\times$, raising belt-limited $f_n$ by up to $\sqrt{1.5} \approx +22\%$ if structural frame stiffness is not the bottleneck.

## Worked Example

Plucking a `components/belts/gates-2gt-6mm-ll` belt ($\mu = 8.4 \times 10^{-3}\ \text{kg/m}$) across a $L_{\text{span}} = 0.150\ \text{m}$ free span at $f_{\text{pluck}} = 110\ \text{Hz}$:
- $T = 4 \times 0.0084 \times 0.150^2 \times 110^2 \approx 9.15\ \text{N}$ (or at $140\ \text{Hz}$, $T \approx 14.8\ \text{N}$). The $8.4\ \text{g/m}$ equals Gates' 2MGT unit weight of 1.4 g/m per mm of width times 6 mm, and $9.15\ \text{N}$ sits at Gates' 2.1 lb (9.3 N) minimum static tension for 6 mm 2MGT belt.
- For a $1.4\ \text{m}$ single belt loop ($L_1 = L_2 = 0.7\ \text{m}$, $EA = 16900\ \text{N}$), two CoreXY belts in parallel give ideal $k_{\text{belt}} \approx 2 \times 16900 \times (2 / 0.7) \approx 9.66 \times 10^4\ \text{N/m}$. Against a $0.382\ \text{kg}$ toolhead (and including ~30% structural/tooth compliance loss, $k_{\text{eff}} \approx 6.76 \times 10^4\ \text{N/m}$), $f_n \approx \frac{1}{2\pi}\sqrt{67600 / 0.382} \approx 67\ \text{Hz}$.
- $EA = 16900\ \text{N}$ is Gates' long-length table value for 6 mm 2MGT belting (3.8 lb at 0.1% elongation, $3.8 \times 4.4482 / 0.001$), as now stored in the belt record; the 30% derating is an assumed illustration, not a measurement. The record previously held a calculated $15500\ \text{N}$, which gives $k_{\text{belt}} \approx 8.86 \times 10^4\ \text{N/m}$ and $f_n \approx 64\ \text{Hz}$ by the same steps.
