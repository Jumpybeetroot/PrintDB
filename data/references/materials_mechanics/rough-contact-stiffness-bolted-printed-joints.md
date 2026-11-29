---
id: references/materials_mechanics/rough-contact-stiffness-bolted-printed-joints
schema_version: 1
record_type: reference
domain: materials_mechanics
title: Rough-Surface Contact Stiffness of a Clamped Joint (Load over Roughness, Mindlin Ratio) for Bolted Printed Parts
summary: Normal stiffness of two rough faces pressed together is the clamp load over about 0.4 of the rms roughness, independent of patch area; the tangential stiffness before slip follows Mindlin's ratio 2(1-nu)/(2-nu). With the 30 degree pressure cone this gives a 6-DOF spring per bolt for finite-element models of bolted printed assemblies, with no fitted joint factor.
tags:
  - bolted-joint
  - contact-stiffness
  - surface-roughness
  - mindlin
  - pressure-cone
  - printed-parts
  - toolhead
  - printsim
verification: calculated
used_by:
  - printsim
variables:
  - symbol: "F_N"
    unit: N
    description: Normal load carried by the contact (the bolt preload for a clamped joint)
  - symbol: "u"
    unit: m
    description: Mean separation of the two surfaces (falls as load rises)
  - symbol: "h_{\\text{rms}}"
    unit: m
    description: Root-mean-square height of the surface roughness; for two rough faces, the root sum of squares of each face's rms height
  - symbol: "\\gamma"
    unit: dimensionless
    description: Ratio of the separation decay length to the rms roughness in the exponential load-separation law
  - symbol: "k_N, k_T"
    unit: N/m
    description: Normal and tangential (pre-slip) stiffness of the whole contact patch
  - symbol: "\\nu"
    unit: dimensionless
    description: Poisson ratio of the contacting solids
  - symbol: "R, r"
    unit: m
    description: Outer radius of the clamped zone (pressure cone at the interface) and bolt-hole radius
  - symbol: "k_{\\theta}, k_{\\psi}"
    unit: N*m/rad
    description: Rocking stiffness of the patch about an in-plane axis and twisting stiffness about the bolt axis
constants:
  persson_separation_decay_gamma_ratio: 0.4
  akarapu_simulated_gamma_ratio: 0.48
  akarapu_gamma_spread_pct: 10.0
  pressure_cone_half_angle_deg: 30.0
  printsim_default_nut_factor_ratio: 0.2
  printsim_default_m3_torque_nm: 0.6
  printsim_default_m3_preload_n: 1000.0
  printsim_printed_face_rms_roughness_um: 15.0
  printsim_metal_face_rms_roughness_um: 1.6
  round_bead_wall_rms_over_bead_radius_ratio: 0.223
  mindlin_ratio_at_nu_0p30_ratio: 0.8235
  mindlin_ratio_at_nu_0p36_ratio: 0.7805
related_ids:
  - references/materials_mechanics/bolted-joint-preload-stiffness
  - references/materials_mechanics/fff-orthotropic-laminate-infill
  - references/materials_mechanics/heat-set-inserts-printed-plastic
  - references/materials_mechanics/hertzian-linear-rail-contact
  - references/dynamics/craig-bampton-cms-superelements
  - assemblies/toolheads/scarecrow-dreadnaught-cpap-v1-orbiter2-chube-air
  - components/linear_rails/hiwin-mgn12h
sources:
  - type: paper
    title: Akarapu, Sharp & Robbins (2010), Stiffness of Contacts Between Rough Surfaces, arXiv:1011.1479
    url: https://arxiv.org/abs/1011.1479
    accessed: "2026-11-28"
    notes: "HTML rendering (ar5iv) read in full. Load-separation law F_N = c A0 E' exp[-u / (gamma h_rms)] and Eq. 2, k_N = -dF_N/du = F_N / (gamma h_rms). Fitted gamma = 0.48, with best-fit values for all roughness exponents and system sizes within 10 % of it; earlier continuum calculations, elastic atomic calculations and experiments are described as consistent with gamma of about 0.4. The continuum ratio k_T / k_N = 2(1-nu)/(2-nu) < 1 is quoted and attributed to Mindlin and to Campana, Persson & Muser; their atomistic contacts gave a ratio above 1 and they note the ratio varies with crystal anisotropy. h_rms is defined as the rms variation in surface height. The journal reference is not printed on the page."
  - type: paper
    title: Pastewka, Prodanov, Lorenz, Muser, Robbins & Persson (2012), Finite-size scaling in the interfacial stiffness of rough elastic contacts, arXiv:1210.4635
    url: https://arxiv.org/abs/1210.4635
    accessed: "2026-11-28"
    notes: "HTML rendering read for the first 60 %. Eq. 1, K = p / u0 with K the stiffness per unit nominal area and p the nominal pressure; u0 is of order the combined rms roughness and Persson's theory gives u0 of about 0.4 h_rms. Eq. 3, p = p0 exp(-u / u0). The introduction says the Greenwood-Williamson model, used earlier to rationalise the same exponential behaviour, rests on hypotheses later found unjustified. The paper's subject, the departure from Eq. 1 at very low load, was not read in detail."
  - type: paper
    title: Greenwood & Williamson (1966), Contact of nominally flat surfaces, Proc. R. Soc. Lond. A 295, 300-319
    url: https://doi.org/10.1098/rspa.1966.0242
    accessed: "2026-11-28"
    notes: Pointer only; not opened. Historical origin of the exponential load-separation result (for exponentially distributed asperity heights). The form and constant in this record are taken from the two opened sources above, not from this paper.
  - type: paper
    title: Mindlin (1949), Compliance of elastic bodies in contact, J. Appl. Mech. 16, 259-268
    url: https://doi.org/10.1115/1.4009973
    accessed: "2026-11-28"
    notes: Pointer only; not opened. The tangential-to-normal ratio is quoted from Akarapu et al., who attribute it to this paper.
  - type: paper
    title: Buj-Corral, Dominguez-Fernandez & Duran-Llucia (2019), Influence of Print Orientation on Surface Roughness in Fused Deposition Modeling (FDM) Processes, Materials 12(23), 3834
    url: https://pmc.ncbi.nlm.nih.gov/articles/PMC6926983/
    accessed: "2026-11-28"
    notes: "PLA on a BCN3D Sigma, 0.25 mm layers, 0.4 mm nozzle. Table 2 mean Rz on inclined walls: 161 um at 50 deg, 187 um at 60 deg, 237 um at 80 deg, 211 um at 85 deg. Covers inclined (stair-stepped) faces only; no flat-face or vertical-wall Ra is tabulated, so it bounds the roughness of a sloped mating face and does not supply the 15 um default. DOI 10.3390/ma12233834."
updated: "2026-11-28"
---

## Overview

Two parts bolted together are not fused. They touch only inside the zone the bolt clamps, and that contact is a spring, not a weld. A finite-element model of a bolted printed assembly (a toolhead core, its ducts, its clamps, the steel rail carriage it bolts to) therefore needs a stiffness for each clamped contact. This record gives one that follows from the clamp load and the surface roughness alone, so a model needs no "bolted seam" factor fitted to machine measurements and no choice between a perfectly rigid and a freely warping mounting face.

## Governing Equations

### 1. Load–Separation Law and Normal Stiffness
Rough elastic surfaces pressed together carry a load that rises exponentially as their mean separation $u$ closes:
$$
F_N = F_0\,\exp\!\left[-\frac{u}{\gamma\,h_{\text{rms}}}\right]
\qquad\Longrightarrow\qquad
k_N = -\frac{dF_N}{du} = \frac{F_N}{\gamma\,h_{\text{rms}}}
$$
(Akarapu et al. Eq. 2; per unit area, $K = p/u_0$ with $u_0 \approx 0.4\,h_{\text{rms}}$, Pastewka et al. Eq. 1). The stiffness is proportional to the load and independent of the nominal contact area and of the elastic modulus. Persson's theory gives $\gamma \approx 0.4$; simulations fit $0.48 \pm 10\,\%$.

For two rough faces the roughnesses add as independent height distributions:
$$
h_{\text{rms}} = \sqrt{h_{\text{rms},a}^2 + h_{\text{rms},b}^2}
$$

### 2. Tangential Stiffness Before Slip (Mindlin)
$$
\frac{k_T}{k_N} = \frac{2\,(1-\nu)}{2-\nu}
$$
$0.824$ at $\nu = 0.30$, $0.780$ at $\nu = 0.36$. Valid while the tangential load is far below $\mu F_N$.

### 3. Clamped Zone (pressure cone)
The clamp load spreads from the bearing face (diameter $d_h$) through the clamped member in a cone of half-angle $\alpha_f = 30^\circ$ (see `references/materials_mechanics/bolted-joint-preload-stiffness`). At an interface a depth $s$ below the bearing face the contact is an annulus of radii
$$
R = \tfrac{1}{2}d_h + s\tan\alpha_f, \qquad r = \tfrac{1}{2}d
$$

### 4. Six-DOF Patch Stiffness (derived)
Spreading $k_N$ and $k_T$ uniformly over the annulus, with $z$ along the bolt:
$$
\mathbf{K}_c = \operatorname{diag}\!\left(k_T,\ k_T,\ k_N,\ k_\theta,\ k_\theta,\ k_\psi\right),
\qquad
k_\theta = k_N\,\frac{R^2 + r^2}{4},
\qquad
k_\psi = k_T\,\frac{R^2 + r^2}{2}
$$
($\int\!x^2\,dA / A = (R^2+r^2)/4$ and $\int\!\rho^2\,dA / A = (R^2+r^2)/2$ for an annulus.)

### 5. Preload
$F_N = T/(K d)$ with nut factor $K = 0.2$ (same record as above). An M3 screw at $0.6\ \text{N·m}$ gives $1000\ \text{N}$.

### 6. Upper Bound on the Roughness of a Printed Side Wall (derived)
Stacked beads with round edges of radius $\rho = h_\ell/2$ ($h_\ell$ the layer height) form a profile of semicircular arcs. Its mean height is $\pi\rho/4$ and mean square $2\rho^2/3$, so
$$
h_{\text{rms}} = \rho\,\sqrt{\tfrac{2}{3} - \tfrac{\pi^2}{16}} = 0.223\,\rho
$$
For $0.2\ \text{mm}$ layers this is $22\ \text{µm}$. Real beads are flattened against the layer below, so the true value is lower.

## Assumptions & Valid Domain

- Linear about the preloaded state: vibration loads on a toolhead are a few newtons against clamp loads of several hundred, so the joint neither opens nor slips. Not valid for crash loads or loose screws.
- The exponential law holds while the real contact area is a small fraction of the nominal area. At very low load the stiffness falls below $F_N/(\gamma h_{\text{rms}})$ (finite-size regime, Pastewka et al.); at pressures near the polymer's yield the asperities flatten and the contact stiffens.
- $h_{\text{rms}}$ of a real printed face is not well documented. `printsim` uses $15\ \text{µm}$ for a printed face and $1.6\ \text{µm}$ for a ground or turned metal face as stated inputs. The only opened measurement (Buj-Corral et al.) covers inclined, stair-stepped walls, which are much rougher. Because the printed bodies and the gantry are softer than the contacts, the sensitivity is low: see the worked example.
- Preload from torque carries the usual $\pm 25\text{–}35\,\%$ scatter, and preload in printed plastic relaxes with creep and heat-soak cycles; both scale $k_N$ directly.
- Uniform spreading over the annulus ignores the real pressure peak under the head, which makes $k_\theta$ a mild overestimate.
- The Mindlin ratio is a continuum, isotropic result. The interlayer-weak printed skin is transversely isotropic, which is not accounted for in the ratio.

## Simulation Notes (`printsim` / `kalico`)

- `printsim.fea.bolted_joint.contact_patch_stiffness` implements section 4 with $\gamma = 0.4$ (`ROUGH_CONTACT_GAMMA`); `printsim.cad_assets.explicit_assembly` places one such spring at every interface a CAD screw passes through, tied to the mesh nodes that actually lie on the mating surface (weighted by the surface area each node carries), plus a steel Euler–Bernoulli beam for the screw shank. Metal mating parts (rail carriage, hotend) are rigid bodies.
- Together with a per-element print structure (solid skin from the wall and top/bottom counts, open-cell infill at $E^*/E_s = \bar\rho^2$ from `references/materials_mechanics/fff-orthotropic-laminate-infill`), this replaces the lumped knockdown factors (0.55 one-piece, 0.58 bolted seam) and the rigid-versus-warping port patch choice for the `dreadnaught_cpap` and `archetype_cpap` toolhead assets.
- Measurements are a held-out check only. With every input at its default, the model puts a printed Dreadnaught (Chube, Sherpa) at 0.84 (X) and 0.90 (Y) of the Monolith SLM toolhead's shaper frequency on the same simulated machine; the one same-machine measurement gives 0.85 and 0.90.

## Worked Example

M3 screw, $T = 0.6\ \text{N·m}$, $K = 0.2$: $F_N = 0.6/(0.2\times0.003) = 1000\ \text{N}$. Head bearing diameter $5.5\ \text{mm}$, interface $s = 4\ \text{mm}$ below it: $R = 2.75 + 4\tan30^\circ = 5.06\ \text{mm}$, $r = 1.5\ \text{mm}$.

- **Printed on printed** ($15$ and $15\ \text{µm}$): $h_{\text{rms}} = 21.2\ \text{µm}$, $k_N = 1000/(0.4\times21.2\times10^{-6}) = 1.18\times10^{8}\ \text{N/m}$ ($118\ \text{N/µm}$). With $\nu = 0.36$: $k_T = 0.780\,k_N = 9.2\times10^{7}\ \text{N/m}$, $k_\theta = 1.18\times10^{8}\times(5.06^2+1.5^2)\times10^{-6}/4 = 821\ \text{N·m/rad}$, $k_\psi = 1281\ \text{N·m/rad}$.
- **Printed on metal** ($15$ and $1.6\ \text{µm}$): $h_{\text{rms}} = 15.1\ \text{µm}$, $k_N = 1.66\times10^{8}\ \text{N/m}$, $k_T = 1.29\times10^{8}\ \text{N/m}$, $k_\theta = 1154\ \text{N·m/rad}$.
- **Screw shank for comparison** (steel, $20\ \text{mm}$ free length, $3\ \text{mm}$ diameter): axial $EA/L = 7.1\times10^{7}\ \text{N/m}$, lateral $12EI/L^3 = 1.2\times10^{6}\ \text{N/m}$. The contact carries nearly all the shear; the shank matters for joint opening and rocking.
- **Sensitivity in a real assembly** (Dreadnaught CPAP, four M3 to the carriage, four to the hotend): changing the contact stiffness by $2.5\times$ (the difference between $\gamma = 1$ and $\gamma = 0.4$, or equivalently $15$ versus $6\ \text{µm}$ roughness) moves the toolhead's port stiffness by $+16$ to $+30\,\%$ and a simulated machine's shaper frequency by about $1\,\%$.
