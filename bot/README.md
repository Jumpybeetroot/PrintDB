# PrintDB Community Bot (`/log-result` — Cloudflare Worker)

A **100% Discord-ToS-compliant, zero-scraping, stateless** Discord Interactions bot for PrintDB.

- **Zero passive reading** — no Gateway WebSocket, no `Message Content Intent`, no channel-history permissions (`scope=applications.commands`, `permissions=0`).
- **\$0/month hosting** — runs on Cloudflare Workers Free Tier (100,000 requests/day).
- **Real Klipper math** — implements Klipper's `SHAPER_CALIBRATE` algorithm (`ZV`, `MZV`, `EI`, `2HUMP_EI`, `3HUMP_EI`, smoothing `0.12 mm`, closed-form `max_accel`) matching `data/references/dynamics/klipper-resonance-measurement-shaper-autotune.md`.
- **Private preview + explicit opt-in** — builders review their formatted card privately before clicking **Post to Thread** or **Post + Share to PrintDB (CC0)** (which submits an anonymized GitHub Issue with zero usernames or user IDs).

---

## Run Tests Locally

Requires Node.js 22+ (zero npm dependencies needed):

```bash
cd bot
npm test
```

---

## 5-Minute Deploy (Cloudflare Workers Free Tier)

1. **Deploy the Worker:**
   ```bash
   cd bot
   npx wrangler login
   npx wrangler deploy
   ```
   Copy the Worker URL printed by Wrangler (e.g., `https://printdb-community-bot.<your-subdomain>.workers.dev`).

2. **Optional — Enable Auto-Submitting Opted-In Benchmarks to GitHub:**
   Create a fine-grained GitHub Personal Access Token scoped **only** to `Jumpybeetroot/PrintDB` with **Issues: Read and write**, then set it as a Worker secret:
   ```bash
   npx wrangler secret put GITHUB_TOKEN
   ```

3. **Connect the Worker in Discord Developer Portal:**
   - Open your PrintDB app at [discord.com/developers/applications](https://discord.com/developers/applications).
   - Under **Bot**, ensure **Message Content Intent** is **OFF**.
   - Under **General Information → Interactions Endpoint URL**, paste your Worker URL and click **Save Changes** (Discord will send a signed `PING` and verify Ed25519 automatically).

4. **Register the `/log-result` Slash Command:**
   ```bash
   DISCORD_BOT_TOKEN="<your-bot-token>" npm run register-commands
   ```
   *(To test instantaneously in a single server first, also pass `DISCORD_GUILD_ID="<your-test-server-id>"`.)*
