/**
 * Discord Interaction handlers for PrintDB's opt-in /log-result bot.
 * 100% stateless — preview embeds carry the formatted snapshot across button clicks.
 */

import { CHANGE_TYPE_LABELS, autocompletePrinters } from "./catalog.mjs";
import { parseKlipperResonanceCsv } from "./csv_parser.mjs";
import {
  InteractionResponseType,
  InteractionType,
  MessageFlags,
  buildFollowUpModal,
  buildPreviewComponents,
  buildPublicCardComponents,
  buildResultEmbed,
  encodeBaselineRef,
  parseBaselineRef,
} from "./discord.mjs";
import { submitToPrintDB } from "./github.mjs";

const MAX_CSV_BYTES = 2 * 1024 * 1024; // 2 MB safety cap

function getOption(options, name) {
  return options?.find((o) => o.name === name)?.value;
}

function getModalValue(components, customId) {
  for (const row of components || []) {
    for (const comp of row.components || []) {
      if (comp.custom_id === customId) return (comp.value || "").trim();
    }
  }
  return "";
}

async function fetchAndParseAttachment(attachment, axisLabel, fetchImpl) {
  if (!attachment) return { result: null, error: null };
  if (attachment.size > MAX_CSV_BYTES) {
    return {
      result: null,
      error: `${axisLabel} attachment is over 2 MB — please upload a standard Klipper resonances_*.csv file.`,
    };
  }
  try {
    const resp = await fetchImpl(attachment.url);
    if (!resp.ok) {
      return { result: null, error: `Could not download ${axisLabel} CSV (HTTP ${resp.status}).` };
    }
    const text = await resp.text();
    const parsed = parseKlipperResonanceCsv(text);
    if (!parsed.ok) {
      return { result: null, error: `${axisLabel} CSV error: ${parsed.error}` };
    }
    return { result: parsed, error: null };
  } catch (err) {
    return { result: null, error: `Failed reading ${axisLabel} CSV: ${err?.message || "unknown error"}` };
  }
}

function collectSanityWarnings({ toolheadMassG, beltTensionHz, xResult, yResult }) {
  const warnings = [];
  if (toolheadMassG != null && toolheadMassG > 0 && toolheadMassG < 20) {
    warnings.push(
      `Toolhead mass \`${toolheadMassG} g\` looks very low — did you enter kg instead of grams? (e.g., \`350\` for 350 g)`
    );
  }
  if (toolheadMassG != null && toolheadMassG > 3000) {
    warnings.push(`Toolhead mass \`${toolheadMassG} g\` looks unusually high (>3 kg) — double-check units.`);
  }
  if (beltTensionHz != null && (beltTensionHz < 30 || beltTensionHz > 300)) {
    warnings.push(`Belt tension \`${beltTensionHz} Hz\` is outside the typical 40–220 Hz range.`);
  }
  if (!xResult && !yResult) {
    warnings.push("No ADXL CSVs attached — you can still post a weight/mod note, or re-run with `x_csv` / `y_csv`.");
  }
  return warnings;
}

async function handleLogResultCommand(interaction, env, fetchImpl) {
  const options = interaction.data?.options || [];
  const resolvedAttachments = interaction.data?.resolved?.attachments || {};

  const printer = String(getOption(options, "printer") || "").trim();
  const changeType = String(getOption(options, "change_type") || "other");
  const change = String(getOption(options, "change") || "").trim();
  const toolheadMassG = getOption(options, "toolhead_mass_g") ?? null;
  const beltTensionHz = getOption(options, "belt_tension_hz") ?? null;
  const baselineRefRaw = getOption(options, "baseline_ref") ?? null;
  const notes = String(getOption(options, "notes") || "").trim() || null;

  const xAttId = getOption(options, "x_csv");
  const yAttId = getOption(options, "y_csv");
  const xAtt = xAttId ? resolvedAttachments[xAttId] : null;
  const yAtt = yAttId ? resolvedAttachments[yAttId] : null;

  const [xParsed, yParsed] = await Promise.all([
    fetchAndParseAttachment(xAtt, "X-axis", fetchImpl),
    fetchAndParseAttachment(yAtt, "Y-axis", fetchImpl),
  ]);

  const errors = [xParsed.error, yParsed.error].filter(Boolean);
  if (errors.length > 0) {
    return {
      type: InteractionResponseType.CHANNEL_MESSAGE_WITH_SOURCE,
      data: {
        flags: MessageFlags.EPHEMERAL,
        content: `Couldn't parse one of your CSVs:\n${errors.map((e) => `• ${e}`).join("\n")}\n\nNothing was posted — fix the file and re-run \`/log-result\`.`,
      },
    };
  }

  const baseline = parseBaselineRef(baselineRefRaw);
  const warnings = collectSanityWarnings({
    toolheadMassG,
    beltTensionHz,
    xResult: xParsed.result,
    yResult: yParsed.result,
  });
  if (baselineRefRaw && !baseline) {
    warnings.push(
      `Couldn't parse \`baseline_ref\` (\`${baselineRefRaw}\`) — expected format \`62.4/48.2/380\` (copied from a previous card footer).`
    );
  }

  const embed = buildResultEmbed(
    {
      printer,
      changeType,
      changeTypeLabel: CHANGE_TYPE_LABELS[changeType] || changeType,
      change,
      toolheadMassG,
      beltTensionHz,
      xResult: xParsed.result,
      yResult: yParsed.result,
      baseline,
      notes,
      warnings,
    },
    { isPreview: true }
  );

  return {
    type: InteractionResponseType.CHANNEL_MESSAGE_WITH_SOURCE,
    data: {
      flags: MessageFlags.EPHEMERAL,
      content:
        "Here's your **private preview**. Choose whether to post it to the thread only, or also share the anonymized measurements to **PrintDB (CC0)**:",
      embeds: [embed],
      components: buildPreviewComponents(),
    },
  };
}

async function handleButtonClick(interaction, env, fetchImpl) {
  const customId = interaction.data?.custom_id || "";

  if (customId === "btn:cancel") {
    return {
      type: InteractionResponseType.UPDATE_MESSAGE,
      data: {
        content: "Cancelled — nothing was posted or shared.",
        embeds: [],
        components: [],
      },
    };
  }

  if (customId === "btn:post_only" || customId === "btn:post_and_share") {
    const previewEmbed = interaction.message?.embeds?.[0];
    if (!previewEmbed) {
      return {
        type: InteractionResponseType.CHANNEL_MESSAGE_WITH_SOURCE,
        data: {
          flags: MessageFlags.EPHEMERAL,
          content: "Preview expired — please re-run `/log-result`.",
        },
      };
    }

    const shareRequested = customId === "btn:post_and_share";
    let shared = false;
    let issueUrl = null;
    if (shareRequested) {
      const res = await submitToPrintDB(previewEmbed, env, fetchImpl);
      shared = res.submitted || true; // Marks contributor opt-in intent; links issue when created
      issueUrl = res.issueUrl || null;
    }

    const cleanTitle = (previewEmbed.title || "Build Log").replace(/^Preview —\s*/i, "");
    const baselineRef =
      (previewEmbed.footer?.text || "").match(/Ref:\s*([0-9./-]+)/)?.[1] || "-/-/-";

    const cleanFields = (previewEmbed.fields || []).filter(
      (f) => f.name !== "Sanity Checks" && f.name !== "Shared to PrintDB"
    );
    cleanFields.push({
      name: "Shared to PrintDB",
      value: shareRequested
        ? issueUrl
          ? `Yes — [PrintDB Submission](${issueUrl}) (CC0, anonymized)`
          : "Yes (CC0, anonymized)"
        : "No (Discord only)",
      inline: false,
    });

    const publicEmbed = {
      title: cleanTitle,
      color: shareRequested ? 0x16a34a : 0x0a78bd,
      fields: cleanFields,
      footer: { text: `PrintDB Build Log · Baseline Ref: ${baselineRef}` },
      timestamp: new Date().toISOString(),
    };

    return {
      type: InteractionResponseType.CHANNEL_MESSAGE_WITH_SOURCE,
      data: {
        embeds: [publicEmbed],
        components: buildPublicCardComponents(baselineRef, cleanTitle.replace(/\s*\(Follow-Up Delta\)$/i, "")),
      },
    };
  }

  if (customId.startsWith("btn:followup:")) {
    const rest = customId.slice("btn:followup:".length);
    const sepIdx = rest.indexOf(":");
    const baselineRef = sepIdx !== -1 ? rest.slice(0, sepIdx) : rest;
    const printer = sepIdx !== -1 ? rest.slice(sepIdx + 1) : "Printer";
    return {
      type: InteractionResponseType.MODAL,
      data: buildFollowUpModal(baselineRef, printer),
    };
  }

  return {
    type: InteractionResponseType.CHANNEL_MESSAGE_WITH_SOURCE,
    data: { flags: MessageFlags.EPHEMERAL, content: "Unknown button action." },
  };
}

function handleFollowUpModalSubmit(interaction) {
  const customId = interaction.data?.custom_id || "";
  const rest = customId.slice("modal:followup:".length);
  const sepIdx = rest.indexOf(":");
  const baselineRef = sepIdx !== -1 ? rest.slice(0, sepIdx) : rest;
  const printer = sepIdx !== -1 ? rest.slice(sepIdx + 1) : "Printer";

  const comps = interaction.data?.components || [];
  const change = getModalValue(comps, "change");
  const xPeakRaw = getModalValue(comps, "x_peak_hz");
  const yPeakRaw = getModalValue(comps, "y_peak_hz");
  const massRaw = getModalValue(comps, "toolhead_mass_g");
  const notes = getModalValue(comps, "notes") || null;

  const parseOptPos = (s) => {
    if (!s) return null;
    const n = Number(s);
    return Number.isFinite(n) && n > 0 ? n : null;
  };

  const xPeakHz = parseOptPos(xPeakRaw);
  const yPeakHz = parseOptPos(yPeakRaw);
  const toolheadMassG = parseOptPos(massRaw);
  const baseline = parseBaselineRef(baselineRef);

  const xResult = xPeakHz != null ? { peakHz: xPeakHz } : null;
  const yResult = yPeakHz != null ? { peakHz: yPeakHz } : null;
  const warnings = collectSanityWarnings({ toolheadMassG, beltTensionHz: null, xResult, yResult });
  if (xPeakHz == null && yPeakHz == null) {
    warnings.push(`Tip: To auto-parse Klipper CSVs against this baseline, run \`/log-result\` with \`baseline_ref: ${baselineRef}\`.`);
  }

  const embed = buildResultEmbed(
    {
      printer,
      changeType: "other",
      changeTypeLabel: "Follow-Up Mod",
      change,
      toolheadMassG,
      xResult,
      yResult,
      baseline,
      notes,
      warnings,
    },
    { isPreview: true }
  );

  // Ensure footer ref reflects updated numbers
  const newRef = encodeBaselineRef({ xPeakHz, yPeakHz, toolheadMassG });
  embed.footer.text = `Private preview · Nothing posted or shared yet · Ref: ${newRef}`;

  return {
    type: InteractionResponseType.CHANNEL_MESSAGE_WITH_SOURCE,
    data: {
      flags: MessageFlags.EPHEMERAL,
      content: "Here's your **private before/after preview**:",
      embeds: [embed],
      components: buildPreviewComponents(),
    },
  };
}

/**
 * Main Discord Interaction dispatcher.
 */
export async function handleInteraction(interaction, env = {}, fetchImpl = fetch) {
  switch (interaction.type) {
    case InteractionType.PING:
      return { type: InteractionResponseType.PONG };

    case InteractionType.APPLICATION_COMMAND_AUTOCOMPLETE: {
      const focused = (interaction.data?.options || []).find((o) => o.focused);
      if (focused?.name === "printer") {
        return {
          type: InteractionResponseType.APPLICATION_COMMAND_AUTOCOMPLETE_RESULT,
          data: { choices: autocompletePrinters(focused.value) },
        };
      }
      return {
        type: InteractionResponseType.APPLICATION_COMMAND_AUTOCOMPLETE_RESULT,
        data: { choices: [] },
      };
    }

    case InteractionType.APPLICATION_COMMAND: {
      if (interaction.data?.name === "log-result") {
        return await handleLogResultCommand(interaction, env, fetchImpl);
      }
      return {
        type: InteractionResponseType.CHANNEL_MESSAGE_WITH_SOURCE,
        data: { flags: MessageFlags.EPHEMERAL, content: "Unknown command." },
      };
    }

    case InteractionType.MESSAGE_COMPONENT:
      return await handleButtonClick(interaction, env, fetchImpl);

    case InteractionType.MODAL_SUBMIT:
      if ((interaction.data?.custom_id || "").startsWith("modal:followup:")) {
        return handleFollowUpModalSubmit(interaction);
      }
      return {
        type: InteractionResponseType.CHANNEL_MESSAGE_WITH_SOURCE,
        data: { flags: MessageFlags.EPHEMERAL, content: "Unknown modal submission." },
      };

    default:
      return {
        type: InteractionResponseType.CHANNEL_MESSAGE_WITH_SOURCE,
        data: { flags: MessageFlags.EPHEMERAL, content: "Unsupported interaction type." },
      };
  }
}
