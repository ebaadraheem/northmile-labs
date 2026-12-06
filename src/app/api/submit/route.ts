import { NextResponse } from "next/server";

/**
 * Form endpoint. Provider is chosen with FORM_PROVIDER:
 *  - "formspree": forwards JSON to FORMSPREE_ENDPOINT
 *  - "resend":    emails FORM_TO_EMAIL via the Resend API
 *  - "none":      logs to the server console (local development)
 */
const LABELS: Record<string, string> = {
  contact: "New contact message",
  "project-brief": "New project brief",
  careers: "New careers application",
};
const MAX_FIELD = 5000;
const MIN_ELAPSED_MS = 1500; // humans take longer than this to fill a form

// Very small in-memory rate limit (per server instance). Use a KV store for stronger limits.
const hits = new Map<string, number[]>();
function limited(ip: string) {
  const now = Date.now();
  const recent = (hits.get(ip) ?? []).filter((t) => now - t < 10 * 60_000);
  recent.push(now);
  hits.set(ip, recent);
  return recent.length > 5;
}

const escape = (s: string) => s.replace(/[&<>"']/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" })[c]!);

export async function POST(req: Request) {
  let body: Record<string, unknown>;
  try {
    body = await req.json();
  } catch {
    return NextResponse.json({ error: "Invalid request." }, { status: 400 });
  }

  const form = String(body._form ?? "");
  if (!LABELS[form]) return NextResponse.json({ error: "Unknown form." }, { status: 400 });

  // Spam checks: honeypot filled or submitted implausibly fast → pretend success, drop silently.
  if (String(body.hp_nm_check ?? "").trim() || Number(body._elapsed ?? 0) < MIN_ELAPSED_MS) {
    console.warn("[form] dropped as spam", { form, elapsed: body._elapsed });
    return NextResponse.json({ ok: true });
  }

  const ip = req.headers.get("x-forwarded-for")?.split(",")[0]?.trim() ?? "unknown";
  if (limited(ip)) return NextResponse.json({ error: "Too many submissions. Please try again later." }, { status: 429 });

  const fields: Record<string, string> = {};
  for (const [k, v] of Object.entries(body)) {
    if (k.startsWith("_") || k === "hp_nm_check") continue;
    fields[k] = String(v ?? "").slice(0, MAX_FIELD).trim();
  }
  const email = fields.email ?? "";
  if (!fields.name || !/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(email)) {
    return NextResponse.json({ error: "Please include your name and a valid email." }, { status: 422 });
  }

  const provider = process.env.FORM_PROVIDER ?? "none";
  const subject = `${LABELS[form]}: ${fields.name}${fields.company ? ` (${fields.company})` : ""}`;

  try {
    if (provider === "formspree") {
      const endpoint = process.env.FORMSPREE_ENDPOINT;
      if (!endpoint) throw new Error("FORMSPREE_ENDPOINT is not set");
      const r = await fetch(endpoint, {
        method: "POST",
        headers: { "Content-Type": "application/json", Accept: "application/json" },
        body: JSON.stringify({ ...fields, _subject: subject, _replyto: email, form }),
      });
      if (!r.ok) throw new Error(`Formspree responded ${r.status}`);
    } else if (provider === "resend") {
      const key = process.env.RESEND_API_KEY;
      const to = process.env.FORM_TO_EMAIL;
      const from = process.env.FORM_FROM_EMAIL;
      if (!key || !to || !from) throw new Error("Resend env vars are not set");
      const rows = Object.entries(fields)
        .map(([k, v]) => `<tr><td style="padding:6px 12px;color:#64748b;vertical-align:top">${escape(k)}</td><td style="padding:6px 12px;white-space:pre-wrap">${escape(v)}</td></tr>`)
        .join("");
      const r = await fetch("https://api.resend.com/emails", {
        method: "POST",
        headers: { Authorization: `Bearer ${key}`, "Content-Type": "application/json" },
        body: JSON.stringify({
          from,
          to: [to],
          reply_to: email,
          subject,
          html: `<h2 style="font-family:sans-serif">${escape(subject)}</h2><table style="font-family:sans-serif;font-size:14px">${rows}</table>`,
          text: Object.entries(fields).map(([k, v]) => `${k}: ${v}`).join("\n"),
        }),
      });
      if (!r.ok) throw new Error(`Resend responded ${r.status}`);
    } else {
      console.info(`[form:${form}]`, subject, fields);
    }
  } catch (err) {
    console.error("[form] delivery failed:", err);
    return NextResponse.json({ error: "Our form service is unavailable right now." }, { status: 502 });
  }

  return NextResponse.json({ ok: true });
}
