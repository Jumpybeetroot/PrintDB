---
id: references/materials_mechanics/short-fiber-composites-halpin-tsai-orientation
schema_version: 1
record_type: reference
domain: materials_mechanics
title: Stiffness of Chopped-Fibre Filaments — Halpin–Tsai Aligned Short-Fibre Moduli, Shear-Lag Length Efficiency & Critical Length, Orientation Averaging, and Road-Direction Anisotropy
summary: Halpin-Tsai longitudinal and transverse moduli of an aligned short-fibre ply, the shear-lag fibre-length efficiency factor and critical fibre length, Krenchel orientation efficiency and the 3/8-5/8 random-in-plane average, and measured fibre orientation in printed carbon-fibre ABS explaining why CF and GF prints are far stiffer along the road than across it or between layers.
tags:
  - composites
  - carbon-fiber
  - glass-fiber
  - halpin-tsai
  - shear-lag
  - krenchel
  - anisotropy
  - printsim
verification: datasheet
used_by:
  - printsim
variables:
  - symbol: "E_f, E_m"
    unit: Pa
    description: Young's modulus of fibre and matrix
  - symbol: "V_f"
    unit: dimensionless
    description: Fibre volume fraction
  - symbol: "l, d"
    unit: m
    description: Fibre length and diameter (aspect ratio l/d); l_c is the critical length for full stress transfer
  - symbol: "E_L, E_T"
    unit: Pa
    description: Moduli of a fully aligned short-fibre ply along and across the fibres
  - symbol: "\\eta_l"
    unit: dimensionless
    description: Fibre-length (shear-lag) efficiency factor, load carried by a short fibre relative to a continuous one
  - symbol: "\\eta_o"
    unit: dimensionless
    description: Fibre-orientation (Krenchel) efficiency factor; bounded by the orientation-tensor component a_33 along the load
  - symbol: "\\beta"
    unit: dimensionless
    description: Shear-lag parameter multiplying the aspect ratio
constants:
  halpin_tsai_transverse_modulus_zeta_ratio: 2
  halpin_tsai_shear_modulus_zeta_ratio: 1
  krenchel_random_in_plane_ratio: 0.375
  krenchel_random_3d_ratio: 0.2
  typical_carbon_fibre_modulus_gpa: 210
  typical_glass_fibre_modulus_gpa: 70
  printed_abs_cf_orientation_a33_10wt_ratio: 0.915
  printed_abs_cf_orientation_a33_20wt_ratio: 0.909
  printed_abs_cf_orientation_a33_30wt_ratio: 0.901
  compression_molded_abs_cf_orientation_a33_10wt_ratio: 0.729
  compression_molded_abs_cf_orientation_a33_20wt_ratio: 0.484
  printed_abs_cf_fibre_length_low_mm: 0.2
  printed_abs_cf_fibre_length_high_mm: 0.4
  carbon_fibre_diameter_low_um: 5
  carbon_fibre_diameter_high_um: 7
related_ids:
  - references/materials_mechanics/fff-orthotropic-laminate-infill
  - references/materials_mechanics/mahieux-reifsnider-polymer-temp
  - references/materials_mechanics/abrasive-wear-archard-nozzle-life
  - references/materials_mechanics/part-warping-residual-stress-bed-adhesion
  - materials/generic-pc
  - materials/3dxtech-carbonx-ezpc-cf
  - materials/generic-abs
  - materials/3dxtech-carbonx-abs-cf
  - materials/generic-pa12-cf15
sources:
  - type: paper
    title: Alzetta & Heltai (2019), Multiscale modeling of fiber reinforced materials via non-matching immersed methods, arXiv 1906.03881 (section 4.3, Random fibers)
    url: https://ar5iv.labs.arxiv.org/html/1906.03881
    accessed: "2026-11-26"
    notes: "Halpin-Tsai expressions as used there (after Halpin & Kardos 1976 and Agarwal et al.): eta_L = (Ef/Em - 1)/(Ef/Em + 2 l/d), eta_T = (Ef/Em - 1)/(Ef/Em + 2), E_L/Em = (1 + (2 l/d) eta_L Vf)/(1 - eta_L Vf), E_T/Em = (1 + 2 eta_T Vf)/(1 - eta_T Vf); random in-plane modulus 3/8 E_L + 5/8 E_T, shear modulus 1/8 E_L + 1/4 E_T, Poisson ratio E/(2G) - 1; remark that some authors use l/d instead of 2 l/d. The source prints E_L and E_T normalised by Em."
  - type: paper
    title: Kundalwal (2017), Review on Modeling of Mechanical and Thermal Properties of Nano- and Micro-Composites, arXiv 1708.00764
    url: https://arxiv.org/pdf/1708.00764
    accessed: "2026-11-26"
    notes: Halpin-Tsai equations described as semi-empirical curve fits to elasticity solutions; reinforcing factor 2 for the transverse modulus and 1 for the in-plane shear modulus of circular fibres in a square array; statement (after Tucker and Liang) that Mori-Tanaka and Halpin-Tsai are the efficient analytical approaches for aligned short-fibre composites. Equation bodies in this PDF were not machine-readable and are taken from the Alzetta and Heltai paper.
  - type: paper
    title: Nairn (2011), Aspect Ratio Requirements for Nanotube-Reinforced, Polymer-Matrix Composites, Composites Part A (accepted author manuscript)
    url: https://www.cof.orst.edu/cof/wse/faculty/Nairn/papers/CNTShearElsart.pdf
    accessed: "2026-11-26"
    notes: "Eq. 1-6: modified rule of mixtures with fibre efficiency factor; shear-lag result eta_f = 1 - tanh(beta rho)/(beta rho) with rho = l/d; rho for 90 percent efficiency = 10/beta; Cox parameter beta = 2 sqrt(Gm / (Ef ln(1/Vf))) and the warning that it is inaccurate, mis-predicting required aspect ratios by more than an order of magnitude against finite-element results. DOI 10.1016/j.compositesa.2011.08.012."
  - type: paper
    title: Wikipedia, Fiber-reinforced composite
    url: https://en.wikipedia.org/wiki/Fiber-reinforced_composite
    accessed: "2026-11-26"
    notes: Isostrain and isostress rules of mixtures; fibre-end force balance d(sigma_f)/dx = 4 tau / d; critical aspect ratio l_c/d = sigma_f / (2 tau); average fibre stress and fibre efficiency factor above and below l_c; orientation efficiency 1 aligned, about 0.375 random in-plane, 0.2 random in three dimensions.
  - type: paper
    title: Summerscales, Composites Design and Manufacture (University of Plymouth teaching notes), Rule of mixtures for elastic properties
    url: https://ecm-academics.plymouth.ac.uk/jsummerscales/MATS347/MATS347A2%20E-G-nu.htm
    accessed: "2026-11-26"
    notes: Rule of mixtures with fibre-length and fibre-orientation distribution factors; Krenchel factor values 1 (unidirectional, parallel), 1/2 (biaxial, parallel), 3/8 (random in-plane), 1/4 (biaxial at 45 degrees), 0 (perpendicular); typical fibre moduli 70 GPa glass, 210 GPa carbon; Halpin-Tsai parameter depends on inclusion geometry, packing and loading direction and its constancy for random composites has been questioned.
  - type: paper
    title: Tekinalp et al. (2014), Highly oriented carbon fiber-polymer composites via additive manufacturing, Composites Science and Technology 105 (DOE accepted manuscript)
    url: https://www.osti.gov/servlets/purl/1185523
    accessed: "2026-11-26"
    notes: "Chopped Hexcel AS4 carbon fibre (3.2 mm as supplied, 5-7 um diameter) in ABS at 10-40 wt percent, printed through a 0.5 mm nozzle with roads parallel to the load and compared with compression moulding: fibre length after processing 0.2-0.4 mm; Table 1 orientation tensor a33 = 0.915 / 0.909 / 0.901 printed versus 0.729 / 0.484 / 0.523 moulded at 10 / 20 / 30 wt percent; printed void fraction 16-27 percent; inner-bead voids and fibre pull-out. DOI 10.1016/j.compscitech.2014.10.009."
updated: "2026-11-26"
---

## Overview

`references/materials_mechanics/fff-orthotropic-laminate-infill` treats each printed layer as an orthotropic ply and stacks plies by laminate theory, but takes the ply constants $E_1$, $E_2$ as measured inputs. For chopped carbon- or glass-fibre filament those constants can be estimated from the constituents: fibre and matrix moduli, volume fraction, fibre aspect ratio after compounding and extrusion, and how well the nozzle aligns the fibres with the road. The same micromechanics explains the datasheet pattern of CF and GF filaments: a large modulus gain along the road, little gain across roads, and almost none between layers.

## Governing Equations

### 1. Bounds (continuous aligned fibres)
$$
E_{\parallel} = V_fE_f + (1-V_f)E_m, \qquad E_{\perp} = \left[\frac{V_f}{E_f} + \frac{1-V_f}{E_m}\right]^{-1}
$$

### 2. Halpin–Tsai, Aligned Short Fibres
$$
\frac{E_L}{E_m} = \frac{1 + \zeta_L\,\eta_L\,V_f}{1 - \eta_L\,V_f}, \qquad \eta_L = \frac{E_f/E_m - 1}{E_f/E_m + \zeta_L}, \qquad \zeta_L = \frac{2l}{d}
$$
$$
\frac{E_T}{E_m} = \frac{1 + 2\,\eta_T\,V_f}{1 - \eta_T\,V_f}, \qquad \eta_T = \frac{E_f/E_m - 1}{E_f/E_m + 2}
$$
The same form with $\zeta = 1$ gives the in-plane shear modulus. $E_T$ does not contain the fibre length. As $l/d \to \infty$ the longitudinal expression tends to the rule of mixtures of section 1.

### 3. Shear Lag, Length Efficiency and Critical Length
Load enters a fibre through interfacial shear over its ends, $d\sigma_f/dx = 4\tau/d$, so a fibre shorter than
$$
l_c = \frac{\sigma_f\,d}{2\,\tau}
$$
never reaches the stress $\sigma_f$ a continuous fibre would carry. For stiffness the elastic shear-lag solution gives the fraction of continuous-fibre load carried:
$$
\eta_l = 1 - \frac{\tanh(\beta\,l/d)}{\beta\,l/d}, \qquad \beta_{\text{Cox}} = 2\sqrt{\frac{G_m}{E_f\,\ln(1/V_f)}}
$$
and 90 % efficiency needs $l/d \approx 10/\beta$.

### 4. Orientation Averaging
Modified rule of mixtures along a chosen direction:
$$
E = \eta_o\,\eta_l\,E_f\,V_f + E_m\,(1 - V_f), \qquad \eta_o = \langle\cos^4\varphi\rangle
$$
with $\varphi$ the angle between fibre and load. The average reproduces the tabulated Krenchel values: 1 aligned, $1/2$ for 0/90, $3/8$ random in-plane, $1/4$ for ±45°, $1/5$ random in three dimensions, 0 transverse. Because $\cos^4\varphi \le \cos^2\varphi$ and by Jensen's inequality, a measured orientation-tensor component bounds it (derived):
$$
a_{33}^{\,2} \;\le\; \eta_o \;\le\; a_{33}
$$
For fibres random in the plane of a sheet the quasi-isotropic-laminate average of the Halpin–Tsai ply is
$$
E_{\text{rand}} = \tfrac{3}{8}E_L + \tfrac{5}{8}E_T, \qquad G_{\text{rand}} = \tfrac{1}{8}E_L + \tfrac{1}{4}E_T
$$

### 5. Printed Parts
Extrusion through the nozzle aligns fibres with the road: printed ABS/CF reached $a_{33} \approx 0.90$–$0.92$ along the road against $0.48$–$0.73$ for compression moulding. Each road is therefore close to the aligned ply of section 2, with $E_1 \approx E_L$ along the road and $E_2 \approx E_T$ across it; the interlayer direction is also transverse to the fibres and additionally crosses the weld. The ply constants then feed the laminate equations of the linked reference unchanged.

## Assumptions & Valid Domain

- Halpin–Tsai is a semi-empirical fit to elasticity solutions for aligned, uniformly dispersed, perfectly bonded fibres of one length. A review (after Tucker and Liang) counts it, with Mori–Tanaka, among the efficient analytical estimates for aligned short fibres; the factor $2l/d$ versus $l/d$ differs between authors.
- The Cox shear-lag parameter is retained because it is the form quoted in composites texts, but it is known to be inaccurate; use $\eta_l$ from it as an indication, not a prediction. The two routes (section 2, sections 3–4) do not agree with each other closely.
- Filament makers report fibre content by mass, and fibre length is degraded by compounding and by the nozzle. Volume fraction and aspect ratio in the printed road are therefore rarely known; inferring an effective $V_f$ from a datasheet modulus, as below, is a calibration, not a measurement.
- Printed short-fibre parts measured in the opened source contained 16–27 % voids and showed fibre pull-out, both of which lower stiffness and strength below the ideal-bond estimates.
- The 3/8–5/8 average is for in-plane random orientation; its attribution (often given as Tsai–Pagano or Halpin–Pagano) was not checked in an opened primary source. Strength, unlike stiffness, is controlled by $l_c$, interface strength and voids; no interfacial shear strength for a filament system was found in an opened source.

## Simulation Notes (`printsim` / `kalico`)

- Give fibre-filled material records separate road-direction and transverse moduli. Where only one datasheet modulus exists (usually measured along the roads of a flat specimen) set $E_1$ to it and estimate $E_2$ from section 2 with the back-solved $V_f$; do not use the datasheet value isotropically for parts loaded across roads or between layers.
- The matrix modulus falls with temperature (`references/materials_mechanics/mahieux-reifsnider-polymer-temp`) while the fibre modulus is taken as constant, so re-evaluate section 2 with $E_m(T)$: $E_T$ follows the matrix almost one-to-one and $E_L$ much less, so anisotropy grows in a hot chamber.

## Worked Example

Matrix `materials/generic-pc` ($E_m = 2350\ \text{MPa}$, $\nu_m = 0.37$), carbon fibre $E_f = 210\ \text{GPa}$ (typical value), fibre $0.3\ \text{mm} \times 6\ \text{µm}$ so $l/d = 50$ (mid-range of the printed ABS/CF measurements; range 29–80).

- $E_f/E_m = 89.4$, $\zeta_L = 100$, $\eta_L = 0.467$, $\eta_T = 0.967$.
- At $V_f = 0.10$: $E_L = 2350 \times (1 + 4.67)/(1 - 0.0467) = 13970\ \text{MPa}$, $E_T = 2350 \times 1.193/0.903 = 3105\ \text{MPa}$, ratio 4.5. Rule-of-mixtures ceiling $23115\ \text{MPa}$. Random in-plane: $E = 7180\ \text{MPa}$, $G = 2520\ \text{MPa}$, $\nu = 0.42$.
- Shear lag: $G_m = 858\ \text{MPa}$, $\beta_{\text{Cox}} = 2\sqrt{858/(210000\,\ln 10)} = 0.0842$, $\eta_l = 0.60$, $0.76$, $0.85$ for $l/d = 29$, 50, 80; 90 % needs $l/d = 119$. With $\eta_o$ between $0.81$ and $0.90$ (from $a_{33} = 0.90$) section 4 gives $15.1$–$16.5\ \text{GPa}$ at $l/d = 50$, above the Halpin–Tsai $14.0\ \text{GPa}$; random in-plane ($\eta_o = 3/8$) gives $8.1\ \text{GPa}$.
- Calibration against records: `materials/3dxtech-carbonx-ezpc-cf` lists $6980\ \text{MPa}$. Solving section 2 for $V_f$ gives an effective aligned $V_f = 0.041$ at $l/d = 50$ (0.054 at 29, 0.034 at 80), for which $E_T = 2640\ \text{MPa}$ and $E_L/E_T = 2.6$. The same step for `materials/3dxtech-carbonx-abs-cf` ($5210\ \text{MPa}$) on `materials/generic-abs` ($2100\ \text{MPa}$) gives $V_f = 0.029$, $E_T = 2280\ \text{MPa}$, ratio 2.3. In both cases the transverse modulus is within 13 % of the unfilled polymer.
