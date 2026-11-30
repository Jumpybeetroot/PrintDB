/**
 * Discord Interactions constants, Web Crypto Ed25519 signature verification,
 * and UI builders (Embeds, Buttons, Modals).
 */

export const InteractionType = {
  PING: 1,
  APPLICATION_COMMAND: 2,
  MESSAGE_COMPONENT: 3,
  APPLICATION_COMMAND_AUTOCOMPLETE: 4,
  MODAL_SUBMIT: 5,
};

export const InteractionResponseType = {
  PONG: 1,
  CHANNEL_MESSAGE_WITH_SOURCE: 4,
  DEFERRED_CHANNEL_MESSAGE_WITH_SOURCE: 5,
  DEFERRED_UPDATE_MESSAGE: 6,
  UPDATE_MESSAGE: 7,
  APPLICATION_COMMAND_AUTOCOMPLETE_RESULT: 8,
  MODAL: 9,
};

export const MessageFlags = {
  EPHEMERAL: 1 << 6,
};

export const ComponentType = {
  ACTION_ROW: 1,
  BUTTON: 2,
  TEXT_INPUT: 4,
};

export const ButtonStyle = {
  PRIMARY: 1,
  SECONDARY: 2,
  SUCCESS: 3,
  DANGER: 4,
  LINK: 5,
};

export const TextInputStyle = {
  SHORT: 1,
  PARAGRAPH: 2,
};

function hexToUint8Array(hex) {
  if (!hex || hex.length % 2 !== 0) return new Uint8Array(0);
  const bytes = new Uint8Array(hex.length / 2);
  for (let i = 0; i < bytes.length; i++) {
    bytes[i] = parseInt(hex.slice(i * 2, i * 2 + 2), 16);
  }
  return bytes;
}

/**
 * Verify Discord Ed25519 interaction request signature using Web Crypto API.
 */
export async function verifyDiscordSignature(rawBody, signatureHex, timestamp, publicKeyHex) {
  if (!signatureHex || !timestamp || !publicKeyHex) return false;
  try {
    const keyBytes = hexToUint8Array(publicKeyHex);
    const sigBytes = hexToUint8Array(signatureHex);
    if (keyBytes.length !== 32 || sigBytes.length !== 64) return false;

    const cryptoKey = await crypto.subtle.importKey(
      "raw",
      keyBytes,
      { name: "Ed25519" },
      false,
      ["verify"]
    );
    const message = new TextEncoder().encode(timestamp + rawBody);
    return await crypto.subtle.verify("Ed25519", cryptoKey, sigBytes, message);
  } catch {
    return false;
  }
}

function fmtDelta(curr, prev, unit, decimals = 1) {
  if (curr == null || prev == null) return "";
  const diff = curr - prev;
  const sign = diff >= 0 ? "+" : "";
  const pct = prev > 0 ? ` (${sign}${((diff / prev) * 100).toFixed(1)}%)` : "";
  return ` [${sign}${diff.toFixed(decimals)} ${unit}${pct}]`;
}

/**
 * Encode compact baseline fingerprint for stateless follow-up comparisons.
 * Format: "<xHz>/<yHz>/<massG>" where missing values are "-".
 */
export function encodeBaselineRef({ xPeakHz, yPeakHz, toolheadMassG }) {
  const x = xPeakHz != null ? Number(xPeakHz).toFixed(1) : "-";
  const y = yPeakHz != null ? Number(yPeakHz).toFixed(1) : "-";
  const m = toolheadMassG != null ? Math.round(Number(toolheadMassG)) : "-";
  return `${x}/${y}/${m}`;
}

/**
 * Parse a baseline_ref string ("62.4/48.2/380" or "62.4/48.2/-").
 */
export function parseBaselineRef(ref) {
  if (!ref || typeof ref !== "string") return null;
  const cleaned = ref.trim().replace(/^baseline[:\s]*/i, "");
  const parts = cleaned.split("/").map((p) => p.trim());
  if (parts.length < 2) return null;
  const parseNum = (s) => {
    if (!s || s === "-") return null;
    const n = Number(s);
    return Number.isFinite(n) && n > 0 ? n : null;
  };
  const xPeakHz = parseNum(parts[0]);
  const yPeakHz = parseNum(parts[1]);
  const toolheadMassG = parts.length >= 3 ? parseNum(parts[2]) : null;
  if (xPeakHz == null && yPeakHz == null && toolheadMassG == null) return null;
  return { xPeakHz, yPeakHz, toolheadMassG };
}

/**
 * Build a clean Discord Embed for a build-log / shaper snapshot.
 */
export function buildResultEmbed(data, { isPreview = false, shared = false, issueUrl = null } = {}) {
  const baseline = data.baseline || null;
  const titlePrefix = isPreview ? "Preview — " : "";
  const compareTag = baseline ? " (Follow-Up Delta)" : "";

  const fields = [
    {
      name: "Change Type",
      value: data.changeTypeLabel || data.changeType || "Other",
      inline: true,
    },
  ];

  if (data.toolheadMassG != null) {
    const delta = baseline?.toolheadMassG != null
      ? fmtDelta(data.toolheadMassG, baseline.toolheadMassG, "g", 0)
      : "";
    fields.push({
      name: "Toolhead Mass",
      value: `\`${Math.round(data.toolheadMassG)} g\`${delta}`,
      inline: true,
    });
  }

  if (data.beltTensionHz != null) {
    fields.push({
      name: "Belt Tension",
      value: `\`${data.beltTensionHz} Hz\``,
      inline: true,
    });
  }

  fields.push({
    name: "What Changed",
    value: data.change || "—",
    inline: false,
  });

  if (data.xResult) {
    const xr = data.xResult;
    const delta = baseline?.xPeakHz != null
      ? fmtDelta(xr.peakHz, baseline.xPeakHz, "Hz", 1)
      : "";
    const shaperLine = xr.recommended
      ? `\nShaper: \`${xr.recommended.label} @ ${xr.recommended.freqHz} Hz\` · Max Accel: \`${xr.recommended.maxAccel.toLocaleString("en-US")} mm/s²\` · Vibr: \`${xr.recommended.vibrPct}%\``
      : "";
    const secLine = xr.secondaryPeakHz ? `\nSecondary Peak: \`${xr.secondaryPeakHz} Hz\`` : "";
    fields.push({
      name: "X-Axis Resonance",
      value: `Peak: \`${xr.peakHz} Hz\`${delta}${shaperLine}${secLine}`,
      inline: false,
    });
  }

  if (data.yResult) {
    const yr = data.yResult;
    const delta = baseline?.yPeakHz != null
      ? fmtDelta(yr.peakHz, baseline.yPeakHz, "Hz", 1)
      : "";
    const shaperLine = yr.recommended
      ? `\nShaper: \`${yr.recommended.label} @ ${yr.recommended.freqHz} Hz\` · Max Accel: \`${yr.recommended.maxAccel.toLocaleString("en-US")} mm/s²\` · Vibr: \`${yr.recommended.vibrPct}%\``
      : "";
    const secLine = yr.secondaryPeakHz ? `\nSecondary Peak: \`${yr.secondaryPeakHz} Hz\`` : "";
    fields.push({
      name: "Y-Axis Resonance",
      value: `Peak: \`${yr.peakHz} Hz\`${delta}${shaperLine}${secLine}`,
      inline: false,
    });
  }

  if (data.notes) {
    fields.push({
      name: "Notes",
      value: data.notes.slice(0, 1000),
      inline: false,
    });
  }

  if (isPreview && data.warnings?.length) {
    fields.push({
      name: "Sanity Checks",
      value: data.warnings.map((w) => `• ${w}`).join("\n"),
      inline: false,
    });
  }

  if (!isPreview) {
    const shareStatus = shared
      ? issueUrl
        ? `Yes — [PrintDB Submission](${issueUrl}) (CC0, anonymized)`
        : "Yes (CC0, anonymized)"
      : "No (Discord only)";
    fields.push({
      name: "Shared to PrintDB",
      value: shareStatus,
      inline: false,
    });
  }

  const ref = encodeBaselineRef({
    xPeakHz: data.xResult?.peakHz ?? null,
    yPeakHz: data.yResult?.peakHz ?? null,
    toolheadMassG: data.toolheadMassG ?? null,
  });

  return {
    title: `${titlePrefix}${data.printer}${compareTag}`,
    color: isPreview ? 0xf59e0b : shared ? 0x16a34a : 0x0a78bd,
    fields,
    footer: {
      text: isPreview
        ? `Private preview · Nothing posted or shared yet · Ref: ${ref}`
        : `PrintDB Build Log · Baseline Ref: ${ref}`,
    },
    timestamp: new Date().toISOString(),
  };
}

export function buildPreviewComponents() {
  return [
    {
      type: ComponentType.ACTION_ROW,
      components: [
        {
          type: ComponentType.BUTTON,
          style: ButtonStyle.PRIMARY,
          label: "Post to Thread",
          custom_id: "btn:post_only",
        },
        {
          type: ComponentType.BUTTON,
          style: ButtonStyle.SUCCESS,
          label: "Post + Share to PrintDB (CC0)",
          custom_id: "btn:post_and_share",
        },
        {
          type: ComponentType.BUTTON,
          style: ButtonStyle.SECONDARY,
          label: "Cancel",
          custom_id: "btn:cancel",
        },
      ],
    },
  ];
}

export function buildPublicCardComponents(baselineRef, printer) {
  // Keep custom_id safely under Discord's 100-char limit
  const safePrinter = (printer || "Printer").slice(0, 45).replace(/:/g, " ");
  return [
    {
      type: ComponentType.ACTION_ROW,
      components: [
        {
          type: ComponentType.BUTTON,
          style: ButtonStyle.SECONDARY,
          label: "Log Follow-Up Mod",
          custom_id: `btn:followup:${baselineRef}:${safePrinter}`,
        },
      ],
    },
  ];
}

export function buildFollowUpModal(baselineRef, printer) {
  const safePrinter = (printer || "Printer").slice(0, 45).replace(/:/g, " ");
  return {
    title: `Follow-Up Mod (${safePrinter.slice(0, 25)})`,
    custom_id: `modal:followup:${baselineRef}:${safePrinter}`,
    components: [
      {
        type: ComponentType.ACTION_ROW,
        components: [
          {
            type: ComponentType.TEXT_INPUT,
            custom_id: "change",
            label: "What did you change?",
            style: TextInputStyle.SHORT,
            required: true,
            placeholder: "e.g., Swapped to carbon carriage + lighter extruder",
            max_length: 250,
          },
        ],
      },
      {
        type: ComponentType.ACTION_ROW,
        components: [
          {
            type: ComponentType.TEXT_INPUT,
            custom_id: "x_peak_hz",
            label: "New X Peak Hz (or leave blank)",
            style: TextInputStyle.SHORT,
            required: false,
            placeholder: "e.g., 70.8 (tip: use /log-result with baseline_ref for CSVs)",
            max_length: 16,
          },
        ],
      },
      {
        type: ComponentType.ACTION_ROW,
        components: [
          {
            type: ComponentType.TEXT_INPUT,
            custom_id: "y_peak_hz",
            label: "New Y Peak Hz (or leave blank)",
            style: TextInputStyle.SHORT,
            required: false,
            placeholder: "e.g., 52.6",
            max_length: 16,
          },
        ],
      },
      {
        type: ComponentType.ACTION_ROW,
        components: [
          {
            type: ComponentType.TEXT_INPUT,
            custom_id: "toolhead_mass_g",
            label: "New Toolhead Mass in grams (optional)",
            style: TextInputStyle.SHORT,
            required: false,
            placeholder: "e.g., 295",
            max_length: 16,
          },
        ],
      },
      {
        type: ComponentType.ACTION_ROW,
        components: [
          {
            type: ComponentType.TEXT_INPUT,
            custom_id: "notes",
            label: "Notes (belt tension, observations, etc.)",
            style: TextInputStyle.PARAGRAPH,
            required: false,
            placeholder: "Optional details about test conditions or results",
            max_length: 500,
          },
        ],
      },
    ],
  };
}
