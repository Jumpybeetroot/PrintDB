/**
 * Anonymized PrintDB benchmark submission via GitHub Issues API.
 * Never includes Discord user IDs, usernames, guild IDs, or raw chat logs.
 */

/**
 * Format an embed snapshot into a clean anonymized Markdown/YAML issue body.
 */
export function formatAnonymizedSubmission(embed) {
  const title = (embed.title || "Community Build Log")
    .replace(/^Preview —\s*/i, "")
    .trim();

  const fieldLines = (embed.fields || [])
    .filter((f) => f.name !== "Sanity Checks" && f.name !== "Shared to PrintDB")
    .map((f) => `- **${f.name}:** ${f.value.replace(/\n/g, " | ")}`);

  const footerRef = (embed.footer?.text || "").match(/Ref:\s*([0-9./-]+)/)?.[1] || "n/a";

  return {
    issueTitle: `[Benchmark] ${title}`,
    issueBody: [
      "### Anonymized Community Build-Log Benchmark (CC0 1.0)",
      "",
      "Submitted via the opt-in `/log-result` Discord slash command (explicit contributor consent; zero Discord user IDs, usernames, or chat logs included).",
      "",
      ...fieldLines,
      `- **Baseline Ref:** \`${footerRef}\``,
      "- **Verification Tier:** `measured` (contributor-uploaded)",
      "- **License:** CC0 1.0 Public Domain",
      "",
    ].join("\n"),
  };
}

/**
 * Submit an anonymized benchmark issue to GitHub if GITHUB_TOKEN is configured.
 * Returns { submitted: boolean, issueUrl?: string, error?: string }.
 */
export async function submitToPrintDB(embed, env, fetchImpl = fetch) {
  const repo = env?.GITHUB_REPO || "Jumpybeetroot/PrintDB";
  const token = env?.GITHUB_TOKEN;
  const { issueTitle, issueBody } = formatAnonymizedSubmission(embed);

  if (!token) {
    return {
      submitted: false,
      reason: "GITHUB_TOKEN not configured",
    };
  }

  try {
    const resp = await fetchImpl(`https://api.github.com/repos/${repo}/issues`, {
      method: "POST",
      headers: {
        Authorization: `Bearer ${token}`,
        Accept: "application/vnd.github+json",
        "User-Agent": "PrintDB-Community-Bot/0.1",
        "Content-Type": "application/json",
      },
      body: JSON.stringify({
        title: issueTitle,
        body: issueBody,
        labels: ["adxl-calibration"],
      }),
    });

    if (!resp.ok) {
      return {
        submitted: false,
        error: `GitHub API returned ${resp.status}`,
      };
    }

    const json = await resp.json();
    return {
      submitted: true,
      issueUrl: json.html_url || null,
    };
  } catch (err) {
    return {
      submitted: false,
      error: err?.message || "Network error submitting to GitHub",
    };
  }
}
