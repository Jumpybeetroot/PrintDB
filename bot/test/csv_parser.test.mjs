import assert from "node:assert/strict";
import test from "node:test";
import { computeSmoothingAndMaxAccel, getShaperImpulses, parseKlipperResonanceCsv } from "../src/csv_parser.mjs";

/**
 * Generate a synthetic single-mode Klipper resonances_*.csv around f0 with damping zeta,
 * matching the worked example in data/references/dynamics/klipper-resonance-measurement-shaper-autotune.md.
 */
function makeSyntheticKlipperCsv(f0Hz, zeta = 0.1) {
  const rows = ["freq,psd_x,psd_y,psd_z,psd_xyz"];
  for (let f = 0; f <= 200; f += 1.5625) {
    const r = f / f0Hz;
    const denom = Math.pow(1 - r * r, 2) + Math.pow(2 * zeta * r, 2);
    const transmissibilitySq = (1 + Math.pow(2 * zeta * r, 2)) / denom;
    // Sweep excitation scales PSD by f^2
    const psd = f * f * transmissibilitySq * 100;
    rows.push(`${f.toFixed(4)},${psd.toExponential(4)},0.0,0.0,${psd.toExponential(4)}`);
  }
  return rows.join("\n");
}

test("MZV at 50 Hz matches PrintDB worked example (smoothing ~0.0815 mm, max_accel 7400)", () => {
  const { A, t } = getShaperImpulses("mzv", 50.0, 0.1);
  const { smoothing, maxAccel } = computeSmoothingAndMaxAccel(A, t);
  assert.ok(Math.abs(smoothing - 0.0815) < 0.001, `Expected ~0.0815, got ${smoothing}`);
  assert.equal(maxAccel, 7400);
});

test("parses synthetic 50 Hz Klipper CSV and recommends MZV @ ~50 Hz", () => {
  const csv = makeSyntheticKlipperCsv(50.0, 0.1);
  const res = parseKlipperResonanceCsv(csv);
  assert.equal(res.ok, true);
  assert.ok(Math.abs(res.peakHz - 50.0) <= 1.6, `Peak ${res.peakHz} Hz not near 50 Hz`);
  assert.equal(res.recommended.name, "mzv");
  assert.ok(Math.abs(res.recommended.freqHz - 50.0) <= 2.0);
  assert.ok(res.recommended.maxAccel >= 6800 && res.recommended.maxAccel <= 8000);
});

test("rejects malformed or non-Klipper CSV with helpful error", () => {
  const res = parseKlipperResonanceCsv("hello,world\n1,2\n3,4");
  assert.equal(res.ok, false);
  assert.match(res.error, /fewer than 10|Missing `freq`/i);
});
