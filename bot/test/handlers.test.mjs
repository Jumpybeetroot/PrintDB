import assert from "node:assert/strict";
import test from "node:test";
import {
  InteractionResponseType,
  InteractionType,
  MessageFlags,
  verifyDiscordSignature,
} from "../src/discord.mjs";
import { formatAnonymizedSubmission } from "../src/github.mjs";
import { handleInteraction } from "../src/handlers.mjs";

function makeCsv(f0) {
  const rows = ["freq,psd_x,psd_y,psd_z,psd_xyz"];
  for (let f = 0; f <= 200; f += 2.0) {
    const r = f / f0;
    const psd = (f * f * 100) / (Math.pow(1 - r * r, 2) + Math.pow(0.2 * r, 2));
    rows.push(`${f.toFixed(2)},${psd.toExponential(3)},0,0,${psd.toExponential(3)}`);
  }
  return rows.join("\n");
}

test("PING returns PONG", async () => {
  const res = await handleInteraction({ type: InteractionType.PING });
  assert.equal(res.type, InteractionResponseType.PONG);
});

test("printer autocomplete filters catalog and keeps custom input", async () => {
  const res = await handleInteraction({
    type: InteractionType.APPLICATION_COMMAND_AUTOCOMPLETE,
    data: {
      name: "log-result",
      options: [{ name: "printer", value: "Monolith", focused: true }],
    },
  });
  assert.equal(res.type, InteractionResponseType.APPLICATION_COMMAND_AUTOCOMPLETE_RESULT);
  assert.ok(res.data.choices.some((c) => c.value === "Monolith 300 AWD"));
});

test("/log-result returns ephemeral preview with CSV parsing and sanity check warning", async () => {
  const mockFetch = async (url) => ({
    ok: true,
    text: async () => (url.includes("x.csv") ? makeCsv(62.0) : makeCsv(48.0)),
  });

  const res = await handleInteraction(
    {
      type: InteractionType.APPLICATION_COMMAND,
      data: {
        name: "log-result",
        options: [
          { name: "printer", value: "Monolith 300 AWD" },
          { name: "change_type", value: "toolhead" },
          { name: "change", value: "Carbon carriage swap" },
          { name: "toolhead_mass_g", value: 0.295 }, // Deliberate kg typo to trigger sanity warning
          { name: "x_csv", value: "att_x" },
          { name: "y_csv", value: "att_y" },
        ],
        resolved: {
          attachments: {
            att_x: { url: "https://cdn.example/x.csv", size: 4000 },
            att_y: { url: "https://cdn.example/y.csv", size: 4000 },
          },
        },
      },
    },
    {},
    mockFetch
  );

  assert.equal(res.type, InteractionResponseType.CHANNEL_MESSAGE_WITH_SOURCE);
  assert.equal(res.data.flags, MessageFlags.EPHEMERAL);
  const embed = res.data.embeds[0];
  assert.match(embed.title, /Preview — Monolith 300 AWD/);
  const sanity = embed.fields.find((f) => f.name === "Sanity Checks");
  assert.ok(sanity, "Expected sanity check warning for 0.295 g");
  assert.match(sanity.value, /kg instead of grams/i);

  // Verify Post + Share strips user PII and posts to GitHub
  let githubPayload = null;
  const mockGithubFetch = async (_url, opts) => {
    githubPayload = JSON.parse(opts.body);
    return {
      ok: true,
      json: async () => ({ html_url: "https://github.com/Jumpybeetroot/PrintDB/issues/999" }),
    };
  };

  const postRes = await handleInteraction(
    {
      type: InteractionType.MESSAGE_COMPONENT,
      member: { user: { id: "1234567890", username: "secret_user" } },
      data: { custom_id: "btn:post_and_share" },
      message: { embeds: [embed] },
    },
    { GITHUB_TOKEN: "test-token", GITHUB_REPO: "Jumpybeetroot/PrintDB" },
    mockGithubFetch
  );

  assert.equal(postRes.type, InteractionResponseType.CHANNEL_MESSAGE_WITH_SOURCE);
  assert.ok(githubPayload, "Expected GitHub issue POST");
  assert.doesNotMatch(githubPayload.body, /secret_user|1234567890/);
  assert.match(postRes.data.embeds[0].fields.at(-1).value, /issues\/999/);
});

test("follow-up modal computes before/after deltas cleanly", async () => {
  const modalRes = await handleInteraction({
    type: InteractionType.MESSAGE_COMPONENT,
    data: { custom_id: "btn:followup:62.0/48.0/380:Monolith 300 AWD" },
  });
  assert.equal(modalRes.type, InteractionResponseType.MODAL);

  const submitRes = await handleInteraction({
    type: InteractionType.MODAL_SUBMIT,
    data: {
      custom_id: modalRes.data.custom_id,
      components: [
        { components: [{ custom_id: "change", value: "Lighter extruder" }] },
        { components: [{ custom_id: "x_peak_hz", value: "70.4" }] },
        { components: [{ custom_id: "y_peak_hz", value: "52.4" }] },
        { components: [{ custom_id: "toolhead_mass_g", value: "295" }] },
        { components: [{ custom_id: "notes", value: "Same 110 Hz belts" }] },
      ],
    },
  });

  assert.equal(submitRes.type, InteractionResponseType.CHANNEL_MESSAGE_WITH_SOURCE);
  assert.equal(submitRes.data.flags, MessageFlags.EPHEMERAL);
  const embed = submitRes.data.embeds[0];
  const xField = embed.fields.find((f) => f.name === "X-Axis Resonance");
  assert.match(xField.value, /\+8\.4 Hz/);
  const massField = embed.fields.find((f) => f.name === "Toolhead Mass");
  assert.match(massField.value, /-85 g/);

  // Confirm anonymized submission omits Sanity Checks & Shared to PrintDB
  const { issueBody } = formatAnonymizedSubmission(embed);
  assert.match(issueBody, /\+8\.4 Hz/);
  assert.doesNotMatch(issueBody, /Sanity Checks/);
});

test("Ed25519 signature verifier accepts valid signature and rejects tampered body", async () => {
  const keyPair = await crypto.subtle.generateKey({ name: "Ed25519" }, true, ["sign", "verify"]);
  const rawPub = new Uint8Array(await crypto.subtle.exportKey("raw", keyPair.publicKey));
  const pubHex = Buffer.from(rawPub).toString("hex");

  const timestamp = "1700000000";
  const body = JSON.stringify({ type: 1 });
  const sig = new Uint8Array(
    await crypto.subtle.sign("Ed25519", keyPair.privateKey, new TextEncoder().encode(timestamp + body))
  );
  const sigHex = Buffer.from(sig).toString("hex");

  assert.equal(await verifyDiscordSignature(body, sigHex, timestamp, pubHex), true);
  assert.equal(await verifyDiscordSignature(body + "x", sigHex, timestamp, pubHex), false);
});
