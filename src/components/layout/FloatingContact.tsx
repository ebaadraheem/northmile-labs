"use client";

import { useEffect, useState } from "react";
import { AnimatePresence, m } from "framer-motion";
import Link from "next/link";
import { Icon } from "@/components/ui/Icon";
import { mailHref, whatsappHref } from "@/lib/links";

export function FloatingContact() {
  const [open, setOpen] = useState(false);
  const [visible, setVisible] = useState(false);

  useEffect(() => {
    const onScroll = () => setVisible(window.scrollY > 400);
    onScroll();
    window.addEventListener("scroll", onScroll, { passive: true });
    return () => window.removeEventListener("scroll", onScroll);
  }, []);

  const wa = whatsappHref();
  return (
    <div className="fixed bottom-5 right-5 z-40 flex flex-col items-end gap-3">
      <AnimatePresence>
        {open && (
          <m.div
            initial={{ opacity: 0, y: 8, scale: 0.98 }}
            animate={{ opacity: 1, y: 0, scale: 1 }}
            exit={{ opacity: 0, y: 8, scale: 0.98 }}
            transition={{ duration: 0.16 }}
            className="card !bg-surface w-64 p-2 shadow-2xl shadow-black/25"
            role="dialog"
            aria-label="Contact options"
          >
            <a href={wa} target={wa.startsWith("http") ? "_blank" : undefined} rel="noopener noreferrer" className="flex items-center gap-3 rounded-lg p-3 text-sm text-fg hover:bg-surface-2">
              <Icon name="whatsapp" className="h-5 w-5 text-accent" /> Chat on WhatsApp
            </a>
            <a href={mailHref()} className="flex items-center gap-3 rounded-lg p-3 text-sm text-fg hover:bg-surface-2">
              <Icon name="mail" className="h-5 w-5 text-accent" /> Send an email
            </a>
            <Link href="/contact#book" onClick={() => setOpen(false)} className="flex items-center gap-3 rounded-lg p-3 text-sm text-fg hover:bg-surface-2">
              <Icon name="calendar" className="h-5 w-5 text-accent" /> Book a free call
            </Link>
            <p className="px-3 pb-2 pt-1 text-xs text-subtle">We reply within 1 business day.</p>
          </m.div>
        )}
      </AnimatePresence>
      <button
        type="button"
        onClick={() => setOpen((v) => !v)}
        aria-expanded={open}
        aria-label={open ? "Close contact options" : "Open contact options"}
        className={`inline-flex h-13 w-13 items-center justify-center rounded-full bg-accent text-accent-fg shadow-lg shadow-black/30 transition-all duration-300 hover:bg-accent-strong ${
          visible || open ? "translate-y-0 opacity-100" : "pointer-events-none translate-y-4 opacity-0"
        }`}
      >
        <Icon name={open ? "close" : "whatsapp"} className="h-6 w-6" strokeWidth={1.8} />
      </button>
    </div>
  );
}
