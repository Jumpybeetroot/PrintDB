#!/usr/bin/env node
/**
 * Registers the /log-result slash command with Discord.
 *
 * Usage:
 *   DISCORD_BOT_TOKEN="..." node scripts/register-commands.mjs
 *
 * Optional:
 *   DISCORD_APPLICATION_ID="1577025830109057154"  (defaults to PrintDB's App ID)
 *   DISCORD_GUILD_ID="..."                        (registers instantly to one test server)
 */

import { CHANGE_TYPES } from "../src/catalog.mjs";

const APP_ID = process.env.DISCORD_APPLICATION_ID || "1577025830109057154";
const BOT_TOKEN = process.env.DISCORD_BOT_TOKEN;
const GUILD_ID = process.env.DISCORD_GUILD_ID;

if (!BOT_TOKEN) {
  console.error("Error: DISCORD_BOT_TOKEN environment variable is required.");
  process.exit(1);
}

// Option types: 3=STRING, 10=NUMBER, 11=ATTACHMENT
const COMMANDS = [
  {
    name: "log-result",
    description: "Parse Klipper ADXL CSVs into a clean build-log card (optional CC0 share to PrintDB)",
    integration_types: [0, 1], // Guild Install + User Install
    contexts: [0, 1, 2],       // Guild, Bot DM, Private Channel
    options: [
      {
        name: "printer",
        description: "Printer model / build (start typing for PrintDB suggestions)",
        type: 3,
        required: true,
        autocomplete: true,
      },
      {
        name: "change_type",
        description: "Category of what you tested or changed",
        type: 3,
        required: true,
        choices: CHANGE_TYPES,
      },
      {
        name: "change",
        description: "Short summary of your build config or what changed",
        type: 3,
        required: true,
      },
      {
        name: "x_csv",
        description: "Klipper resonances_x.csv file (auto-parsed for peak Hz & shaper)",
        type: 11,
        required: false,
      },
      {
        name: "y_csv",
        description: "Klipper resonances_y.csv file (auto-parsed for peak Hz & shaper)",
        type: 11,
        required: false,
      },
      {
        name: "toolhead_mass_g",
        description: "Dressed toolhead mass in grams (e.g., 350)",
        type: 10,
        required: false,
      },
      {
        name: "belt_tension_hz",
        description: "Measured belt tension in Hz (e.g., 110)",
        type: 10,
        required: false,
      },
      {
        name: "baseline_ref",
        description: "Optional Baseline Ref from a prior card footer (e.g., 62.4/48.2/380) for deltas",
        type: 3,
        required: false,
      },
      {
        name: "notes",
        description: "Optional test notes (belts, rails, accel, observations)",
        type: 3,
        required: false,
      },
    ],
  },
];

const endpoint = GUILD_ID
  ? `https://discord.com/api/v10/applications/${APP_ID}/guilds/${GUILD_ID}/commands`
  : `https://discord.com/api/v10/applications/${APP_ID}/commands`;

const resp = await fetch(endpoint, {
  method: "PUT",
  headers: {
    Authorization: `Bot ${BOT_TOKEN}`,
    "Content-Type": "application/json",
  },
  body: JSON.stringify(COMMANDS),
});

if (!resp.ok) {
  console.error(`Failed (${resp.status}):`, await resp.text());
  process.exit(1);
}

const registered = await resp.json();
console.log(
  `Registered ${registered.length} command(s) ${GUILD_ID ? `to guild ${GUILD_ID}` : "globally"}:`,
  registered.map((c) => `/${c.name}`).join(", ")
);
