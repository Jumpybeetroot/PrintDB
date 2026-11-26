---
id: references/dynamics/tuned-mass-dampers-den-hartog
schema_version: 1
record_type: reference
domain: dynamics
title: Tuned Mass Dampers — 2-DOF Absorber Equations, Den Hartog Fixed-Point Tuning, Peak Amplification & Detuning Sensitivity
summary: Equations of a damped vibration absorber on an undamped primary mass, the two damping-independent fixed points, Den Hartog's optimal frequency ratio and Brock's optimal damping, the resulting peak amplification as a function of mass ratio, the exact H-infinity optimum for comparison, and numerically evaluated sensitivity to mistuning with the practical limits this places on absorbers for printer axes and frames.
tags:
  - tuned-mass-damper
  - vibration-absorber
  - den-hartog
  - fixed-points
  - mass-ratio
  - damping
  - resonance
  - printsim
verification: datasheet
used_by:
  - printsim
variables:
  - symbol: "m_1, k_1"
    unit: "kg, N/m"
    description: Primary (modal) mass and stiffness of the mode being treated
  - symbol: "m_2, k_2, c_2"
    unit: "kg, N/m, N*s/m"
    description: Absorber mass, spring stiffness and damper coefficient
  - symbol: "\\mu"
    unit: dimensionless
    description: Mass ratio m_2 / m_1
  - symbol: "\\gamma"
    unit: dimensionless
    description: Tuning ratio, absorber natural frequency sqrt(k_2/m_2) over primary natural frequency sqrt(k_1/m_1)
  - symbol: "\\zeta"
    unit: dimensionless
    description: Absorber damping ratio c_2 / (2 sqrt(m_2 k_2))
  - symbol: "\\lambda"
    unit: dimensionless
    description: Forcing frequency over primary natural frequency
  - symbol: "G"
    unit: dimensionless
    description: Amplitude ratio |X_1 / X_st| of the primary mass, with X_st = F / k_1
constants:
  practical_mass_ratio_upper_limit_ratio: 0.25
  den_hartog_vs_exact_tuning_error_max_pct: 1
  den_hartog_vs_exact_damping_error_max_pct: 2
related_ids:
  - references/dynamics/printer-mount-isolation-suspension-recoil
  - references/dynamics/damping-models-rayleigh-modal-conversions
  - references/dynamics/belt-stiffness-resonance
  - references/dynamics/input-shaping-zv-mzv-ei
  - references/dynamics/modal-analysis-reduced-order-state-space
  - references/dynamics/frf-estimation-accelerometer-signal-processing
  - references/dynamics/belt-tooth-mesh-vfa-polygon-ripple
  - references/dynamics/receptance-coupling-substructure-analysis
  - references/materials_mechanics/aluminium-extrusion-frame-stiffness
  - components/belts/gates-2gt-6mm-ll
  - assemblies/toolheads/voron-stealthburner-cw2-revo-baseline
sources:
  - type: paper
    title: Cheung & Wong, H-infinity optimization of a variant design of the dynamic vibration absorber - revisited and new results (pre-published version, PolyU Institutional Research Archive)
    url: https://ira.lib.polyu.edu.hk/bitstream/10397/4498/1/302_paper33.pdf
    accessed: "2026-11-26"
    notes: Section 2 restates Den Hartog's results for the traditional damped absorber on an undamped primary - amplitude ratio (eq. 1) with its parameter definitions, fixed-point frequencies and heights (eqs. 3-4), optimum tuning 1/(1+mu) (eq. 5), optimum damping sqrt(3 mu / (8 (1+mu))) (eq. 7), approximate resonant amplitude sqrt((2+mu)/mu) (eq. 8); mass ratio seldom above 0.25; Den Hartog's tuning and damping within 1 percent and 2 percent of the exact values for mass ratio below 0.5.
  - type: paper
    title: Habib, Detroux, Viguie & Kerschen (2014), Nonlinear Generalization of Den Hartog's Equal-Peak Method, Mechanical Systems and Signal Processing (arXiv 1604.03868)
    url: https://ar5iv.labs.arxiv.org/html/1604.03868
    accessed: "2026-11-26"
    notes: Equations of motion of the primary mass with linear absorber (eq. 1); exact closed-form tuning and damping of Asami and Nishihara (eq. 2); example mass ratio 0.05 giving tuning 0.952 and damping ratio 0.134; description of the equal-peak construction and of detuning by a hardening primary.
  - type: paper
    title: Tuned mass damper (Wikipedia)
    url: https://en.wikipedia.org/wiki/Tuned_mass_damper
    accessed: "2026-11-26"
    notes: Qualitative behaviour - the added mass splits the resonance into two peaks whose heights are set by the absorber spring, and a change of the host natural frequency calls for a robust design.
updated: "2026-11-26"
---

## Overview

A tuned mass damper (TMD) is a small mass on a spring and damper attached to a structure at a point of large modal motion. Tuned close to the troublesome mode it splits the resonance into two lower, damped peaks. It works on any excitation, including disturbances that are not in the commanded trajectory and therefore cannot be removed by input shaping. Its effectiveness is set almost entirely by the mass ratio, and it is narrow-band: a few percent of mistuning costs much of the benefit.

## Governing Equations

### 1. Equations of Motion
$$
m_1\ddot x_1 + k_1 x_1 + c_2(\dot x_1 - \dot x_2) + k_2(x_1 - x_2) = F\cos\omega t, \qquad m_2\ddot x_2 + c_2(\dot x_2 - \dot x_1) + k_2(x_2 - x_1) = 0
$$

### 2. Undamped Absorber
With $c_2 = 0$ the primary mass is motionless at $\omega = \sqrt{k_2/m_2}$, the absorber moving with amplitude $F/k_2$ in antiphase to the force. Two undamped resonances appear either side; for $\gamma = 1$ they lie at (derivation)
$$
\lambda^2 = 1 + \frac{\mu}{2} \mp \sqrt{\mu + \frac{\mu^2}{4}}
$$

### 3. Amplitude Ratio and Fixed Points
$$
G(\lambda) = \left|\frac{X_1}{X_{st}}\right| = \sqrt{\frac{(\gamma^2 - \lambda^2)^2 + (2\zeta\gamma\lambda)^2}{\left[(1 - \lambda^2)(\gamma^2 - \lambda^2) - \mu\gamma^2\lambda^2\right]^2 + (2\zeta\gamma\lambda)^2\left(1 - \lambda^2 - \mu\lambda^2\right)^2}}
$$
Every curve, whatever $\zeta$, passes through two fixed points $P$ and $Q$:
$$
\lambda_{P,Q}^2 = \frac{1 + \gamma^2 + \mu\gamma^2 \mp \sqrt{1 - 2\gamma^2 + (1+\mu)^2\gamma^4}}{2 + \mu}, \qquad G(\lambda_{P,Q}) = \frac{1}{\left|1 - \lambda_{P,Q}^2 - \mu\lambda_{P,Q}^2\right|}
$$

### 4. Den Hartog Optimum
Choosing $\gamma$ so that $P$ and $Q$ are equally high, and $\zeta$ as the mean of the two values that put a horizontal tangent at $P$ and at $Q$:
$$
\gamma_{\text{opt}} = \frac{1}{1+\mu}, \qquad \zeta_{\text{opt}} = \sqrt{\frac{3\mu}{8(1+\mu)}}, \qquad G_{\max} \approx \sqrt{1 + \frac{2}{\mu}}
$$
In physical terms $k_2 = \mu k_1/(1+\mu)^2$ and $c_2 = 2\zeta_{\text{opt}}\sqrt{k_2 m_2}$. The peak equals that of a plain oscillator with damping ratio $\zeta_{\text{eq}} \approx 1/(2 G_{\max})$.

### 5. Exact H-infinity Optimum (Asami & Nishihara)
$$
\gamma = \frac{2}{1+\mu}\sqrt{\frac{2\left[16 + 23\mu + 9\mu^2 + 2(2+\mu)\sqrt{4+3\mu}\right]}{3(64 + 80\mu + 27\mu^2)}}, \qquad \zeta = \frac14\sqrt{\frac{8 + 9\mu - 4\sqrt{4+3\mu}}{1+\mu}}
$$
The fixed-point values of Section 4 differ from these by less than 1 % in tuning and 2 % in damping for $\mu < 0.5$.

### 6. Absorber Stroke
From the second equation of motion the relative motion $Z = X_2 - X_1$ is (derivation)
$$
\frac{Z}{X_1} = \frac{m_2\omega^2}{k_2 - m_2\omega^2 + i\omega c_2}
$$
At the optimum the stroke is several times the primary amplitude, so a small mass ratio demands a large working stroke.

## Assumptions & Valid Domain

- The closed forms assume an undamped primary, harmonic force on the primary mass, and displacement of the primary as the quantity minimised. Other criteria (base excitation, random input, acceleration response) have different optima; they are not given here.
- $m_1$ is the modal mass of the target mode referred to the attachment point, not the total mass. An absorber placed near a node of the mode sees a much larger effective $m_1$ and achieves little.
- Primary damping lowers both peaks and shifts the optimum slightly; the numerical values in the worked example show the size of the effect.
- Sources state that the mass ratio is seldom above 0.25. No published absorber design for a desktop printer axis or frame was found, so the practical remarks below are derived from the equations, not from test data.

## Simulation Notes (`printsim` / `kalico`)

- **Model:** add one DOF per absorber to the modal or physical model with $(m_2, k_2, c_2)$ at the attachment node; the coupled response then follows without special treatment (see also `references/dynamics/receptance-coupling-substructure-analysis`, where an attached sprung mass produces the same antiresonance).
- **Moving axes detune themselves:** the belt-limited axis frequency changes with toolhead position (`references/dynamics/belt-stiffness-resonance`), which is equivalent to mistuning a fixed absorber. A toolhead-mounted absorber also adds its mass to every acceleration force.
- **Frames are the better target:** a frame or panel mode has a fixed frequency and usually low damping, where even a small mass ratio gives a large reduction; a belt axis that already has $\zeta \approx 0.1$ gains only about a third at $\mu = 0.05$ (worked example).
- **Relation to input shaping:** shapers cancel vibration caused by the commanded motion (`references/dynamics/input-shaping-zv-mzv-ei`); an absorber also attenuates drive-ripple tones (`references/dynamics/belt-tooth-mesh-vfa-polygon-ripple`) and fan or external disturbances.

## Worked Example

Primary: the 0.382 kg `assemblies/toolheads/voron-stealthburner-cw2-revo-baseline` on $k_1 = 6.76\times10^4$ N/m ($f_1 = 66.95$ Hz, the `components/belts/gates-2gt-6mm-ll` example of `references/dynamics/belt-stiffness-resonance`). All values computed in Python; Section 3 was checked against a direct solution of the two equations of motion.
- **Design at $\mu = 0.05$:** $m_2 = 19.1$ g, $\gamma = 0.9524$ so $f_2 = 63.76$ Hz, $k_2 = 3066$ N/m, $\zeta = 0.1336$, $c_2 = 2.05$ N·s/m. Fixed points at $0.897$ and $1.049\,f_1$. $G_{\max} = \sqrt{41} = 6.40$ (numerical peak 6.41), i.e. $\zeta_{\text{eq}} = 0.078$. Exact optimum: $\gamma = 0.9524$, $\zeta = 0.1339$, peak 6.41.
- **Mass ratio:** $\mu = 0.02 \to G_{\max} = 10.05$ ($\zeta_{\text{eq}} = 0.050$); $0.10 \to 4.58$ ($0.109$; $m_2 = 38.2$ g, $f_2 = 60.87$ Hz, $k_2 = 5587$ N/m, $c_2 = 5.40$ N·s/m); $0.25 \to 3.00$ ($0.167$).
- **Stroke at $\mu = 0.05$:** peak $|Z|/X_{st} = 21.7$ against 6.4 for the primary; per newton of disturbance ($X_{st} = 14.8$ µm) that is 321 µm of absorber travel.
- **Mistuning at $\mu = 0.05$:** absorber frequency off by $\pm2\,\%$ → peak 7.3; $\pm5\,\%$ → 8.9; $\pm10\,\%$ → 12.3. Damping at half or twice optimum → 9.2 or 11.0. At $\mu = 0.10$ the same $\pm5\,\%$ gives 5.8 and $\pm10\,\%$ gives 7.3.
- **Position dependence:** in the 1.4 m loop of the belt-stiffness example, with the series compliance held fixed, moving the toolhead 0.3 m off centre raises the axis from 66.95 to 71.72 Hz ($+7.1\,\%$). An absorber tuned at centre then gives a peak of 9.9 instead of 6.4.
- **Already-damped primary:** with primary $\zeta_1 = 0.10$ (peak 5.03 alone) the $\mu = 0.05$ absorber lowers the peak to 3.34 and $\mu = 0.10$ to 2.90. With $\zeta_1 = 0.02$ (peak 25.0 alone) the same absorbers give 5.43 and 4.12.
