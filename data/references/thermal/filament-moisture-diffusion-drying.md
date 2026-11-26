---
id: references/thermal/filament-moisture-diffusion-drying
schema_version: 1
record_type: reference
domain: thermal
title: Moisture in Hygroscopic Filament — Fickian Diffusion Into a Cylinder, Fourier-Number Uptake & Drying Time, Temperature Dependence, Sorption Isotherms and Effects in the Melt
summary: Radial Fickian diffusion in a filament with the Bessel-series solution and the t ~ R^2/D scaling, Fourier numbers for 50 to 99 percent uptake or drying, measured room-temperature diffusivities and sorption capacities of printing filaments, concentration- and temperature-dependent diffusivity of polyamide 6, Arrhenius interpolation of drying time, and what absorbed water does at nozzle temperature (steam volume, voids, hydrolytic chain scission).
tags:
  - moisture
  - hygroscopic
  - filament
  - drying
  - diffusion
  - hydrolysis
  - printsim
verification: datasheet
used_by:
  - printsim
variables:
  - symbol: "D"
    unit: m^2/s
    description: Diffusion coefficient of water in the polymer
  - symbol: "R"
    unit: m
    description: Filament radius
  - symbol: "\\text{Fo}"
    unit: dimensionless
    description: Fourier number D t / R^2
  - symbol: "M_t / M_\\infty"
    unit: dimensionless
    description: Fraction of the final mass change (uptake or loss) completed at time t
  - symbol: "w_\\infty"
    unit: percent by mass
    description: Equilibrium moisture content at a given relative humidity
  - symbol: "E_a"
    unit: J/mol
    description: Activation energy of diffusion
constants:
  gas_constant_j_per_mol_k: 8.314
  water_molar_mass_g_per_mol: 18.015
  fourier_number_50pct_ratio: 0.0631
  fourier_number_80pct_ratio: 0.2147
  fourier_number_95pct_ratio: 0.4543
  nylon_pa6_66_filament_room_temp_diffusivity_mm2_per_h: 0.001
  pc_filament_room_temp_diffusivity_mm2_per_h: 0.00472
  pla_filament_room_temp_diffusivity_mm2_per_h: 0.0151
  nylon_pa6_66_filament_sorption_capacity_12_to_97_rh_pct: 8.127
  pla_filament_sorption_capacity_12_to_97_rh_pct: 0.706
  pc_filament_sorption_capacity_12_to_97_rh_pct: 0.55
  pa6_moulded_diffusivity_23c_water_m2_per_s: 3.6e-13
  pa6_moulded_diffusivity_80c_water_m2_per_s: 1.9e-11
  pa6_mutual_diffusivity_80c_dry_limit_m2_per_s: 2.5e-12
  pa6_mutual_diffusivity_80c_saturated_m2_per_s: 5.5e-11
  pa6_saturation_80c_water_pct: 8.9
related_ids:
  - references/fluid_cooling/melt-viscosity-cross-wlf-carreau-yasuda
  - references/materials_mechanics/polymer-creep-findley-burgers-tts
  - references/materials_mechanics/mahieux-reifsnider-polymer-temp
  - materials/polymaker-fiberon-pa6-cf20
  - materials/generic-pa12-cf15
  - materials/generic-pla
  - materials/generic-pc
sources:
  - type: paper
    title: Aniskevich, Bulderberga & Stankevics (2023), Moisture Sorption and Degradation of Polymer Filaments Used in 3D Printing, Polymers 15(12), 2600 (open access)
    url: https://pmc.ncbi.nlm.nih.gov/articles/PMC10304609/
    accessed: "2026-11-26"
    notes: "Fick's second law for a bounded cylinder and its double (Bessel x Fourier) series solution, Eq. 1-6, with Fo = D t / R^2; isotherm fit w_inf = a RH^c + b (Table 2, Henry's law c = 1 for PLA, PETG, PC, CPE, PEKK, PEI; BET type 3 with c = 2 for nylon and 1.76 for ABS); sorption capacities between 12 and 97 percent RH; Table 3 constant diffusion coefficients in mm^2/h and time to 80 percent of equilibrium at 97 percent RH for 2.8 mm filament (nylon 360 h, PC 92 h, PLA 27 h, CPE 165 h); nylon (Ultimaker Nylon, PA6/66) modulus -83 percent and strength -42 percent when saturated. Tests at room temperature (value not stated) in desiccators over salt solutions. DOI 10.3390/polym15122600."
  - type: paper
    title: Sambale, Maisl, Herrmann & Stommel (2021), Characterisation and Modelling of Moisture Gradients in Polyamide 6, Polymers 13(18), 3141 (open access)
    url: https://pmc.ncbi.nlm.nih.gov/articles/PMC8468858/
    accessed: "2026-11-26"
    notes: "Injection-moulded PA6 (Durethan B 31 SK) bars 4 x 2 x 80 mm in water: D = 3.6e-13 m^2/s at 23 C from the sorption curve, 1.9e-11 m^2/s at 80 C, concentration-dependent mutual coefficient at 80 C rising from 2.5e-12 (dry) to 5.5e-11 m^2/s (89000 ppm), saturation about 8.9 percent at 80 C, glass transition about 60 C dry and about -20 C saturated, and the statement that an Arrhenius conversion between the two temperatures is not valid because it holds only below the glass transition. DOI 10.3390/polym13183141."
  - type: paper
    title: Gong, Runzi, Wang & Wu (2022), Impact of Moisture Absorption on 3D Printing Nylon Filament, Proc. 33rd Solid Freeform Fabrication Symposium
    url: https://utw10945.utweb.utexas.edu/sites/default/files/2022/Impact%20of%20Moisture%20Absorption%20on%203D%20Printing%20Nylon.pdf
    accessed: "2026-11-26"
    notes: 1.75 mm nylon filament held at 40 C and 80 percent RH - about 1 wt percent as received (0.9 percent in the tensile series), about 5.5 wt percent after 72 h with no sign of saturation; bubbles from evaporating water burst at the nozzle tip, void formation and foaming, extrusion inconsistency, rougher walls, lower strength and much lower ductility of printed specimens.
  - type: paper
    title: Spina & Cavalcante (2021), Hygromechanical Performance of Polyamide Specimens Made with Fused Filament Fabrication, Polymers 13(15), 2401 (open access)
    url: https://pmc.ncbi.nlm.nih.gov/articles/PMC8347257/
    accessed: "2026-11-26"
    notes: PA6 and PA6 with 30 percent glass fibre 1.75 mm filaments dried on the spool at 80 C for 8 h in a forced-air oven before printing; used as the reference drying practice in the worked example. DOI 10.3390/polym13152401.
  - type: paper
    title: Wikipedia, Polyethylene terephthalate (drying section)
    url: https://en.wikipedia.org/wiki/Polyethylene_terephthalate
    accessed: "2026-11-26"
    notes: PET is hygroscopic; if the moisture level is too high when it is melt-processed, hydrolysis reduces the molecular weight by chain scission and the product becomes brittle. No residual-moisture limit is given on the page.
  - type: paper
    title: Wikipedia, Properties of water
    url: https://en.wikipedia.org/wiki/Properties_of_water
    accessed: "2026-11-26"
    notes: Molar mass of water 18.015 g/mol, used in the steam-volume estimate.
updated: "2026-11-26"
---

## Overview

Polyamides, polyesters, polycarbonate and PLA take up water from room air. In the solid it lowers the glass transition and the modulus (see `references/materials_mechanics/mahieux-reifsnider-polymer-temp` and the moisture caveat in `references/materials_mechanics/polymer-creep-findley-burgers-tts`); in the nozzle it turns to steam and, in condensation polymers, cuts chains. A filament is a long cylinder, so both the time for an open spool to pick up water and the time a dryer needs to remove it follow from radial diffusion with one material parameter, $D(T)$.

## Governing Equations

### 1. Radial Fickian Diffusion
$$
\frac{\partial C}{\partial t} = D\left(\frac{\partial^2 C}{\partial r^2} + \frac{1}{r}\frac{\partial C}{\partial r}\right), \qquad C(R,t) = C_s,\quad C(r,0) = C_0
$$

### 2. Series Solution and Fourier Number
For a long filament (the axial term of the source's finite-cylinder solution dropped), with $\text{Fo} = Dt/R^2$ and $J_0(\gamma_n) = 0$:
$$
\frac{M_t}{M_\infty} = 1 - \sum_{n=1}^{\infty}\frac{4}{\gamma_n^2}\,e^{-\gamma_n^2\,\text{Fo}} \;\approx\; 1 - 0.692\,e^{-5.783\,\text{Fo}} \quad (\text{Fo} \gtrsim 0.1)
$$
The same curve describes uptake and drying when $D$ is constant. Computed from the series: 50 % at $\text{Fo} = 0.0631$, 80 % at $0.2147$, 90 % at $0.3344$, 95 % at $0.4543$, 99 % at $0.7326$; at short times $M_t/M_\infty \approx 4\sqrt{\text{Fo}/\pi} - \text{Fo}$ (agrees with the series to 0.1 % at $\text{Fo} = 0.01$). Hence
$$
t_x = \text{Fo}_x\,\frac{R^2}{D}
$$
so time scales with the square of filament diameter: 2.85 mm filament is $(2.85/1.75)^2 = 2.65$ times slower than 1.75 mm.

### 3. Equilibrium Moisture Content
Fitted sorption isotherms of printing filaments have the form
$$
w_\infty = a\,\text{RH}^{\,c} + b
$$
with $c = 1$ (Henry's law) for PLA, PETG, PC, CPE, PEKK and PEI, and $c > 1$ (BET type 3: uptake accelerating with humidity) for nylon ($c = 2$) and ABS ($c = 1.76$). The diffusion solution only sets how fast $w_\infty$ is approached; the isotherm sets how much water there is to remove.

### 4. Temperature and Concentration Dependence of $D$
$$
D(T) = D_0\,\exp\!\left(-\frac{E_a}{R_g T}\right), \qquad \frac{D(T_2)}{D(T_1)} = \exp\!\left[\frac{E_a}{R_g}\left(\frac{1}{T_1} - \frac{1}{T_2}\right)\right]
$$
In polyamide 6, $D$ also rises with water content: the mutual coefficient at 80 °C increases 22-fold from the dry limit to saturation. Drying therefore slows as the filament dries, and the dry-limit value governs the last few tenths of a percent.

### 5. Water in the Melt (derived, ideal gas)
A mass fraction $w$ of water in a melt of density $\rho$ released as steam at nozzle temperature $T$ and pressure $p$ occupies
$$
\frac{V_{\text{steam}}}{V_{\text{melt}}} = \frac{w\,\rho\,R_g\,T}{M_w\,p}
$$
The expansion is realised where the pressure falls to ambient, consistent with the reported bubbles bursting at the nozzle tip and voids frozen into the extrudate. Independently, water hydrolyses the ester links of polyesters at melt temperature, lowering molecular weight by chain scission and embrittling the part; for polyamide filament the opened sources report hydrolysis only as a possibility.

## Published Parameters

| Material (form) | Condition | $D$ | Capacity / saturation |
| :--- | :--- | :--- | :--- |
| Nylon PA6/66 filament | room temp., humid air | $0.001\ \text{mm}^2/\text{h}$ ($2.8\times10^{-13}\ \text{m}^2/\text{s}$) | 8.1 % between 12 and 97 % RH |
| PC / PLA filament | same | $0.00472$ / $0.0151\ \text{mm}^2/\text{h}$ | 0.55 % / 0.71 % |
| PA6, moulded | water, 23 °C / 80 °C | $3.6\times10^{-13}$ / $1.9\times10^{-11}\ \text{m}^2/\text{s}$ (mutual at 80 °C: $2.5\times10^{-12}$ dry to $5.5\times10^{-11}$ saturated) | 8.9 % at 80 °C |

No diffusivity for PA12, PPA, PET-CF or PPS filament, and no drying-temperature limit or residual-moisture target for any filament, was found in an opened source; use the filament maker's data for those.

## Assumptions & Valid Domain

- Constant-$D$ Fickian diffusion with a fixed surface concentration. The source fits needed a concentration-dependent $D$ for ABS, PETG, PVDF and two PLA grades, and moulded PA6 is described with a concentration-dependent coefficient.
- The two PA6 temperatures straddle the dry glass transition (about 60 °C) and water lowers it further, so the Arrhenius form is used here only to interpolate between 23 and 80 °C, not to extrapolate; the source's authors regard it as invalid across $T_g$.
- Filament on a spool is not a free cylinder: inner wraps exchange with stagnant air trapped in the winding, so a spool dries more slowly than a single strand. The single-strand time is a lower bound.
- Fibre-filled grades are treated with neat-polymer $D$; fibres and voids change both the path and the capacity, and no measured value for a filled filament was found.
- The room-temperature filament data state no temperature, and their isotherm offsets $b$ are negative, i.e. moisture content appears to be counted from the as-received state; only the capacities between 12 and 97 % RH are stored here.

## Simulation Notes (`printsim` / `kalico`)

- Track filament moisture as a state: uptake from the isotherm at ambient RH with $t_{80} = 0.2147R^2/D$, removal in the dryer with $D$ at dryer temperature.
- Feed moisture into melt models as a void fraction (section 5) and, for polyamides, as a modulus and $T_g$ shift of the printed part; viscosity parameters in `references/fluid_cooling/melt-viscosity-cross-wlf-carreau-yasuda` are moisture-specific.

## Worked Example

1.75 mm filament ($R = 0.875\ \text{mm}$) of `materials/polymaker-fiberon-pa6-cf20` (density $1.17\ \text{g/cm}^3$, print temperature 290 °C), using neat-polyamide diffusivities.

- **Uptake at room temperature**, $D = 0.001\ \text{mm}^2/\text{h}$: $t_{50} = 0.0631 \times 0.875^2/0.001 = 48\ \text{h}$, $t_{80} = 164\ \text{h}$, $t_{95} = 348\ \text{h}$. With the moulded-PA6 value $3.6\times10^{-13}\ \text{m}^2/\text{s}$: $t_{80} = 127\ \text{h}$. An exposed strand is most of the way to equilibrium within a week. For comparison `materials/generic-pc` filament ($0.00472$): $t_{80} = 35\ \text{h}$; `materials/generic-pla` ($0.0151$): $11\ \text{h}$.
- **Check against the source**: for its 2.8 mm filaments the same formula gives $t_{80} = 421$, $89$, $28$ and $170\ \text{h}$ for nylon, PC, PLA and CPE against the reported 360, 92, 27 and 165 h.
- **Drying at 80 °C**: $t_{80} = 0.2147 \times (0.875\times10^{-3})^2/D$ is $0.83\ \text{h}$ at the saturated mutual coefficient, $2.4\ \text{h}$ at $1.9\times10^{-11}$, and $18.3\ \text{h}$ at the dry-limit $2.5\times10^{-12}\ \text{m}^2/\text{s}$; $t_{95}$ at $1.9\times10^{-11}$ is $5.1\ \text{h}$. The published practice of 8 h at 80 °C sits inside this range.
- **Cooler dryer**: the two PA6 values give an apparent $E_a = 8.314\,\ln(52.8)/(1/296.15 - 1/353.15) = 60.5\ \text{kJ/mol}$, so $D(60\ ^\circ\text{C}) \approx 5.5\times10^{-12}\ \text{m}^2/\text{s}$ and $t_{80} = 8.3\ \text{h}$; each 10 K lost near 60–70 °C costs a factor 1.9 in time.
- **Steam**: 1 wt % water at 290 °C and 1 atm gives $0.01 \times 1170 \times 8.314 \times 563.15/(0.018015 \times 101325) = 30$ volumes of steam per volume of melt; 0.1 wt % still gives 3.0.
