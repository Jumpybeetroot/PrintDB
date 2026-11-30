/**
 * Klipper / Kalico ADXL345 resonances_*.csv parser & SHAPER_CALIBRATE estimator.
 *
 * Implements the exact equations documented in PrintDB:
 *   data/references/dynamics/klipper-resonance-measurement-shaper-autotune.md
 *
 * Zero external dependencies — runs in <5ms on Cloudflare Workers & Node 22.
 */

const TEST_DAMPING_RATIOS = [0.075, 0.1, 0.15];
const DEFAULT_DAMPING_RATIO = 0.1;
const SHAPER_VIBRATION_REDUCTION = 20.0;
const TARGET_SMOOTHING_MM = 0.12;
const REF_ACCEL_MM_S2 = 5000.0;
const DEFAULT_SCV_MM_S = 5.0;
const MAX_PSD_FREQ_HZ = 200.0;
const MAX_SHAPER_FREQ_HZ = 150.0;

/**
 * Standard Klipper input shaper impulse definitions (A, t) at frequency f (Hz)
 * and damping ratio zeta (default 0.1).
 */
export function getShaperImpulses(type, freqHz, zeta = DEFAULT_DAMPING_RATIO) {
  const df = Math.sqrt(1.0 - zeta * zeta);
  const K = Math.exp((-zeta * Math.PI) / df);
  const tD = 1.0 / (freqHz * df);

  switch (type) {
    case "zv": {
      return {
        A: [1.0, K],
        t: [0.0, 0.5 * tD],
      };
    }
    case "mzv": {
      const kMzv = Math.exp((-0.75 * zeta * Math.PI) / df);
      const a1 = 1.0 - 1.0 / Math.SQRT2;
      const a2 = (Math.SQRT2 - 1.0) * kMzv;
      const a3 = a1 * kMzv * kMzv;
      return {
        A: [a1, a2, a3],
        t: [0.0, 0.375 * tD, 0.75 * tD],
      };
    }
    case "ei": {
      const vTol = 0.05;
      const a1 = 0.25 * (1.0 + vTol);
      const a2 = 0.5 * (1.0 - vTol) * K;
      const a3 = a1 * K * K;
      return {
        A: [a1, a2, a3],
        t: [0.0, 0.5 * tD, tD],
      };
    }
    case "2hump_ei": {
      const vTol = 0.05;
      const V2 = vTol * vTol;
      const X = Math.pow(V2 * (Math.sqrt(1.0 - V2) + 1.0), 1.0 / 3.0);
      const a1 = (3.0 * X * X + 2.0 * X + 3.0 * V2) / (16.0 * X);
      const a2 = (0.5 - a1) * K;
      const a3 = a2 * K;
      const a4 = a1 * K * K * K;
      return {
        A: [a1, a2, a3, a4],
        t: [0.0, 0.5 * tD, tD, 1.5 * tD],
      };
    }
    case "3hump_ei": {
      const vTol = 0.05;
      const K2 = K * K;
      const a1 = 0.0625 * (1.0 + 3.0 * vTol + 2.0 * Math.sqrt(2.0 * (vTol + 1.0) * vTol));
      const a2 = 0.25 * (1.0 - vTol) * K;
      const a3 = (0.5 * (1.0 + vTol) - 2.0 * a1) * K2;
      const a4 = a2 * K2;
      const a5 = a1 * K2 * K2;
      return {
        A: [a1, a2, a3, a4, a5],
        t: [0.0, 0.5 * tD, tD, 1.5 * tD, 2.0 * tD],
      };
    }
    default:
      throw new Error(`Unknown shaper type: ${type}`);
  }
}

const SHAPER_SPECS = [
  { name: "zv", label: "ZV", minFreq: 21.0 },
  { name: "mzv", label: "MZV", minFreq: 23.0 },
  { name: "ei", label: "EI", minFreq: 29.0 },
  { name: "2hump_ei", label: "2HUMP_EI", minFreq: 39.0 },
  { name: "3hump_ei", label: "3HUMP_EI", minFreq: 48.0 },
];

/**
 * Klipper smoothing metric and closed-form suggested max_accel (TARGET_SMOOTHING = 0.12 mm).
 */
export function computeSmoothingAndMaxAccel(A, t, scv = DEFAULT_SCV_MM_S) {
  let D = 0.0;
  let sumAt = 0.0;
  for (let i = 0; i < A.length; i++) {
    D += A[i];
    sumAt += A[i] * t[i];
  }
  const ts = sumAt / D;

  let sigmaT2 = 0.0;
  let m1 = 0.0;
  let m2 = 0.0;
  for (let i = 0; i < A.length; i++) {
    const dt = t[i] - ts;
    sigmaT2 += A[i] * dt * dt;
    if (dt >= 0) {
      m1 += A[i] * dt;
      m2 += A[i] * dt * dt;
    }
  }
  sigmaT2 /= D;
  m1 /= D;
  m2 /= D;

  const o180 = 0.5 * REF_ACCEL_MM_S2 * sigmaT2;
  const o90 = Math.SQRT2 * (scv * m1 + 0.5 * REF_ACCEL_MM_S2 * m2);
  const smoothing = Math.max(o90, o180);

  const a180 = sigmaT2 > 0 ? (2.0 * TARGET_SMOOTHING_MM) / sigmaT2 : 0;
  const a90 =
    m2 > 0
      ? (2.0 * (TARGET_SMOOTHING_MM / Math.SQRT2 - scv * m1)) / m2
      : a180;
  const rawAccel = Math.max(0, Math.min(a180, a90));
  const maxAccel = Math.floor((rawAccel + 50.0) / 100.0) * 100;

  return { smoothing, maxAccel };
}

/**
 * Estimate remaining vibrations v_r across TEST_DAMPING_RATIOS = [0.075, 0.1, 0.15].
 */
function estimateRemainingVibrations(A, t, freqs, normPsd, threshold, denom) {
  let D = 0.0;
  for (let i = 0; i < A.length; i++) D += A[i];
  const tLast = t[t.length - 1];

  let worstVr = 0.0;
  for (let d = 0; d < TEST_DAMPING_RATIOS.length; d++) {
    const zeta = TEST_DAMPING_RATIOS[d];
    const df = Math.sqrt(1.0 - zeta * zeta);
    let num = 0.0;
    for (let k = 0; k < freqs.length; k++) {
      const p = normPsd[k];
      if (p <= threshold) continue;
      const omega = 2.0 * Math.PI * freqs[k];
      const omegaD = omega * df;
      let sSum = 0.0;
      let cSum = 0.0;
      for (let i = 0; i < A.length; i++) {
        const w = A[i] * Math.exp(-zeta * omega * (tLast - t[i]));
        const ang = omegaD * t[i];
        sSum += w * Math.sin(ang);
        cSum += w * Math.cos(ang);
      }
      const V = Math.hypot(sSum, cSum) / D;
      const rem = V * p - threshold;
      if (rem > 0) num += rem;
    }
    const vr = denom > 0 ? num / denom : 0.0;
    if (vr > worstVr) worstVr = vr;
  }
  return worstVr;
}

function evaluateCandidate(spec, freqHz, freqs, normPsd, threshold, denom) {
  const { A, t } = getShaperImpulses(spec.name, freqHz);
  const vr = estimateRemainingVibrations(A, t, freqs, normPsd, threshold, denom);
  const { smoothing, maxAccel } = computeSmoothingAndMaxAccel(A, t);
  const score = smoothing * (Math.pow(vr, 1.5) + 0.2 * vr + 0.01);
  return {
    name: spec.name,
    label: spec.label,
    freqHz: Math.round(freqHz * 10) / 10,
    vibrPct: Math.round(vr * 1000) / 10,
    vr,
    smoothing: Math.round(smoothing * 1000) / 1000,
    maxAccel,
    score,
  };
}

function fitShaperType(spec, freqs, normPsd, threshold, denom) {
  // Coarse 1.0 Hz scan from MAX_SHAPER_FREQ_HZ down to minFreq
  const coarse = [];
  for (let f = MAX_SHAPER_FREQ_HZ; f >= spec.minFreq - 1e-6; f -= 1.0) {
    coarse.push(evaluateCandidate(spec, f, freqs, normPsd, threshold, denom));
  }
  coarse.sort((a, b) => a.score - b.score);
  const topCenters = coarse.slice(0, 4).map((c) => c.freqHz);

  // Fine 0.2 Hz scan around top centers
  const tested = new Map();
  for (const c of coarse) tested.set(c.freqHz.toFixed(1), c);
  for (const center of topCenters) {
    const lo = Math.max(spec.minFreq, center - 2.0);
    const hi = Math.min(MAX_SHAPER_FREQ_HZ, center + 2.0);
    for (let f = hi; f >= lo - 1e-6; f -= 0.2) {
      const key = (Math.round(f * 10) / 10).toFixed(1);
      if (!tested.has(key)) {
        tested.set(key, evaluateCandidate(spec, Number(key), freqs, normPsd, threshold, denom));
      }
    }
  }

  const all = Array.from(tested.values());
  let bestVr = Infinity;
  for (const c of all) {
    if (c.vr < bestVr) bestVr = c.vr;
  }

  // Klipper selection within type: lowest score among candidates with vr < 1.1 * bestVr + 0.0005
  let best = null;
  const vrLimit = 1.1 * bestVr + 0.0005;
  for (const c of all) {
    if (c.vr <= vrLimit) {
      if (!best || c.score < best.score) best = c;
    }
  }
  return best || coarse[0];
}

/**
 * Parse a Klipper resonances_x.csv / resonances_y.csv string and compute
 * primary peak frequency + recommended input shaper.
 *
 * @param {string} csvText
 * @returns {{
 *   ok: boolean,
 *   error?: string,
 *   sampleCount?: number,
 *   freqRangeHz?: [number, number],
 *   peakHz?: number,
 *   secondaryPeakHz?: number | null,
 *   recommended?: object,
 *   shapers?: object[]
 * }}
 */
export function parseKlipperResonanceCsv(csvText) {
  if (!csvText || typeof csvText !== "string") {
    return { ok: false, error: "Empty or unreadable CSV file." };
  }

  const lines = csvText
    .replace(/\r\n/g, "\n")
    .split("\n")
    .map((l) => l.trim())
    .filter((l) => l.length > 0 && !l.startsWith("#"));

  if (lines.length < 10) {
    return {
      ok: false,
      error: "CSV has fewer than 10 data rows — please upload a full Klipper resonances_*.csv file.",
    };
  }

  const header = lines[0].split(",").map((h) => h.trim().toLowerCase());
  const freqIdx = header.indexOf("freq");
  if (freqIdx === -1) {
    return {
      ok: false,
      error: "Missing `freq` column — expected a Klipper `resonances_x.csv` or `resonances_y.csv` file.",
    };
  }

  // Prefer psd_xyz; fallback to summing psd_x/y/z
  const xyzIdx = header.indexOf("psd_xyz");
  const xIdx = header.indexOf("psd_x");
  const yIdx = header.indexOf("psd_y");
  const zIdx = header.indexOf("psd_z");
  if (xyzIdx === -1 && xIdx === -1 && yIdx === -1 && zIdx === -1) {
    return {
      ok: false,
      error: "Missing PSD columns (`psd_xyz` or `psd_x`/`psd_y`/`psd_z`).",
    };
  }

  const freqs = [];
  const rawPsd = [];
  for (let i = 1; i < lines.length; i++) {
    const cols = lines[i].split(",");
    const f = Number(cols[freqIdx]);
    if (!Number.isFinite(f) || f < 0 || f > MAX_PSD_FREQ_HZ) continue;

    let p = 0;
    if (xyzIdx !== -1) {
      p = Number(cols[xyzIdx]);
    } else {
      const px = xIdx !== -1 ? Number(cols[xIdx]) || 0 : 0;
      const py = yIdx !== -1 ? Number(cols[yIdx]) || 0 : 0;
      const pz = zIdx !== -1 ? Number(cols[zIdx]) || 0 : 0;
      p = px + py + pz;
    }
    if (!Number.isFinite(p) || p < 0) continue;

    freqs.push(f);
    rawPsd.push(p);
  }

  if (freqs.length < 10) {
    return {
      ok: false,
      error: "Could not find enough valid numeric frequency/PSD rows (0–200 Hz).",
    };
  }

  // Klipper frequency normalization (step 3)
  const normPsd = new Array(freqs.length);
  let maxNorm = 0;
  let peakIdx = 0;
  for (let i = 0; i < freqs.length; i++) {
    const f = freqs[i];
    let n = rawPsd[i] / (f + 0.1);
    if (f < 10.0) {
      const r = 10.0 / (f + 0.1);
      n *= Math.exp(1.0 - r * r);
    }
    normPsd[i] = n;
    if (f >= 10.0 && n > maxNorm) {
      maxNorm = n;
      peakIdx = i;
    }
  }

  if (maxNorm <= 0) {
    return { ok: false, error: "PSD signal is zero across 10–200 Hz." };
  }

  const peakHz = Math.round(freqs[peakIdx] * 10) / 10;

  // Detect notable secondary peak (>35% of primary, >=10 Hz away)
  let secondaryPeakHz = null;
  let maxSecondary = 0;
  for (let i = 1; i < freqs.length - 1; i++) {
    const f = freqs[i];
    if (f < 15.0 || Math.abs(f - peakHz) < 10.0) continue;
    const n = normPsd[i];
    if (n > normPsd[i - 1] && n >= normPsd[i + 1] && n > 0.35 * maxNorm && n > maxSecondary) {
      maxSecondary = n;
      secondaryPeakHz = Math.round(f * 10) / 10;
    }
  }

  const threshold = maxNorm / SHAPER_VIBRATION_REDUCTION;
  let denom = 0;
  for (let i = 0; i < normPsd.length; i++) {
    const rem = normPsd[i] - threshold;
    if (rem > 0) denom += rem;
  }

  // Fit all 5 Klipper shapers
  const shapers = SHAPER_SPECS.map((spec) =>
    fitShaperType(spec, freqs, normPsd, threshold, denom)
  );

  // Klipper cross-type selection rule (step 6)
  let recommended = shapers[0];
  for (let i = 1; i < shapers.length; i++) {
    const cand = shapers[i];
    if (
      1.2 * cand.score < recommended.score ||
      (1.05 * cand.score < recommended.score && 1.1 * cand.smoothing < recommended.smoothing)
    ) {
      recommended = cand;
    }
  }
  // Klipper master ZV demotion if another shaper has >10% lower remaining vibration
  if (recommended.name === "zv") {
    for (let i = 1; i < shapers.length; i++) {
      if (shapers[i].vr < recommended.vr - 0.1) {
        recommended = shapers[i];
        break;
      }
    }
  }

  return {
    ok: true,
    sampleCount: freqs.length,
    freqRangeHz: [Math.round(freqs[0] * 10) / 10, Math.round(freqs[freqs.length - 1] * 10) / 10],
    peakHz,
    secondaryPeakHz,
    recommended,
    shapers,
  };
}
