# PrintDB Community Research Bot

> **Status:** Strictly **read-only** · Least-privilege permissions (`66560`) · Open-source data ([CC0 1.0](../DATA_LICENSE))

The **PrintDB Community Research Bot** helps collect verifiable 3D-printer engineering data—such as scale-weighed toolhead masses, motor/fan measurements, belt/rail observations, and Klipper ADXL345 / input-shaper benchmarks—from public technical Discord channels into **[PrintDB](https://github.com/Jumpybeetroot/PrintDB)** so **[PrintSim](https://github.com/Jumpybeetroot/PrintSim)**, **Kalico / Klipper**, and the broader 3D printing community can benefit from real-world measurements.

This page documents exactly what the bot can and cannot access, how server admins control its scope, and how community data is handled.

---

## Permissions Requested (Strictly Read-Only)

The bot requests **only two permissions** (Discord permissions integer: `66560`):

| Permission | Bit | Purpose |
| :--- | :--- | :--- |
| **View Channels** (`VIEW_CHANNEL`) | `1024` | View approved text channels, forum channels, and public threads |
| **Read Message History** (`READ_MESSAGE_HISTORY`) | `65536` | Read historical messages, embeds, and attachment links in approved channels |

### What the Bot **Cannot** Do
- Cannot send messages, reply, or add reactions
- Cannot edit, pin, or delete messages
- Cannot manage channels, threads, roles, webhooks, or server settings
- Cannot kick, ban, timeout, or moderate members
- Cannot read DMs or any channel/category its role is not explicitly allowed to view

> [!NOTE]
> **Gateway Intents:** The bot uses Discord's `Message Content` intent solely so it can read message text and attachment metadata in channels it is allowed to view. It communicates exclusively through Discord's official Bot API (via `discrawl`), respecting all Discord rate limits and Terms of Service.

---

## How Server Admins Control Channel Scope

Server admins have complete control over what the bot can see:

1. **Authorize the bot** using the OAuth2 invite link below (requires **Manage Server**).
2. **Scope its role to approved channels only** (recommended):
   - In **Server Settings → Roles**, keep the bot's role without broad server-wide access, or explicitly deny `View Channels` on private, staff, `#general`, and `#off-topic` categories.
   - Allow `View Channels` and `Read Message History` only on the technical/engineering channels or forums you approve (for example: `#hardware`, `#toolheads`, `#input-shaper`, `#build-logs`, `#testing`).
3. **Revoke access at any time:** Removing the bot's role from a channel immediately stops access; kicking the bot removes it from the server completely.

---

## Data Handling, Attribution & Privacy Policy

### What Gets Published to PrintDB (`data/`)
Only **distilled, factual engineering data** is added to the public PrintDB repository, for example:
- Component specs and scale-measured weights (e.g., dressed toolhead mass in grams)
- Input-shaper / ADXL345 resonance peaks and test configurations
- Verification tier (`measured`, `community_reported`, `cad_estimate`, etc.)
- A source citation linking back to the original public Discord message permalink so measurements remain verifiable

### What Is **Never** Published to PrintDB
- Raw chat logs or full conversation transcripts
- Direct messages (DMs) or private/staff channels
- Personal information (emails, user IDs, real names, or unrelated chatter)
- Copyrighted vendor PDFs or proprietary binaries

### Local Search Cache
Messages synced from approved channels are stored **locally only** in a private, non-public SQLite index on the maintainer's machine so engineering lookups can be searched offline without repeatedly querying Discord. The raw archive is never committed to Git or redistributed.

### Opt-Out & Removal Requests
- **Server admins** can restrict channels or remove the bot at any time—no notice required.
- **Any community member or admin** who wants a specific citation, attachment reference, or measurement removed or corrected can open a [Data Correction / Removal Issue](https://github.com/Jumpybeetroot/PrintDB/issues/new?template=bug_report.yml) or contact `@Jumpybeetroot` directly. Requests are honored promptly.

---

## Invite the Bot

Use the read-only OAuth2 invite link below (`permissions=66560`: **View Channels** + **Read Message History** only):

- **[Invite PrintDB Research Bot (Read-Only)](https://discord.com/oauth2/authorize?client_id=1577025830109057154&permissions=66560&scope=bot)**

Direct URL (for verification):

```text
https://discord.com/oauth2/authorize?client_id=1577025830109057154&permissions=66560&scope=bot
```

Have questions before inviting the bot to your server? Open a discussion or issue on [GitHub](https://github.com/Jumpybeetroot/PrintDB/issues) or reach out to `@Jumpybeetroot` on Discord.
