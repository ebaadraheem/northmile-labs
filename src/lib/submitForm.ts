/**
 * Sends a form straight from the browser to Formspree (the site is fully static,
 * so there is no server route). Set NEXT_PUBLIC_FORMSPREE_ENDPOINT at build time.
 */
const LABELS: Record<string, string> = {
  contact: "New contact message",
  "project-brief": "New project brief",
  careers: "New careers application",
};
const MAX_FIELD = 5000;
const MIN_ELAPSED_MS = 1500; // humans take longer than this to fill a form
const HONEYPOT = "hp_nm_check";

export async function submitForm(form: string, data: FormData, elapsedMs: number): Promise<void> {
  const fields: Record<string, string> = {};
  data.forEach((v, k) => {
    if (k !== HONEYPOT) fields[k] = String(v ?? "").slice(0, MAX_FIELD).trim();
  });

  // Likely a bot: pretend success so it doesn't retry, and send nothing.
  if (String(data.get(HONEYPOT) ?? "").trim() || elapsedMs < MIN_ELAPSED_MS) return;

  const subject = `${LABELS[form] ?? "New message"}: ${fields.name ?? ""}${fields.company ? ` (${fields.company})` : ""}`;
  const endpoint = process.env.NEXT_PUBLIC_FORMSPREE_ENDPOINT;

  if (!endpoint) {
    if (process.env.NODE_ENV !== "production") {
      console.info(`[form:${form}] (no NEXT_PUBLIC_FORMSPREE_ENDPOINT set, not sent)`, subject, fields);
      return;
    }
    throw new Error("Our form is not configured yet. Please email us instead.");
  }

  const res = await fetch(endpoint, {
    method: "POST",
    headers: { "Content-Type": "application/json", Accept: "application/json" },
    body: JSON.stringify({ ...fields, form, _subject: subject, _replyto: fields.email ?? "" }),
  });
  if (!res.ok) {
    const body = await res.json().catch(() => ({}));
    const msg = Array.isArray(body?.errors) && body.errors[0]?.message;
    throw new Error(msg || "We couldn't send your message. Please try again or email us.");
  }
}
