---
schema_version: 1
id: references/thermal/hotend-melt-flow-benchmarks-and-physics
record_type: reference
domain: thermal
title: Coupled 2D Axisymmetric Hotend Melt-Flow PDE, Wall Thermal Droop & Multi-Hotend Flow Benchmarks
verification: measured
updated: "2026-12-05"
used_by:
  - printsim
  - kalico
summary: >-
  First-principles 2D axisymmetric non-isothermal melt-flow solver (radial heat diffusion,
  DSC apparent heat capacity for latent heat, Cross-WLF non-isothermal velocity profile with
  automatic cold-core plug behavior, viscous dissipation, Kattinger X-ray CT upstream air-gap
  contact reduction, segmented block/thread/nozzle wall droop, and sock/part-cooling loss)
  anchored to primary peer-reviewed force/CT curves, CNC Kitchen extrusion benchmarks,
  Bondtech's 30-point CHT whitepaper matrix, E3D flow tables, and Monolith HF3 CFD/ABS measurements.
tags:
  - hotend
  - melt-flow
  - volumetric-flow
  - graetz
  - cross-wlf
  - cht
  - benchmarks
  - printsim
constants:
  revo_40w_idle_loss_sock_fan_off_180c_w: 7.6
  revo_40w_idle_loss_sock_fan_off_290c_w: 15.6
  revo_40w_idle_loss_sock_fan_on_180c_w: 13.2
  revo_40w_idle_loss_sock_fan_on_290c_w: 26.0
  revo_40w_idle_loss_nosock_fan_on_180c_w: 16.4
  revo_40w_idle_loss_nosock_fan_on_290c_w: 32.8
  pla_melt_power_per_mm3_s_w: 0.50
  kattinger_ps486n_lh_mm: 20.50
  kattinger_ps486n_rc_mm: 0.20
  kattinger_ps486n_r0_mm: 1.00
  kattinger_ps486n_lc_mm: 0.60
  colon_abs_gear_slip_force_n: 16.8
  colon_pla_gear_slip_force_n: 19.0
  monolith_straight_bore_50mm3s_exit_avg_c: 247.0
  monolith_straight_bore_50mm3s_exit_core_c: 171.0
  monolith_hf3_50mm3s_exit_avg_c: 287.0
  monolith_hf3_50mm3s_exit_core_c: 262.0
  monolith_hf3_abs_300c_sustained_flow_mm3_per_s: 83.0
variables:
  - symbol: "T(r, z)"
    description: Axisymmetric radial-axial polymer temperature field inside the heated bore, cone, and capillary
    unit: "K"
  - symbol: "T_w(z)"
    description: Local inner-bore metal wall temperature including radial block/nozzle resistance, M6 thread contact resistance, and nozzle-hex part-cooling droop
    unit: "K"
  - symbol: "G(z)"
    description: Local axial pressure gradient -dP/dz satisfying exact radial flow integral Q = pi * int_0^R r^2 * gamma_dot(r) dr
    unit: "Pa/m"
  - symbol: "F(Q)"
    description: Total filament push force including non-isothermal barrel, CHT/HF channel, convergent cone, capillary land, and viscoelastic Bagley entry drop
    unit: "N"
  - symbol: "Q_{\\max}"
    description: Maximum volumetric flow bounded jointly by extruder push force (slip/skip), core melt quality (cool-center effect), and steady heater power
    unit: "mm^3/s"
related_ids:
  - references/thermal/polymer-extrusion-rheology-graetz
  - references/thermal/hotend-lumped-thermal-model
  - references/fluid_cooling/melt-viscosity-cross-wlf-carreau-yasuda
  - materials/fff-pla-cross-wlf-calibrated
  - materials/fff-abs-cross-wlf-calibrated
  - materials/fff-petg-cross-wlf-calibrated
  - materials/fff-asa-cross-wlf-calibrated
  - materials/fff-pa12-cf15-cross-wlf-calibrated
  - materials/fff-tpu-95a-cross-wlf-calibrated
  - materials/natureworks-ingeo-4032d
  - materials/tungsten-carbide-wc-co
  - components/hotends/e3d-v6-groove
  - components/hotends/e3d-volcano
  - components/hotends/e3d-revo-voron
  - components/hotends/monolith-50mm-hf-hotend
  - components/hotends/lukes-lab-chube-conduction
  - components/nozzles/bondtech-cht-coated-brass-v6-0-4
  - components/nozzles/e3d-revo-obxidian-0-4
sources:
  - type: paper
    title: "Kattinger, Kornely, Ehrler, Bonten & Kreutzbruck (2023), Analysis of melting and flow in the hot-end of a material extrusion 3D printer using X-ray computed tomography, arXiv:2308.13376"
    url: https://arxiv.org/abs/2308.13376
    accessed: "2026-12-05"
    notes: "360-deg in-situ X-ray CT of melt-wall contact length vs filament speed (0.5/2.0/4.0 mm/s, 220/240/260 C; higher speed increases upstream air gap, heater temp has negligible effect on gap fill) and 11-point PS486N extrusion force curve at 240 C (L_h=20.50 mm, R_0=1.0 mm, R_c=0.2 mm, L_c=0.6 mm, alpha=30 deg): 2.1 N @ 0.5 mm/s up to 21.8 N @ 8.0 mm/s (19.24 mm^3/s), departing sharply above isothermal Carreau-Yasuda past 3.0 mm/s (7.2 mm^3/s)."
  - type: paper
    title: "Colon Quintana (2021), Understanding Melting in Fused Filament Fabrication Process, PhD prelim report, UW-Madison"
    url: https://additive-mfg.me.wisc.edu/wp-content/uploads/sites/950/2022/04/main.pdf
    accessed: "2026-12-05"
    notes: "ZEISS CT V6 nozzle geometry (Table 6.1: 0.25/0.40/0.60 mm), Table 6.2/6.3 ABS MG94 & PLA properties/rheometry, 24 experimental F(v) curves across 0.25/0.40/0.60 mm x 200/210/220/230 C (Figs. 6.8-6.13), and critical gear-slip forces (16.8 N ABS, 19.0 N PLA)."
  - type: paper
    title: "Serdeczny, Comminal, Pedersen & Spangenberg (2020), Experimental and analytical study of the polymer melt flow through the hot-end in material extrusion additive manufacturing, Additive Manufacturing 32, 100997"
    url: https://doi.org/10.1016/j.addma.2019.100997
    accessed: "2026-12-05"
    notes: "E3D V6 0.4 mm PLA feeding force load-cell measurements at 190-230 C showing linear viscous regime (2-15 N) followed by sharp non-isothermal hockey-stick knee and force oscillations when unmelted solid core reaches nozzle cone."
  - type: paper
    title: "Anderegg et al. (2019), In-situ monitoring of polymer flow temperature and pressure in extrusion based additive manufacturing, Additive Manufacturing 26, 76-83"
    url: https://doi.org/10.1016/j.addma.2019.01.002
    accessed: "2026-12-05"
    notes: "Instrumented 0.4 mm ABS nozzle measuring -6.5 C (calibrated PID) to -11 C (default) melt temperature droop under extrusion and 0.14-6.9 MPa melt pressure."
  - type: measurement
    title: "CNC Kitchen (Stefan Hermann) — Flow Rate Benchmarking, Bondtech CHT, Volcano Spacer, Revo High Flow, and Bambu X1/P1P CHT Reviews"
    url: https://www.cnckitchen.com/blog/e3d-revo-high-flow-review
    accessed: "2026-12-05"
    notes: "Controlled mass-shortfall & meander benchmarks: V6 0.4 mm PLA 215 C = 10-15 mm^3/s (3% under @ 9, skips @ 15; hardened steel only worse below 200 C); Hemera 0.6 mm PLA 215 C = 15 (V6) / 30 (Volcano) / 40 (CHT) mm^3/s (5% under); 1.0 mm = 45 (Volcano) / 60 clean (CHT); Voron 2.4 CW2 0.4 mm PLA 220 C = 14-16 (Revo Std) / 22 (CHT) / 23.5-24 (Revo HF); Revo 40W idle duty 19/33/41% @ 180 C and 39/65/82% @ 290 C (sock+fan off / sock+fan on / no-sock+fan on), ~0.5 W/(mm^3/s) PLA melt power; Bambu X1 0.4 mm PLA 220 C = 23 (stock) / 32-34 (CHT)."
  - type: measurement
    title: "Bondtech Official White Paper — How to increase hotends' melt capacity using 3 key nozzle features"
    url: https://www.bondtech.se/intranet/white-paper-max-flow-rate/
    accessed: "2026-12-05"
    notes: "30-point controlled matrix on Prusa MK3S + LGX Shortcut Copperhead 50W with add:north X-PLA at 205/225/245 C across 0.6/0.8/1.0/1.4/1.8 mm standard vs CHT brass nozzles. Standard brass peaks at 0.8 mm (25/26/29.5 mm^3/s) and plateaus/drops at 1.0-1.8 mm (21-25.5 mm^3/s) due to Cool Center Effect; CHT climbs monotonically to 40.5/41.5/44 mm^3/s (+63.1% average gain)."
  - type: datasheet
    title: "E3D Official Revo High Flow, Revo ObXidian & Bambu High Flow ObXidian Specifications"
    url: https://e3d-online.com/products/revo-high-flow-nozzles
    accessed: "2026-12-05"
    notes: "Official E3D Prusament PLA 220 C (60W HeaterCore): Revo Std 13/14/17 mm^3/s vs Revo HF 18/22/28 mm^3/s (0.4/0.6/0.8 mm), Revo ObXidian Std 0.4 mm = 12 mm^3/s; Bambu HF ObXidian 0.4 mm = 29 PLA / 32 PETG / 35 ASA, 0.6 mm = 36 PLA / 42 PETG / 34 ASA."
  - type: measurement
    title: "Monolith3D Discord #updates — CloakedWayne & The_Adeo Melt-Zone CFD & Physical HF3 ABS Flow Benchmarks (2025-2026)"
    url: https://discord.com/channels/1227971059764953230/1333846047071539324/1575123083004481541
    accessed: "2026-12-05"
    notes: "45 mm x 1.9 mm bore inside 9 mm OD Al @ 300 C wall, ABS 80 C inlet, 50 mm^3/s CFD: straight bore avg 247 C / core 171 C vs HF3 avg 287 C / min 262 C (msg 1575123083004481541). Physical Monolith HF ABS @ 300 C, 85 C chamber, 80W heater, 40% CPAP: 60 mm^3/s (0.35A 17 mm extruder limit) -> 83 mm^3/s sustained (0.5A, 0.5 mm nozzle, 90% heater PWM; high-70s on 0.4 mm; melt ceiling 87-91 mm^3/s, msgs 1414697809273290805 & 1428289188901683241)."
---
## 1. Governing 2D Axisymmetric Non-Isothermal Melt-Flow PDE

Inside each axial zone of the melt channel (radius $R(z)$ or $N_{\text{ch}}$ equivalent hydraulic sub-channels for split-core CHT / Revo HF / HF3 geometries), high Péclet number ($\text{Pe} \sim 10^2\text{–}10^4$) justifies parabolic axial marching of the coupled energy and momentum balances:

$$\rho \, c_p^{\text{eff}}(T) \, u_z(r, z) \frac{\partial T}{\partial z} = \frac{1}{r}\frac{\partial}{\partial r}\!\left(r \, k_p \frac{\partial T}{\partial r}\right) + \eta(T, \dot\gamma)\,\dot\gamma^2$$

where $c_p^{\text{eff}}(T) = c_p + L_f \, g_{\text{DSC}}(T; T_m, \sigma_m)$ distributes semi-crystalline fusion enthalpy across the melting band (zero for amorphous ABS/ASA/PETG). At each axial slice $z_k$, the exact non-isothermal radial momentum balance satisfies:

$$\tau(r) = \frac{G\,r}{2}, \qquad \dot\gamma(r) = \frac{\tau(r)}{\eta(T(r), \dot\gamma(r))}, \qquad Q = \pi \int_0^R r^2\,\dot\gamma(r)\,dr$$

Because Cross-WLF viscosity $\eta_0(T)$ grows exponentially as $T \to T_g$ or $T_m$, any unmelted cold core automatically shears negligibly ($\dot\gamma \approx 0$) and translates as a rigid plug surrounded by a thin molten shear film. Entering the convergent nozzle cone ($R(z): R_0 \to R_c$), an unmelted core automatically chokes the annular film and generates the sharp pressure knee seen in Serdeczny (2020), Kattinger (2023), and Colón Quintana (2021).

## 2. Upstream Air Gap, Segmented Wall Thermal Droop & Convective Loss

1. **Kattinger CT Air Gap:** In the upper barrel ($D_0 > d_{\text{fil}}$), radial heat transfer traverses an annular air gap until the filament outer skin softens above $T_{\text{contact}}$ and expands to wet the wall; higher feed speeds push the contact line deeper into the barrel without shifting with heater setpoint alone.
2. **Segmented Metal Wall Temperature $T_w(z)$:** The metal path is decomposed into the heated block/barrel ($k_{\text{block}}$, heater coverage length $L_{\text{heater}}$), M6 thread contact resistance ($R_{\text{thread}}$), and nozzle body/cone/tip ($k_{\text{nozzle}}$). Polymer heat uptake $q_w''(z)$ and exposed nozzle-hex cooling (function of `part_cooling_cfm` and `silicone_sock` / Ti shield) depress $T_w(z)$ locally — isolating hardened-steel conductivity penalties to the nozzle zone rather than the entire melt barrel.
3. **Dual Physical Flow Ceilings:** Sustainable volumetric flow is bounded simultaneously by:
   - **Extruder push-force limit** $F(Q) \le F_{\max}$ (accounting for gear slip and motor pull-out),
   - **Cool-center / melt-quality limit** (centerline & exit melt temperature thresholds that explain Bondtech's 0.8→1.8 mm standard-nozzle plateau and CNC Kitchen's layer-strength drop), and
   - **Steady heater power budget** including sock- and fan-dependent idle losses calibrated to CNC Kitchen's Revo 40 W telemetry (`19% → 33% → 41%` @ 180 °C; `39% → 65% → 82%` @ 290 °C).
