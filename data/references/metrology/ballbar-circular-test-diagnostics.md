---
id: references/metrology/ballbar-circular-test-diagnostics
schema_version: 1
record_type: reference
domain: metrology
title: Circular (Ballbar) Test Diagnostics — Radial Deviation Signatures of Squareness, Scale Mismatch, Backlash, Lag Mismatch & Vibration
summary: ISO 230-4 circular-test quantities (radial deviation F, circular deviation G, circular hysteresis H), the first-order projection of axis errors onto the radius, and the shape, amplitude and feed/radius/direction scaling of each error signature, with the centripetal acceleration v^2/R that drives the dynamic ones.
tags:
  - ballbar
  - circular-test
  - iso-230-4
  - squareness
  - backlash
  - servo-mismatch
  - metrology
  - printsim
verification: calculated
used_by:
  - printsim
variables:
  - symbol: "R, v, \\theta, s"
    unit: m, m/s, rad, dimensionless
    description: Commanded radius, constant path feed, polar angle of the commanded point from +X, and contouring sense (s = +1 anticlockwise, -1 clockwise)
  - symbol: "\\Delta R(\\theta), F, G, H"
    unit: m
    description: Radial deviation of the actual path (positive outward) and the ISO 230-4 radial deviation, circular deviation and circular hysteresis
  - symbol: "E_x, E_y"
    unit: m
    description: Position error of the tool point along X and Y at the commanded point
  - symbol: "\\omega, a, f_c"
    unit: rad/s, m/s^2, Hz
    description: Angular rate v/R, centripetal acceleration v^2/R and per-axis sinusoid frequency v/(2 pi R)
  - symbol: "\\alpha, \\varepsilon_x, \\varepsilon_y, B_x, B_y"
    unit: rad, dimensionless, m
    description: XY out-of-squareness (E_x = alpha y, the Klipper skew factor k_xy), axis scale errors, and lost motion of each axis on reversal
  - symbol: "\\tau, \\omega_n, \\zeta, m, k"
    unit: s, rad/s, dimensionless, kg, N/m
    description: Per-axis first-order lag time constant (inverse position-loop gain), drive natural frequency, damping ratio, moving mass and drive stiffness
  - symbol: "A_i, t_i, \\sigma_T"
    unit: dimensionless, s, s
    description: Input-shaper impulse amplitudes and centred times, and their amplitude-weighted RMS time spread
  - symbol: "t_s, F_c, F_s"
    unit: s, N, N
    description: Stall time at an axis reversal, Coulomb (sliding) friction and static (breakaway) friction
constants:
  iso_230_4_min_partial_arc_deg: 90
  asme_b5_54_feed_low_pct: 10
  asme_b5_54_feed_high_pct: 80
  commercial_ballbar_typical_radius_mm: 100
  commercial_ballbar_resolution_um: 0.1
  commercial_ballbar_accuracy_um: 0.5
  printsim_ballbar_radius_mm: 50
  printsim_ballbar_speed_max_mm_per_s: 120
  printsim_ballbar_polar_bin_deg: 5
related_ids:
  - references/metrology/geometric-error-budget-abbe-htm
  - references/kinematics/bed-mesh-skew-twist-compensation
  - references/kinematics/arc-segmentation-chordal-error
  - references/dynamics/belt-stiffness-resonance
  - references/dynamics/input-shaping-zv-mzv-ei
  - references/dynamics/empirical-printer-shaper-benchmarks
  - assemblies/toolheads/voron-stealthburner-cw2-dragon-hf
  - components/belts/gates-2gt-6mm-ll
sources:
  - type: paper
    title: "ISO 230-4:1996 Test code for machine tools — Part 4: Circular tests for numerically controlled machine tools (first edition, publisher sample pages)"
    url: https://cdn.standards.iteh.ai/samples/4111/6aee9793de6e4f9d9028c788303326f4/ISO-230-4-1996.pdf
    accessed: "2026-11-26"
    notes: "Scope and clause 3 read in the free sample. Nominal path may be a full circle or a partial circle of at least 90 deg (3.1); circular hysteresis H = maximum radial difference between a clockwise and an anticlockwise actual path, referred to the least-squares centre of both (3.3); circular deviation G = minimum radial separation of two concentric circles enveloping the actual path, which may be evaluated as the maximum radial range around the least-squares circle (3.4); radial deviation F = deviation between actual and nominal path with the centre from instrument centring or least-squares centring, reported as F_max and F_min, positive away from the centre (3.5); G needs no calibrated length, F does. Later editions were not opened."
  - type: paper
    title: "Xing, Bonev, Champliaud & Liu (2024), Optimizing dynamic measurement accuracy for machine tools and industrial robots with unscented Kalman filter and particle swarm optimization methods, Meas. Sci. Technol. 35, 085601 (open access, doi 10.1088/1361-6501/ad4666)"
    url: https://espace2.etsmtl.ca/28769/1/Bonev-I-2024-28769.pdf
    accessed: "2026-11-26"
    notes: "Eq. (5): Delta R = (E_x X + E_y Y + E_z Z) / R after dropping second-order terms — the projection used in section 2. Section 1: ASME B5.54 recommends 10 % and 80 % of maximum feed rate; higher feed rates expose servo-dynamic errors (following error, servo mismatch, reversal spikes), lower feed rates give a clearer view of geometric errors (squareness, scaling, straightness). Section 2: least-squares centring and circularity as the range of the radial error."
  - type: paper
    title: "Quality Magazine — The Ins and Outs of Ballbar Calibration"
    url: https://qualitymag.com/articles/84126-the-ins-and-outs-of-ballbar-calibration
    accessed: "2026-11-26"
    notes: "Qualitative plot signatures used to check the derived shapes: backlash is a step along one axis, reversal spikes are short spikes at axis turnaround, scale mismatch is an oval stretched along one axis, squareness is an oval at 45 deg that stays put when the direction changes, servo mismatch is a 45 deg oval that swaps diagonal with direction. Typical test radius 100 mm (50 mm to over 1000 mm, small-circle kit down to 15 mm); sensor resolution 0.1 um, accuracy +/-0.5 um at 20 C; long radii favour geometric errors, small radii dynamic ones."
  - type: github
    title: "Kalico klippy/chelper/kin_shaper.c — init_shaper() and shift_pulses()"
    url: https://raw.githubusercontent.com/KalicoCrew/kalico/main/klippy/chelper/kin_shaper.c
    accessed: "2026-11-26"
    notes: "Read in a local Kalico checkout. Shaper amplitudes are normalised to sum to one and the pulse times are shifted by their amplitude-weighted mean, so the shaper has zero net delay — the basis for the statement in section 7 that a shaper changes the circle radius but adds no first-order phase mismatch between axes."
  - type: github
    title: "printsim src/printsim/gcode/ballbar.py and docs/PHYSICS_AUDIT_2026-11.md"
    url: https://github.com/Jumpybeetroot/printsim
    accessed: "2026-11-26"
    notes: "Read in a local checkout, for context only. The virtual ballbar runs a 50 mm radius circle at min(0.45 x max velocity, 120 mm/s), evaluates radial error over one full revolution and bins it onto 72 polar angles (5 deg). The audit lists open findings against the lag model of that module; this reference states the physics independently of the implementation."
updated: "2026-11-26"
---

## Overview

A circular test commands two axes to interpolate a circle of radius $R$ at constant feed $v$ and records how far the actual path departs from that circle. On machine tools the instrument is a telescoping ballbar between a table-mounted and a spindle-mounted ball; a printer has no such socket, but the same test can be run virtually (`printsim`) or printed as a thin ring and measured. Its diagnostic value is that each error source leaves a distinct shape in the polar plot of $\Delta R(\theta)$, and each shape scales differently with radius, feed and contouring direction, so two or three runs separate geometry from dynamics.

## Governing Equations

### 1. Evaluation Quantities (ISO 230-4)
With $\Delta R(\theta) = r_{\text{act}}(\theta) - R$, positive away from the centre:
- **Radial deviation** $F$: $\Delta R$ about the nominal centre (instrument centring, or least-squares centring for a full circle), reported as $F_{\max}$ and $F_{\min}$. It needs a calibrated radius and contains any uniform size error.
- **Circular deviation** $G$: minimum radial separation of two concentric circles enveloping the actual path; it may be evaluated as the radial range about the least-squares circle, $G = \max\Delta R_{LS} - \min\Delta R_{LS}$. It is insensitive to centring and to a uniform radius change.
- **Circular hysteresis** $H$: maximum radial difference between a clockwise and an anticlockwise path about their common least-squares centre.

### 2. Projection of Axis Errors onto the Radius
To first order in the errors,
$$
\Delta R = \frac{E_x X + E_y Y}{R} = E_x\cos\theta + E_y\sin\theta
$$
A constant offset $(c_x, c_y)$ gives $c_x\cos\theta + c_y\sin\theta$, a once-per-revolution term removed by least-squares centring; the diagnostic content is in the mean, the twice-per-revolution terms and the steps.

### 3. Circle Kinematics
$$
\omega = \frac{v}{R}, \qquad a = \frac{v^2}{R} = R\,\omega^2, \qquad f_c = \frac{v}{2\pi R}
$$
Each axis follows a sinusoid of amplitude $R$, peak velocity $v$ and peak acceleration $a$ at frequency $f_c$. X reverses at $\theta = 0^\circ, 180^\circ$ (where Y moves at full speed) and Y at $90^\circ, 270^\circ$; at a reversal the reversing axis is at peak acceleration $a$.

### 4. Squareness and Scale Mismatch (Geometric, Proportional to $R$)
A shear $E_x = \alpha\,y$ gives an ellipse on the $45^\circ/135^\circ$ diagonals; scale errors $E_x = \varepsilon_x x$, $E_y = \varepsilon_y y$ give an ellipse aligned with the axes:
$$
\Delta R_{\text{sq}} = \frac{\alpha R}{2}\sin 2\theta, \qquad
\Delta R_{\text{sc}} = R\left[\frac{\varepsilon_x + \varepsilon_y}{2} + \frac{\varepsilon_x - \varepsilon_y}{2}\cos 2\theta\right]
$$
The diameter differences are $D_{45^\circ} - D_{135^\circ} = 2\alpha R$ and $D_x - D_y = 2R(\varepsilon_x - \varepsilon_y)$. Both are independent of feed and direction; the common scale term $(\varepsilon_x + \varepsilon_y)/2$ appears only in $F$.

### 5. Backlash and Reversal Spikes
Lost motion that lags the direction of travel, $E_x = -\tfrac{B_x}{2}\,\text{sgn}(\dot x)$, produces a step of height $B_x$ in $\Delta R$ at the X reversals and $B_y$ at the Y reversals, outward in the direction of travel, and contributes $B_x|\cos\theta| + B_y|\sin\theta| \le \sqrt{B_x^2 + B_y^2}$ to $H$. It is independent of $R$ and $v$.

An elastic drive with sliding friction behaves the same without any mechanical play (quasi-static derivation): the drive is wound up by $F_c/k$ against the motion, so reversal costs $B_{\text{eq}} = 2F_c/k$, with a transient spike of about $(F_s - F_c)/k$ before breakaway. If instead an axis simply stalls for a time $t_s$ at reversal, the command recedes from the turning point at the centripetal acceleration, and the spike height and angular width are
$$
\Delta R_{\text{spike}} \approx \frac{a\,t_s^2}{2} = \frac{v^2 t_s^2}{2R}, \qquad \Delta\theta \approx \frac{v\,t_s}{R}
$$

### 6. Following Lag, Lag Mismatch and Elastic Growth
If each axis reproduces its sinusoid with amplitude ratio $A$ and phase lag $\varphi$, then $x = R A_x\cos(\theta - s\varphi_x)$, $y = R A_y\sin(\theta - s\varphi_y)$ and
$$
\Delta R = R\left[(A_x - 1)\cos^2\theta + (A_y - 1)\sin^2\theta\right] + s\,\frac{R}{2}\,(\varphi_x - \varphi_y)\sin 2\theta
$$
- **First-order lag** $\tau$ (servo position loop, or any first-order command filter): $\varphi = \omega\tau$, $A - 1 \approx -\tfrac12(\omega\tau)^2$. Equal lags shrink the circle by $a\tau^2/2$; unequal lags give a $45^\circ$ ellipse of amplitude $\tfrac{v}{2}|\tau_x - \tau_y|$ that swaps diagonal with direction, proportional to feed and independent of radius.
- **Mass on an elastic drive** (open-loop stepper and belt, $\omega \ll \omega_n$, $\zeta^2 \ll 1$): $A - 1 \approx (\omega/\omega_n)^2$, $\varphi \approx 2\zeta\,\omega/\omega_n$. The circle grows on each axis by $\Delta R = a/\omega_n^2 = m\,a/k$, centripetal force over drive stiffness. Different $\omega_n$ on X and Y give an axis-aligned ellipse with $D_x - D_y = 2a\,(\omega_{nx}^{-2} - \omega_{ny}^{-2})$ that does not flip, plus a flipping $45^\circ$ term of amplitude $v\,|\zeta_x/\omega_{nx} - \zeta_y/\omega_{ny}|$.
- **Input shaper** with impulses $(A_i, t_i)$, $\sum A_i = 1$, centred so that $\sum A_i t_i = 0$ (as Klipper/Kalico do): the amplitude ratio is $1 - \tfrac12\omega^2\sigma_T^2$ with $\sigma_T^2 = \sum A_i t_i^2$ and there is no first-order phase term, so $\Delta R = -a\,\sigma_T^2/2$. For an undamped ZV shaper at frequency $f$, $\sigma_T = 1/(4f)$ and $\Delta R = -a/(32 f^2)$.
- **CoreXY belt mismatch:** with lumped belt stiffnesses $k_A$, $k_B$ acting on $x + y$ and $x - y$, a quasi-static centripetal load $m\,a$ gives $\Delta R = \frac{m a}{4 k_A k_B}\left[(k_A + k_B) - (k_A - k_B)\sin 2\theta\right]$: a $45^\circ$ ellipse like squareness, but growing with $v^2/R$.

### 7. Vibration
A vibration of frequency $f$ is laid along the path with wavelength $\lambda = v/f$, i.e. $N = 2\pi R f / v$ undulations per revolution at an angular pitch of $360^\circ/N$.

## Assumptions & Valid Domain

- Sections 2 and 4-7 are first order in the errors ($\Delta R \ll R$) and are this file's own derivations from the projection in section 2; only the definitions in section 1, the projection itself and the qualitative plot shapes come from the cited sources.
- The ISO definitions are those of the 1996 first edition, the only text opened. Later editions (2005, 2022) are reported to replace circular hysteresis $H$ by a bi-directional circular deviation; that was not confirmed in an opened source. Vendor conventions for reporting individual errors (squareness in µm/m, servo mismatch in ms) were likewise not confirmed and are not used.
- The lag results require $\omega\tau \ll 1$ and $\omega \ll \omega_n$ and treat each axis as a single mode. The elastic-growth terms drop contributions of order $\zeta^2(\omega/\omega_n)^2$: with assumed $\zeta_x = 0.06$, $\zeta_y = 0.08$ an exact evaluation of the worked example changes $D_y - D_x$ from 1.60 to 1.45 µm. Near a structural resonance the full frequency response is needed.
- The friction results are quasi-static and assume one stiffness $k$ between motor and carriage; real belts are position dependent (`references/dynamics/belt-stiffness-resonance`). An open-loop stepper has no servo following error. Its only first-order lags are electrical, and a commanded circle on a stepper-and-belt axis grows rather than shrinks unless a shaper or filter is applied.

## Simulation Notes (`printsim` / `kalico`)

- Evaluate $G$ about the least-squares centre and $F$ about the commanded centre, and run both directions. The direction-even part $\tfrac12(\Delta R_{ccw} + \Delta R_{cw})$ isolates squareness, scale and elastic growth; the direction-odd part $\tfrac12(\Delta R_{ccw} - \Delta R_{cw})$ isolates lag mismatch and backlash.
- Separate geometry from dynamics by rerunning at a second feed or radius: amplitudes proportional to $R$ are geometric (squareness, scale), a constant step is backlash, amplitudes proportional to $v$ are lag mismatch, and amplitudes proportional to $v^2/R$ are elastic growth, shaper smoothing or reversal stalls.
- A first-order command pre-filter of time constant $\tau$ shrinks the radius by $a\tau^2/2$ and, if it differs between axes, adds the direction-swapping ellipse of section 6. Applying one on top of a plant model that already contains the same lag counts it twice.
- To resolve a vibration of frequency $f$ the angular sampling must be finer than $v/(2Rf)$ rad. `printsim` reports 72 bins of $5^\circ$ and keeps the extreme value in each, which preserves peak amplitude but cannot show more than 36 lobes per revolution.
- Klipper/Kalico plan a circle as short chords (`references/kinematics/arc-segmentation-chordal-error`); firmware skew correction (`references/kinematics/bed-mesh-skew-twist-compensation`) removes the squareness term only.

## Worked Example

`assemblies/toolheads/voron-stealthburner-cw2-dragon-hf` (444 g dressed) on a stock Voron Trident 300, for which `references/dynamics/empirical-printer-shaper-benchmarks` records MZV shaper fits at 52.5 Hz (X) and 46.0 Hz (Y). Taking those as $\omega_n/2\pi$ gives $m/k = 1/\omega_n^2$ directly, without the belt span length.
- **Kinematics** at the `printsim` default $R = 50$ mm, $v = 120$ mm/s: $\omega = 2.4$ rad/s, $f_c = 0.382$ Hz, $a = 288\ \text{mm/s}^2$, one revolution in 2.62 s.
- **Elastic growth:** $a/\omega_n^2 = 2.65$ µm on X and $3.45$ µm on Y, so an axis-aligned ellipse with $D_y - D_x = 1.60$ µm. At $R = 10$ mm and $v = 300$ mm/s ($a = 9000\ \text{mm/s}^2$, $f_c = 4.77$ Hz) the same terms are 82.7 µm and 107.7 µm.
- **Shaper smoothing:** an undamped ZV shaper at the same frequencies shrinks the radius by $a/(32f^2) = 3.27$ µm (X) and $4.25$ µm (Y), slightly more than the elastic growth ($1/32$ against $1/4\pi^2 = 1/39.5$), so the sign of the net radius change depends on the shaper.
- **Squareness:** the Klipper documentation skew example of the linked reference, $k_{xy} = -0.016951$, gives $|\alpha| R/2 = 0.424$ mm and a diagonal diameter difference of 1.70 mm; evaluating the sheared circle exactly gives $+0.426/-0.422$ mm, so the first-order form is good to 0.4 %. A scale mismatch of 0.1 % gives an ellipse amplitude of 25 µm and 50 µm in $G$.
- **Lag mismatch** of 1 ms at 120 mm/s: $\pm 60$ µm on the diagonals at any radius, swapping diagonal with direction; an equal lag of 2 ms on both axes shrinks the radius by only $a\tau^2/2 = 0.58$ µm.
- **Reversal stall** of 20 ms: spike $a t_s^2/2 = 57.6$ µm, $2.75^\circ$ wide. **Vibration** at 52.5 Hz: $\lambda = 2.29$ mm, 137 undulations per revolution at a $2.62^\circ$ pitch — finer than the $5^\circ$ bins.
