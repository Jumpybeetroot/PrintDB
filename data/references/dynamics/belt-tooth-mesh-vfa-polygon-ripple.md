---
id: references/dynamics/belt-tooth-mesh-vfa-polygon-ripple
schema_version: 1
record_type: reference
domain: dynamics
title: Vertical Fine Artifacts (VFA) — Drive-Train Spatial Periods, Tooth-Mesh & Polygon Ripple, and Resonance Speed Bands
summary: Spatial periods of every periodic error source in a belt drive (belt tooth pitch, motor full step and electrical cycle, pulley and idler revolution), the tone f = v / lambda each produces at constant speed, the polygon (chordal) speed and position ripple of a toothed pulley, eccentricity error, and the print-speed bands in which a ripple tone crosses an axis resonance.
tags:
  - vfa
  - vertical-fine-artifacts
  - belt
  - pulley
  - polygon-effect
  - tooth-mesh
  - stepper
  - resonance
  - printsim
  - kalico
verification: calculated
used_by:
  - printsim
  - kalico
variables:
  - symbol: "\\lambda_k"
    unit: mm
    description: Spatial period of ripple source k, measured in belt travel
  - symbol: "v"
    unit: mm/s
    description: Belt speed (equal to toolhead speed for an axis-aligned move)
  - symbol: "f_k"
    unit: Hz
    description: Temporal frequency of ripple source k at speed v
  - symbol: "p"
    unit: mm
    description: Belt tooth pitch
  - symbol: "z"
    unit: count
    description: Number of pulley teeth
  - symbol: "d_{\\text{rot}}"
    unit: mm
    description: Belt travel per motor revolution (Klipper rotation_distance), z times p
  - symbol: "N_{\\text{fs}}"
    unit: count
    description: Motor full steps per revolution
  - symbol: "\\varepsilon"
    unit: dimensionless
    description: Peak-to-peak fractional speed ripple of the polygon effect
  - symbol: "\\delta"
    unit: mm
    description: Amplitude of the position ripple a source imposes on the belt
  - symbol: "e"
    unit: mm
    description: Radial eccentricity (run-out amplitude) of a pulley or idler
constants:
  belt_pitch_2gt_mm: 2.0
  full_steps_per_rev_1p8_deg_count: 200
  full_steps_per_rev_0p9_deg_count: 400
  rigid_link_speed_ripple_20t_pct: 1.23
  toothed_belt_chordal_speed_variation_typical_max_pct: 0.6
  toothed_belt_chordal_speed_variation_with_errors_max_pct: 3.0
related_ids:
  - references/dynamics/stepper-electromagnetic-spring-midband-resonance
  - references/electromechanical/stepper-microstepping-physics
  - references/materials_mechanics/timing-belt-drive-statics
  - references/dynamics/belt-stiffness-resonance
  - references/dynamics/belt-tooth-wrap-and-2dof-coupling
  - references/dynamics/frf-estimation-accelerometer-signal-processing
  - references/dynamics/damping-models-rayleigh-modal-conversions
  - references/dynamics/tuned-mass-dampers-den-hartog
  - references/kinematics/corexy-motion
  - components/belts/gates-2gt-6mm-ll
  - components/pulleys/generic-2gt-20t-6mm-drive-pulley
  - components/pulleys/generic-2gt-20t-6mm-toothed-idler
  - components/pulleys/generic-2gt-20t-6mm-smooth-idler
  - components/motors/ldo-42sth48-2504ac
  - components/motors/ldo-42sth48-2004mah-vrn
  - assemblies/toolheads/voron-stealthburner-cw2-revo-baseline
sources:
  - type: github
    title: Klipper docs/Rotation_Distance.md (master)
    url: https://raw.githubusercontent.com/Klipper3d/klipper/master/docs/Rotation_Distance.md
    accessed: "2026-11-26"
    notes: rotation_distance = belt_pitch * number_of_teeth_on_pulley (20 teeth on 2 mm pitch gives 40); rotation_distance = full_steps_per_rotation * microsteps / steps_per_mm; 200 full steps per rotation for 1.8 degree and 400 for 0.9 degree steppers; most printers use a 2 mm belt pitch.
  - type: github
    title: Ellis' Print Tuning Guide - Troubleshooting, VFAs (Vertical Fine Artifacts)
    url: https://ellis3dp.com/Print-Tuning-Guide/articles/troubleshooting/vfas.html
    accessed: "2026-11-26"
    notes: Community observation that marks about 2 mm apart usually come from belt, pulley and idler teeth, while other spacings point to a bad pulley, toothed idler, bearing, belt, rail or to motors; no spacing calculation or speed dependence is given there.
  - type: paper
    title: U.S. Tsubaki, The Complete Guide to Chain, page 30 (chordal action)
    url: https://catalog.ustsubaki.com/view/303981549/30/
    accessed: "2026-11-26"
    notes: Ratio of speed change (Vmax - Vmin)/Vmax = 1 - cos(180 deg / N) for a sprocket with N teeth; statement that toothed belts also show chordal action, generally below 0.6 percent, and 2 to 3 percent when combined with pulley-centre deflection and belt or pulley pitch errors.
  - type: paper
    title: Yadav (2026), The Hidden Geometry of High-Speed Belt Drives and Linkages, Machine Design
    url: https://machinedesign.com/mechanical-motion-systems/article/55403397/the-hidden-geometry-of-high-speed-belt-drives-and-linkages
    accessed: "2026-11-26"
    notes: Timing-belt polygon effect scaling with (1 - cos(pi/N)), about 1.2 percent for 20 teeth and about 60 percent lower for 32 teeth; tooth-engagement tone example of 5 m/s on 3 mm pitch giving about 1.7 kHz, i.e. f = v / p.
updated: "2026-11-26"
---

## Overview

Vertical fine artifacts are faint, evenly spaced vertical bands on a wall printed at constant speed. They are not ringing: ringing is the free decay after a corner, whereas a VFA is the forced response to a drive-train error that repeats with belt travel. Every rotating or meshing element imposes a position error with a fixed spatial period; constant speed turns that period into a tone, and the tone is amplified when it lands on an axis resonance. The periods follow from geometry alone and are exact. The amplitudes are not known from any primary measurement located in this research.

## Governing Equations

### 1. Spatial Periods of the Drive Train
With $d_{\text{rot}} = z\,p$ and $n_\mu$ microsteps per full step:
$$
\lambda_{\text{tooth}} = p, \qquad \lambda_{\text{rev}} = z\,p = d_{\text{rot}}, \qquad \lambda_{\text{fs}} = \frac{d_{\text{rot}}}{N_{\text{fs}}}, \qquad \lambda_{\text{elec}} = 4\,\lambda_{\text{fs}}, \qquad \lambda_{\mu} = \frac{\lambda_{\text{fs}}}{n_\mu}
$$
$\lambda_{\text{tooth}}$ belongs to every toothed pulley and toothed idler in the path, $\lambda_{\text{rev}}$ to run-out of a pulley or idler (one cycle per revolution of that part), $\lambda_{\text{fs}}$ to detent torque (one cycle per full step, `references/electromechanical/stepper-microstepping-physics`) and $\lambda_{\text{elec}}$ to microstep non-linearity over the electrical cycle (`references/dynamics/stepper-electromagnetic-spring-midband-resonance`). A non-sinusoidal error also carries harmonics at $\lambda_k / n$.

### 2. Tone Frequency and Critical Speed
$$
f_k = \frac{n\,v}{\lambda_k}, \qquad v_{\text{crit},k} = \frac{f_n\,\lambda_k}{n}
$$
For a resonance $f_n$ with damping ratio $\zeta$ the response stays within 3 dB of its peak for speeds of about $v_{\text{crit}}(1 \pm \zeta)$. $v$ is belt speed. On a CoreXY (`references/kinematics/corexy-motion`) an axis-aligned move runs both belts at toolhead speed, so marks appear at $\lambda_k$ on the part; a $45^\circ$ move runs one belt at $\sqrt2$ times toolhead speed and holds the other, so marks appear at $\lambda_k/\sqrt2$ along the wall.

### 3. Response Amplitude
A ripple of amplitude $\delta_k$ at the pulley is a base displacement for the belt-carriage oscillator, so the toolhead moves by $\delta_k\,|T(f_k)|$ with the transmissibility $T$ of `references/dynamics/frf-estimation-accelerometer-signal-processing`:
$$
|x_{\text{toolhead}}| \approx \delta_k \ (f_k \ll f_n), \qquad \approx \frac{\delta_k}{2\zeta}\ (f_k = f_n), \qquad \approx \delta_k\left(\frac{f_n}{f_k}\right)^2 (f_k \gg f_n,\ \text{light damping})
$$

### 4. Polygon (Chordal) Effect
A rigid-link drive wraps a sprocket as a polygon of circumradius $R = p / (2\sin(\pi/z))$, so at constant shaft speed the output speed swings between $\omega R$ and $\omega R\cos(\pi/z)$:
$$
\varepsilon = \frac{v_{\max} - v_{\min}}{v_{\max}} = 1 - \cos\frac{\pi}{z} \approx \frac{\pi^2}{2 z^2}
$$
Integrating that speed error over one tooth, $x(\theta) = R\sin\theta$ against its mean line for $|\theta| \le \pi/z$ (derivation), gives a position error of period $p$ and peak
$$
\delta_{\text{poly}} \approx \frac{\pi^2}{18\sqrt3}\,\frac{p}{z^2} = 0.317\,\frac{p}{z^2}
$$
Both scale as $1/z^2$. A toothed belt is not a chain: its cord bends continuously around the pulley, so these are upper bounds. Tsubaki puts toothed-belt chordal action generally below 0.6 %, rising to 2–3 % when pulley-centre deflection and pitch errors add.

### 5. Eccentricity
A pulley or idler whose pitch circle is offset by $e$ from its axis of rotation delivers $x(\theta) = r\theta + e\sin\theta$ (derivation), i.e. a position error of amplitude $e$ once per revolution and a speed ripple of amplitude $e/r$.

### 6. What Moves the Periods
- **0.9° motor:** $N_{\text{fs}}$ doubles, so $\lambda_{\text{fs}}$ and $\lambda_{\text{elec}}$ halve; their critical speeds halve and their tones at a given speed double.
- **More pulley teeth:** $\lambda_{\text{rev}}$, $\lambda_{\text{fs}}$ and $\lambda_{\text{elec}}$ grow with $z$ and the polygon terms fall as $1/z^2$; $\lambda_{\text{tooth}}$ does not change.
- **Smooth idlers on the belt back:** no teeth mesh there, so that idler contributes only its once-per-revolution term.
- **Print speed:** the only remedy that needs no hardware is to keep outer-wall speed out of the bands of Section 2.

## Assumptions & Valid Domain

- The periods are kinematic and exact. The amplitudes $\delta_k$ are not: no primary measurement of tooth-mesh, detent or run-out ripple for 2GT belts on 20-tooth pulleys was found, and the 2 mm attribution itself rests on community observation (Ellis). The rigid-link figures of Section 4 bound the polygon term only.
- Section 3 is the steady-state response of a single mode. Reaching it takes about 4.7 cycles at $\zeta = 0.1$ (`references/dynamics/damping-models-rayleigh-modal-conversions`), so short segments show less than the full amplification.
- Belt speed must be constant; during acceleration the tone sweeps and does not dwell on the resonance.
- Mid-band stepper instability and rotor resonance are separate mechanisms (`references/dynamics/stepper-electromagnetic-spring-midband-resonance`); that file gives the motor tones as functions of rotor tooth count, this one as spatial periods.
- Extruder-side periodicity (drive-gear teeth, filament diameter) produces flow ripple with its own spacing and is not covered.

## Simulation Notes (`printsim` / `kalico`)

- Model each source as a position disturbance $\delta_k\sin(2\pi s/\lambda_k)$ in belt travel $s$, not in time, injected at the pulley or idler it belongs to. Speed sweeps then reproduce the bands without further tuning; the amplitudes remain user inputs until measured.
- Input shaping cannot remove a VFA: the disturbance is not in the commanded trajectory, so no command filter acts on it. Only moving $v$ out of the band, changing $\lambda_k$, raising damping, or an absorber (`references/dynamics/tuned-mass-dampers-den-hartog`) helps.
- Diagnosis: a drive tone moves in proportion to speed in an accelerometer spectrum, a structural resonance does not. On the part, spacing times the belt-travel ratio of Section 2 identifies $\lambda_k$.

## Worked Example

`components/pulleys/generic-2gt-20t-6mm-drive-pulley` (20 teeth, pitch diameter 12.732 mm) with `components/belts/gates-2gt-6mm-ll` (pitch 2.0 mm), driven by `components/motors/ldo-42sth48-2504ac` (1.8°) or `components/motors/ldo-42sth48-2004mah-vrn` (0.9°). Axis resonance from the worked example of `references/dynamics/belt-stiffness-resonance`: $k_{\text{eff}} = 6.76\times10^4$ N/m on the 0.382 kg `assemblies/toolheads/voron-stealthburner-cw2-revo-baseline`, $f_n = 66.95$ Hz, with $\zeta = 0.1$ (Klipper default). Recomputed in Python.
- **Periods:** $d_{\text{rot}} = 20\times2 = 40$ mm ($\pi\times12.732 = 40.00$ mm). 1.8°: $\lambda_{\text{fs}} = 0.2$ mm, $\lambda_{\text{elec}} = 0.8$ mm, 1/16 microstep 12.5 µm. 0.9°: 0.1 mm, 0.4 mm, 6.25 µm. $\lambda_{\text{tooth}} = 2$ mm, $\lambda_{\text{rev}} = 40$ mm for the pulley and for either 20-tooth-size idler.
- **Tones at 150 mm/s (1.8°):** tooth mesh 75 Hz, electrical cycle 187.5 Hz, full step 750 Hz, pulley revolution 3.75 Hz.
- **Critical speeds for 66.95 Hz:** tooth mesh $66.95\times2 = 133.9$ mm/s (band 120.5–147.3 mm/s; exact half-power points $0.884$ and $1.086\,f_n$); second tooth harmonic 67.0 mm/s; electrical cycle 53.6 mm/s (1.8°) or 26.8 mm/s (0.9°); full step 13.4 mm/s or 6.7 mm/s; pulley revolution 2678 mm/s, never reached, so run-out acts quasi-statically (amplification 1.01 at 300 mm/s).
- **45° wall on CoreXY:** tooth marks every $2/\sqrt2 = 1.41$ mm, critical toolhead speed $133.9/\sqrt2 = 94.7$ mm/s.
- **Polygon bound, 20 teeth:** $\varepsilon = 1 - \cos(\pi/20) = 1.23\,\%$; $\delta_{\text{poly}} = 1.59$ µm (closed form 1.58 µm). At resonance this bound becomes $1.59 \times 5.1 = 8.1$ µm at the toolhead; at 300 mm/s (150 Hz, $r = 2.24$) it is attenuated to $1.59\times0.27 = 0.43$ µm. For 16 teeth the bound is 1.92 % and 2.48 µm, for 32 teeth 0.48 % and 0.62 µm.
- **Away from resonance:** the 1.8° electrical-cycle tone at 100 mm/s (125 Hz, $r = 1.87$) is passed at 0.42 of its drive-side amplitude, the full-step tone (500 Hz) at 0.033.
