/**
 * Autocomplete catalog and fixed choice lists for /log-result.
 * Kept lightweight for 0ms edge latency in Cloudflare Workers.
 */

export const CHANGE_TYPES = [
  { name: "Baseline (initial measurement)", value: "baseline" },
  { name: "Toolhead / Extruder / Hotend", value: "toolhead" },
  { name: "Belts / Pulleys / Tension", value: "belts" },
  { name: "Gantry / Linear Rails / Joints", value: "gantry" },
  { name: "Motors / Drivers / Voltage", value: "motors" },
  { name: "Frame / Enclosure / Feet", value: "frame" },
  { name: "Other Mod / Tuning", value: "other" },
];

export const CHANGE_TYPE_LABELS = Object.fromEntries(
  CHANGE_TYPES.map((c) => [c.value, c.name])
);

export const PRINTER_CATALOG = [
  "Monolith 250 AWD",
  "Monolith 300 AWD",
  "Monolith 350 AWD",
  "Monolith 250 2WD",
  "Monolith 300 2WD",
  "Monolith 350 2WD",
  "Monolith M0",
  "Voron 2.4 250",
  "Voron 2.4 300",
  "Voron 2.4 350",
  "Voron Trident 250",
  "Voron Trident 300",
  "Voron Trident 350",
  "Voron 0.2",
  "VzBoT 235 AWD",
  "VzBoT 330 AWD",
  "VzBoT 235 2WD",
  "VzBoT 330 2WD",
  "Annex K3",
  "Annex K2",
  "RatRig V-Core 4 300",
  "RatRig V-Core 4 400",
  "RatRig V-Core 4 500",
  "RatRig V-Core 3.1 300",
  "RatRig V-Core 3.1 400",
  "DoomCube 300",
  "DoomCube 350",
  "HevORT",
  "LH Stinger",
  "Rook 2020",
  "Custom CoreXY",
  "Custom AWD CoreXY",
  "Custom Cross-Gantry",
  "Custom Cartesian",
  "Custom Delta",
];

/**
 * Filter printer suggestions for Discord autocomplete (max 25 choices).
 * Always includes the user's custom typed value if it doesn't match exactly.
 */
export function autocompletePrinters(query) {
  const q = (query || "").trim().toLowerCase();
  const matches = q
    ? PRINTER_CATALOG.filter((p) => p.toLowerCase().includes(q))
    : PRINTER_CATALOG;

  const choices = matches.slice(0, 24).map((p) => ({ name: p, value: p }));
  const trimmed = (query || "").trim();
  if (
    trimmed.length >= 2 &&
    !choices.some((c) => c.value.toLowerCase() === q)
  ) {
    choices.unshift({ name: trimmed.slice(0, 100), value: trimmed.slice(0, 100) });
  }
  return choices.slice(0, 25);
}
