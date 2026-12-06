"use client";

import { useEffect, useRef, useState } from "react";
import { useRouter } from "next/navigation";
import { Icon } from "@/components/ui/Icon";
import { cn } from "@/lib/utils";

export type Field =
  | { type: "text" | "email" | "tel" | "url"; name: string; label: string; required?: boolean; placeholder?: string; autoComplete?: string; half?: boolean }
  | { type: "textarea"; name: string; label: string; required?: boolean; placeholder?: string; rows?: number; minLength?: number }
  | { type: "select"; name: string; label: string; required?: boolean; options: { value: string; label: string }[]; half?: boolean };

type Status = "idle" | "submitting" | "error";

const inputCls =
  "w-full rounded-xl border border-line-strong bg-bg px-4 py-3 text-[15px] text-fg placeholder:text-subtle transition-colors focus:border-accent focus:outline-none focus:ring-2 focus:ring-accent/25 aria-[invalid=true]:border-red-500";

export function SmartForm({
  formName,
  fields,
  submitLabel,
  prefillFromQuery,
}: {
  formName: "contact" | "project-brief" | "careers";
  fields: Field[];
  submitLabel: string;
  /** map of query-param -> field name, e.g. { service: "service" } */
  prefillFromQuery?: Record<string, string>;
}) {
  const router = useRouter();
  const formRef = useRef<HTMLFormElement>(null);
  const startedAt = useRef<number>(Date.now());
  const [status, setStatus] = useState<Status>("idle");
  const [errors, setErrors] = useState<Record<string, string>>({});
  const [serverError, setServerError] = useState("");

  useEffect(() => {
    startedAt.current = Date.now();
    if (!prefillFromQuery || !formRef.current) return;
    const params = new URLSearchParams(window.location.search);
    for (const [q, fieldName] of Object.entries(prefillFromQuery)) {
      const v = params.get(q);
      const el = formRef.current.elements.namedItem(fieldName) as HTMLInputElement | HTMLSelectElement | null;
      if (v && el && [...(el as HTMLSelectElement).options ?? []].some((o) => o.value === v)) el.value = v;
    }
  }, [prefillFromQuery]);

  const validate = (data: FormData) => {
    const e: Record<string, string> = {};
    for (const f of fields) {
      const v = String(data.get(f.name) ?? "").trim();
      if (f.required && !v) e[f.name] = `Please enter ${f.label.toLowerCase()}.`;
      else if (v && f.type === "email" && !/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(v)) e[f.name] = "Please enter a valid email address.";
      else if (v && f.type === "url" && !/^https?:\/\/\S+\.\S+/.test(v)) e[f.name] = "Please enter a full link starting with https://";
      else if (v && f.type === "textarea" && f.minLength && v.length < f.minLength)
        e[f.name] = `Please add a little more detail (at least ${f.minLength} characters).`;
    }
    return e;
  };

  async function onSubmit(ev: React.FormEvent<HTMLFormElement>) {
    ev.preventDefault();
    setServerError("");
    const data = new FormData(ev.currentTarget);
    const e = validate(data);
    setErrors(e);
    if (Object.keys(e).length) {
      const first = Object.keys(e)[0];
      (ev.currentTarget.elements.namedItem(first) as HTMLElement | null)?.focus();
      return;
    }
    setStatus("submitting");
    const payload: Record<string, string> = { _form: formName, _elapsed: String(Date.now() - startedAt.current) };
    data.forEach((v, k) => (payload[k] = String(v)));
    try {
      const res = await fetch("/api/submit", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify(payload),
      });
      if (!res.ok) throw new Error((await res.json().catch(() => ({})))?.error ?? "Something went wrong.");
      router.push(`/thank-you?form=${formName}`);
    } catch (err) {
      setStatus("error");
      setServerError(err instanceof Error ? err.message : "Something went wrong.");
    }
  }

  return (
    <form ref={formRef} onSubmit={onSubmit} noValidate className="grid gap-5 sm:grid-cols-2">
      {/* Honeypot: hidden from people and assistive tech; bots tend to fill it. */}
      <div aria-hidden="true" className="absolute -left-[9999px] h-0 w-0 overflow-hidden">
        <label>
          Leave this empty
          <input type="text" name="hp_nm_check" tabIndex={-1} autoComplete="new-password" />
        </label>
      </div>

      {fields.map((f) => {
        const id = `${formName}-${f.name}`;
        const err = errors[f.name];
        const full = f.type === "textarea" || !("half" in f && f.half);
        return (
          <div key={f.name} className={cn(full && "sm:col-span-2")}>
            <label htmlFor={id} className="mb-2 block text-sm font-medium text-fg">
              {f.label} {f.required ? <span className="text-accent" aria-hidden>*</span> : <span className="font-normal text-subtle">(optional)</span>}
            </label>
            {f.type === "textarea" ? (
              <textarea id={id} name={f.name} rows={f.rows ?? 5} placeholder={f.placeholder} required={f.required} aria-invalid={!!err} aria-describedby={err ? `${id}-err` : undefined} className={inputCls} />
            ) : f.type === "select" ? (
              <select id={id} name={f.name} required={f.required} defaultValue="" aria-invalid={!!err} aria-describedby={err ? `${id}-err` : undefined} className={cn(inputCls, "appearance-none bg-[length:16px] bg-[right_1rem_center] bg-no-repeat pr-10")} style={{ backgroundImage: "url(\"data:image/svg+xml;utf8,<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24' fill='none' stroke='%237d8ba1' stroke-width='2'><path d='m6 9 6 6 6-6'/></svg>\")" }}>
                <option value="" disabled>Select…</option>
                {f.options.map((o) => (
                  <option key={o.value} value={o.value}>{o.label}</option>
                ))}
              </select>
            ) : (
              <input id={id} name={f.name} type={f.type} placeholder={f.placeholder} autoComplete={f.autoComplete} required={f.required} aria-invalid={!!err} aria-describedby={err ? `${id}-err` : undefined} className={inputCls} />
            )}
            {err && (
              <p id={`${id}-err`} className="mt-1.5 text-sm text-red-600 dark:text-red-400">{err}</p>
            )}
          </div>
        );
      })}

      <div className="sm:col-span-2">
        {status === "error" && (
          <div role="alert" className="mb-4 flex gap-3 rounded-xl border border-red-500/40 bg-red-500/10 p-4 text-sm text-fg">
            <Icon name="x" className="mt-0.5 h-4 w-4 text-red-500" />
            <p>
              We couldn&apos;t send your message. {serverError} Please try again, or email or WhatsApp us directly.
            </p>
          </div>
        )}
        <button
          type="submit"
          disabled={status === "submitting"}
          className="inline-flex h-12 w-full items-center justify-center gap-2 rounded-full bg-accent px-6 text-[15px] font-medium text-accent-fg transition-colors hover:bg-accent-strong disabled:opacity-60 sm:w-auto"
        >
          {status === "submitting" ? "Sending…" : submitLabel}
          {status !== "submitting" && <Icon name="arrow" className="h-4 w-4" />}
        </button>
        <p className="mt-3 text-xs text-subtle">
          We reply within 1 business day. By sending this form you agree to our{" "}
          <a href="/privacy" className="underline underline-offset-2 hover:text-fg">Privacy Policy</a>.
        </p>
      </div>
    </form>
  );
}
