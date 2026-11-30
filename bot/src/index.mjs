/**
 * Cloudflare Worker entrypoint for the PrintDB /log-result Discord Interactions app.
 *
 * Pure HTTP Interactions Endpoint — no Gateway WebSocket, no passive reading,
 * no Message Content Intent, $0/mo on Cloudflare Workers Free Tier.
 */

import { verifyDiscordSignature } from "./discord.mjs";
import { handleInteraction } from "./handlers.mjs";

export default {
  async fetch(request, env) {
    if (request.method === "GET") {
      return new Response(
        JSON.stringify({
          app: "PrintDB Community Bot (/log-result)",
          status: "ok",
          docs: "https://github.com/Jumpybeetroot/PrintDB/blob/main/docs/COMMUNITY_BOT.md",
        }),
        { status: 200, headers: { "Content-Type": "application/json" } }
      );
    }

    if (request.method !== "POST") {
      return new Response("Method Not Allowed", { status: 405 });
    }

    const signature = request.headers.get("X-Signature-Ed25519");
    const timestamp = request.headers.get("X-Signature-Timestamp");
    const rawBody = await request.text();

    const isValid = await verifyDiscordSignature(
      rawBody,
      signature,
      timestamp,
      env.DISCORD_PUBLIC_KEY
    );
    if (!isValid) {
      return new Response("Invalid request signature", { status: 401 });
    }

    const interaction = JSON.parse(rawBody);
    const responsePayload = await handleInteraction(interaction, env);

    return new Response(JSON.stringify(responsePayload), {
      status: 200,
      headers: { "Content-Type": "application/json" },
    });
  },
};
