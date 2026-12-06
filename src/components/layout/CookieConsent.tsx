"use client";

import Link from "next/link";
import Script from "next/script";
import { useEffect, useState } from "react";

const KEY = "nm-cookie-consent"; // "accepted" | "declined"
const provider = process.env.NEXT_PUBLIC_ANALYTICS_PROVIDER ?? "none";
const plausibleDomain = process.env.NEXT_PUBLIC_PLAUSIBLE_DOMAIN;
const ga4 = process.env.NEXT_PUBLIC_GA4_ID;

const read = () => {
  try {
    return localStorage.getItem(KEY);
  } catch {
    return null;
  }
};
const write = (v: string) => {
  try {
    localStorage.setItem(KEY, v);
  } catch {
    /* storage unavailable */
  }
};

/** Cookie banner + analytics loader. Analytics only loads if enabled by env AND accepted. */
export function CookieConsent() {
  const [choice, setChoice] = useState<string | null | undefined>(undefined);

  useEffect(() => {
    setChoice(read());
    const reopen = () => setChoice(null);
    window.addEventListener("nm:open-cookie-settings", reopen);
    return () => window.removeEventListener("nm:open-cookie-settings", reopen);
  }, []);

  const decide = (v: "accepted" | "declined") => {
    write(v);
    setChoice(v);
  };

  const analyticsOn = choice === "accepted" && provider !== "none";

  return (
    <>
      {analyticsOn && provider === "plausible" && plausibleDomain && (
        <Script defer data-domain={plausibleDomain} src="https://plausible.io/js/script.js" strategy="afterInteractive" />
      )}
      {analyticsOn && provider === "ga4" && ga4 && (
        <>
          <Script src={`https://www.googletagmanager.com/gtag/js?id=${ga4}`} strategy="afterInteractive" />
          <Script id="ga4" strategy="afterInteractive">
            {`window.dataLayer=window.dataLayer||[];function gtag(){dataLayer.push(arguments);}gtag('js',new Date());gtag('config','${ga4}',{anonymize_ip:true});`}
          </Script>
        </>
      )}
      {choice === null && provider !== "none" && (
        <div
          role="region"
          aria-label="Cookie consent"
          className="fixed inset-x-3 bottom-3 z-[60] sm:inset-x-auto sm:bottom-5 sm:left-5 sm:max-w-md"
        >
          <div className="card !bg-surface p-5 shadow-2xl shadow-black/30">
            <p className="text-sm font-medium text-fg">Cookies, kept to a minimum</p>
            <p className="mt-2 text-sm leading-relaxed text-muted">
              We use essential storage to remember your preferences. With your permission, we also use privacy-friendly
              analytics to see which pages help visitors. Read our{" "}
              <Link href="/cookies" className="text-accent underline-offset-2 hover:underline">
                Cookie Policy
              </Link>
              .
            </p>
            <div className="mt-4 flex gap-2">
              <button
                type="button"
                onClick={() => decide("accepted")}
                className="h-9 rounded-full bg-accent px-4 text-sm font-medium text-accent-fg hover:bg-accent-strong"
              >
                Accept analytics
              </button>
              <button
                type="button"
                onClick={() => decide("declined")}
                className="h-9 rounded-full border border-line-strong px-4 text-sm text-fg hover:bg-surface-2"
              >
                Essential only
              </button>
            </div>
          </div>
        </div>
      )}
    </>
  );
}

export function CookieSettingsButton() {
  return (
    <button
      type="button"
      onClick={() => window.dispatchEvent(new Event("nm:open-cookie-settings"))}
      className="text-accent underline-offset-2 hover:underline"
    >
      Change cookie settings
    </button>
  );
}
