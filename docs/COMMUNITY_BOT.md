# PrintDB Community Bot (`/log-result` Opt-In Design)

> **Status:** 100% **user-triggered & opt-in** · **Zero passive reading** · **No `Message Content Intent`** · Open-source data ([CC0 1.0](../DATA_LICENSE)) · **[Interactive Preview Site](https://jumpybeetroot.github.io/PrintDB/)**

The **PrintDB Community Bot** helps 3D-printing Discord servers organize real-world build feedback (what changed on a machine + before/after Klipper ADXL345 shaper results and toolhead weights) directly inside Discord, while giving members an explicit, per-submission option to contribute anonymized measurements to **[PrintDB](https://github.com/Jumpybeetroot/PrintDB)** for **[PrintSim](https://jumpybeetroot.github.io/PrintSim/)** calibration.

It is designed from the ground up to align with Discord's **Developer Terms of Service & Developer Policy**:
- **Zero passive scraping or reading** of channel history
- **No `Message Content Intent`** enabled
- **No off-platform chat logs** stored
- **Explicit per-submission user opt-in** before any data is sent to PrintDB

---

## How `/log-result` Works

1. **User invokes `/log-result`** in an enabled build-log or input-shaper channel and fills in:
   - Printer / frame baseline (e.g., Monolith, Voron 2.4, Trident, VzBoT)
   - What changed (e.g., toolhead swap, belt tension/width, CNC gantry, motor/driver change)
   - Optional Klipper `resonances_x.csv` / `resonances_y.csv` attachments and/or scale-measured mass (`g`)
   - Explicit **`share_to_printdb`** opt-in (`True` / `False`, default `False`)
2. **Instant in-channel summary card:** The bot parses the attached ADXL CSVs and replies in-channel with a clean, standardized summary card (peak frequencies, recommended shaper/accel, and before/after delta if linked to a prior run) — keeping server feedback organized and comparable.
3. **Opt-in submission to PrintDB:** **Only** if the user explicitly sets `share_to_printdb: True` (or clicks the **"Share Anonymized Data to PrintDB (CC0)"** button), the bot submits the structured engineering measurements — with no Discord usernames, user IDs, or chat text — to PrintDB as a community benchmark submission.

---

## Who Needs to Do What

| Role | What They Do |
| :--- | :--- |
| **Server Admin** | 1. Add the app using the `applications.commands` invite link below (no `Read Message History` or mod permissions needed).<br>2. In **Server Settings → Integrations → PrintDB**, restrict `/log-result` to only the channels/forums where you want structured build feedback (e.g., `#build-logs`, `#input-shaper`). |
| **Community Members** | Run `/log-result` whenever they want a formatted before/after shaper/mod card in Discord. Toggle `share_to_printdb: True` **only** if they want to contribute their anonymized measurements to PrintDB under CC0 1.0. |
| **PrintDB Maintainer** | Hosts the stateless `/log-result` interaction handler (parses CSVs on the fly, never stores raw Discord messages), keeps `Message Content Intent` disabled, and validates/merges opted-in benchmark submissions into PrintDB. |

---

## Permissions & Discord ToS Alignment

- **OAuth2 Scope:** `applications.commands` only (`permissions=0`)
- **Privileged Intents:** **None** (`Message Content Intent` is **OFF**)
- **What the Bot Cannot Do:**
  - Cannot read channel history or passively listen to messages
  - Cannot see any channel or message unless a user explicitly invokes `/log-result`
  - Cannot read DMs, moderate members, or modify server settings

---

## Data Handling, Privacy & Opt-Out

### What Gets Submitted to PrintDB (Only When User Opts In)
- Structured engineering fields the user explicitly entered (printer class, mod description, mass in grams, ADXL resonance peaks / shaper metrics)
- Verification tier (`measured` or `community_reported`)

### What Is **Never** Collected or Stored
- Any message from a user who did not explicitly invoke `/log-result`
- Raw Discord chat logs, transcripts, or DMs
- Discord user IDs, usernames, emails, or other personal information

### Removal & Revocation
- **Server admins** can disable `/log-result` per channel or remove the app at any time in **Server Settings → Integrations**.
- **Any contributor** can request correction or removal of a submitted benchmark via a [Data Correction / Removal Issue](https://github.com/Jumpybeetroot/PrintDB/issues/new?template=bug_report.yml).

---

## Add the App (Slash Commands Only — Zero Read Permissions)

> [!NOTE]
> The full stateless Cloudflare Worker source code (Ed25519 signature verification, Klipper ADXL CSV parser, private preview flow, and anonymized GitHub submitter) is open-source in [`bot/`](../bot/README.md).

- **[Add PrintDB Slash Command App (`applications.commands`, `permissions=0`)](https://discord.com/oauth2/authorize?client_id=1577025830109057154&scope=applications.commands)**

Direct URL (for verification):

```text
https://discord.com/oauth2/authorize?client_id=1577025830109057154&scope=applications.commands
```

Have feedback on what fields or before/after card layout would be most useful for your server? Open an issue on [GitHub](https://github.com/Jumpybeetroot/PrintDB/issues) or reach out to `@Jumpybeetroot` on Discord.
