---
id: references/thermal/polymer-extrusion-rheology-graetz
schema_version: 1
record_type: reference
domain: thermal
title: Hotend Graetz Melt-Zone Conduction & Rabinowitsch Shear-Thinning Nozzle Pressure Drop
summary: Coupled 1D axial FVM heatbreak thermal model, Graetz thermal-penetration melt ceiling, Arrhenius temperature-shifted power-law viscosity, and Rabinowitsch capillary + convergent-cone pressure drop for FDM nozzles.
tags:
  - extrusion
  - rheology
  - graetz
  - rabinowitsch
  - volumetric-flow
  - hotend
  - printsim
verification: unverified
used_by:
  - printsim
variables:
  - symbol: "Q_{\\max}"
    unit: m^3/s
    description: Maximum sustainable volumetric flow rate limited by thermal conduction or extruder push force
  - symbol: "\\Delta P"
    unit: Pa
    description: Total melt pressure drop across melt chamber, convergent cone, and nozzle orifice
  - symbol: "n"
    unit: dimensionless
    description: Ostwald-de Waele shear-thinning power-law index (0.36 PLA, 0.40 PETG, 0.32 ABS/ASA; these values are unsourced, see the provenance note in section 2)
  - symbol: "K(T)"
    unit: Pa*s^n
    description: Temperature-shifted polymer melt consistency index via Arrhenius shift a_T(T)
constants:
  pla_power_law_n_ratio: 0.36
  petg_power_law_n_ratio: 0.40
  abs_power_law_n_ratio: 0.32
  pa12_cf_power_law_n_ratio: 0.34
  tpu_95a_power_law_n_ratio: 0.48
related_ids:
  - references/thermal/hotend-lumped-thermal-model
  - references/dynamics/pressure-advance-extruder-flow
  - materials/generic-pla
  - materials/generic-petg
  - materials/generic-abs
  - materials/generic-tpu-95a
  - components/hotends/lukes-lab-chube-conduction
  - components/hotends/tricorn-long
sources:
  - type: paper
    title: Osswald, Puentes & Kattinger (2018), Fused Filament Fabrication Melting Model, Additive Manufacturing 22
    url: https://doi.org/10.1016/j.addma.2018.04.030
    accessed: "2026-11-26"
    notes: Full text not accessible on 2026-11-26 (paywalled); only the abstract was read, via the Semantic Scholar record for this DOI. The abstract describes an analytical melt-film model (melting with pressure-flow melt removal at the nozzle contraction) and names no Graetz solution and no per-material power-law indices. None of the constants in this file could be confirmed against it.
  - type: paper
    title: Mackay et al. (2017), The performance of the hot end in a plasticating 3D printer, J. Rheology 61(2)
    url: https://doi.org/10.1122/1.4973852
    accessed: "2026-11-26"
    notes: Full text not accessible on 2026-11-26 (paywalled); only the abstract on the publisher landing page was read. It reports maximum feed speeds for ABS, PLA and a PLA-PHB copolymer and an approximate energy balance relating a Peclet number to a dimensionless temperature. PETG, PA12-CF and TPU are not among the materials, and none of the constants in this file could be confirmed against it.
  - type: paper
    title: Lienhard & Lienhard (2024), A Heat Transfer Textbook, 6th ed. (v6.00) — sections 7.2 and 7.4
    url: https://ahtt.mit.edu/wp-content/uploads/2024/04/AHTTv600.pdf
    accessed: "2026-11-26"
    notes: "Added 2026-11-26. Eq. 7.57 (printed p. 380): for an isothermal wall, h_bar P L / (m_dot c_p) = -ln((T_w - T_b,out)/(T_w - T_b,in)); eq. 7.23: fully developed laminar Nu_D = 3.657 at uniform wall temperature; eq. 7.26: Gz = Re_D Pr D / x. Used to correct and close the section 1 expression."
  - type: paper
    title: Colon Quintana (2021), Understanding Melting in Fused Filament Fabrication Process, PhD preliminary report, University of Wisconsin-Madison
    url: https://additive-mfg.me.wisc.edu/wp-content/uploads/sites/950/2022/04/main.pdf
    accessed: "2026-11-26"
    notes: "Added 2026-11-26. Eq. 3.2 Arrhenius shift (used for PLA, E_a = 80574.4 J/mol at a 200 C reference) and eq. 3.3 WLF (used for ABS); eq. 3.22-3.23 power-law tube flow; eq. 3.25-3.29 Bellini model, F = dP x filament area with dP_capillary = K(T) ((1+3n)/(4n) 32 Q/(pi D_C^3))^n 4 L_C/D_C plus barrel and conical-contraction terms; Table 5.1 power-law fits n = 0.2847 (ABS), 0.4287 (PLA). States that the Osswald et al. (2018) model was derived for a Newtonian melt."
updated: "2026-11-26"
---

## Overview

Maximum hotend volumetric flow $Q_{\max}$ is bounded simultaneously by **heater power**, **radial polymer thermal diffusivity inside the melt zone (Graetz limit)**, and **extruder push-force vs. shear-thinning nozzle pressure drop**.

Source status (2026-11-26): the full texts of the two papers this file was written from could not be opened. Their abstracts describe a Péclet-number energy balance (Mackay et al.) and a melt-film removal model (Osswald et al.), not the expressions in this exact form, so the equations below were checked against the open sources added on that date instead. The 1D finite-volume heatbreak model named in the summary is not described in this file.

## Governing Equations

### 1. Graetz Thermal-Penetration Melt Flow Limit
For filament thermal diffusivity $\alpha_p = k_p / (\rho C_p)$ and heated melt-zone length $L_{\text{melt}}$, core-centerline heating requires Graetz number $\text{Gz} = Q / (\alpha_p L_{\text{melt}})$ below a geometry-dependent threshold (higher for CHT split-core nozzles):
$$
Q_{\text{thermal}} \approx \frac{\alpha_p \, L_{\text{melt}} \, f_{\text{geom}}}{\ln\!\left(\dfrac{T_{\text{block}} - T_{\text{in}}}{T_{\text{block}} - T_{\text{extrudable}}}\right)}
$$
Corrected 2026-11-26: the logarithm was previously written as a multiplier, which would make the limit grow without bound as the required exit temperature approaches the block temperature. The isothermal-wall energy balance $\bar{h} P L / (\dot{m} c_p) = \ln[(T_w - T_{b,\text{in}}) / (T_w - T_{b,\text{out}})]$ (Lienhard & Lienhard, eq. 7.57), with $P = \pi D$, $\bar{h} = \overline{\text{Nu}}_D\,k_p / D$ and $\dot{m} c_p = \rho C_p Q$, gives $Q = \pi\,\overline{\text{Nu}}_D\,\alpha_p L_{\text{melt}} / \ln(\cdot)$. For a round bore therefore $f_{\text{geom}} = \pi\,\overline{\text{Nu}}_D$, with the wall at $T_{\text{block}}$ and $T_{\text{extrudable}}$ read as the required bulk-mean exit temperature (a centerline criterion is stricter). $\overline{\text{Nu}}_D = 3.657$ for fully developed laminar flow at uniform wall temperature and is larger while the temperature profile is still developing; a melt zone fed by a solid filament core is not that idealised flow, so treat the result as an order-of-magnitude bound. The $\text{Gz} = Q / (\alpha_p L_{\text{melt}})$ used here equals $\dot{m} c_p / (k_p L_{\text{melt}})$, which is $\pi/4$ times the $\text{Re}\,\text{Pr}\,D/L$ definition. No sourced $f_{\text{geom}}$ was found for split-core (CHT) nozzles; the statement that their threshold is higher is qualitative.

### 2. Arrhenius Power-Law Viscosity & Rabinowitsch Pressure Drop
With shear-thinning index $n$ and Arrhenius shift $a_T(T) = \exp\!\left[\frac{E_a}{R}\left(\frac{1}{T} - \frac{1}{T_{\text{ref}}}\right)\right]$, the Rabinowitsch-corrected apparent wall shear rate in a capillary of radius $R_n$ and length $L_n$ is:
$$
\dot{\gamma}_w = \frac{3n + 1}{4n} \cdot \frac{4 Q}{\pi R_n^3}, \qquad \Delta P_{\text{cap}} = \frac{2 L_n}{R_n} K(T)\, \dot{\gamma}_w^n
$$
Summing $\Delta P_{\text{cap}}$ with the convergent nozzle-cone entry drop gives total filament back-pressure force $F_{\text{ext}} = \Delta P_{\text{total}} \cdot \frac{\pi}{4} d_{\text{fil}}^2$, capped by the extruder's maximum push force.

The capillary expression and the piston-force relation are those of the Bellini model as restated by Colón Quintana (2021, eq. 3.25–3.29), where the barrel and conical-contraction terms are also given. That source applies the Arrhenius shift to semi-crystalline PLA and a WLF shift to amorphous ABS.

**Verification tier.** This record is marked `verification: unverified` because the power-law indices in `constants` have no traceable source; the Graetz, Arrhenius and Rabinowitsch equations themselves were checked against the cited sources.

**Provenance of the power-law indices.** The per-material indices in `constants` (0.36 PLA, 0.40 PETG, 0.32 ABS, 0.34 PA12-CF, 0.48 TPU 95A) could not be traced to any source and should be treated as unsourced placeholders. The two cited papers could be read only as abstracts: Mackay et al. tested ABS, PLA and a PLA–PHB copolymer, and the Osswald et al. model is reported to assume a Newtonian melt. The one open data set found gives $n = 0.2847$ for ABS and $n = 0.4287$ for PLA (power-law fits to complex-viscosity master curves at a 200 °C reference; Colón Quintana 2021, Table 5.1). No open values were found for PETG, PA12-CF or TPU.
