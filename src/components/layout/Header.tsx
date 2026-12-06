"use client";

import Link from "next/link";
import { usePathname } from "next/navigation";
import { useEffect, useRef, useState } from "react";
import { AnimatePresence, m } from "framer-motion";
import { Logo } from "@/components/ui/Logo";
import { Icon } from "@/components/ui/Icon";
import { buttonClass } from "@/components/ui/Button";
import { ThemeToggle } from "./ThemeToggle";
import { services } from "@/content/data/services";
import { bookingHref } from "@/lib/links";
import { cn } from "@/lib/utils";

const nav = [
  { href: "/industries", label: "Industries" },
  { href: "/work", label: "Work" },
  { href: "/process", label: "Process" },
  { href: "/pricing", label: "Pricing" },
  { href: "/about", label: "About" },
  { href: "/insights", label: "Insights" },
];

export function Header() {
  const pathname = usePathname();
  const [scrolled, setScrolled] = useState(false);
  const [megaOpen, setMegaOpen] = useState(false);
  const [mobileOpen, setMobileOpen] = useState(false);
  const megaRef = useRef<HTMLDivElement>(null);
  const closeTimer = useRef<ReturnType<typeof setTimeout> | null>(null);
  const hoverOpenedAt = useRef(0);
  const booking = bookingHref();
  const bookingExternal = booking.startsWith("http");

  useEffect(() => {
    const onScroll = () => setScrolled(window.scrollY > 8);
    onScroll();
    window.addEventListener("scroll", onScroll, { passive: true });
    return () => window.removeEventListener("scroll", onScroll);
  }, []);

  useEffect(() => {
    setMegaOpen(false);
    setMobileOpen(false);
  }, [pathname]);

  useEffect(() => {
    const onKey = (e: KeyboardEvent) => {
      if (e.key === "Escape") {
        setMegaOpen(false);
        setMobileOpen(false);
      }
    };
    const onClick = (e: MouseEvent) => {
      if (megaRef.current && !megaRef.current.contains(e.target as Node)) setMegaOpen(false);
    };
    document.addEventListener("keydown", onKey);
    document.addEventListener("mousedown", onClick);
    return () => {
      document.removeEventListener("keydown", onKey);
      document.removeEventListener("mousedown", onClick);
    };
  }, []);

  useEffect(() => {
    document.body.style.overflow = mobileOpen ? "hidden" : "";
  }, [mobileOpen]);

  const open = () => {
    if (closeTimer.current) clearTimeout(closeTimer.current);
    if (!megaOpen) hoverOpenedAt.current = Date.now();
    setMegaOpen(true);
  };
  const scheduleClose = () => {
    closeTimer.current = setTimeout(() => setMegaOpen(false), 120);
  };

  const isActive = (href: string) => pathname === href || pathname.startsWith(href + "/");

  return (
    <header
      className={cn(
        "fixed inset-x-0 top-0 z-50 transition-[background,border-color] duration-300",
        scrolled || mobileOpen ? "glass border-b border-line" : "border-b border-transparent",
      )}
    >
      <a
        href="#main"
        className="sr-only focus:not-sr-only focus:absolute focus:left-4 focus:top-3 focus:z-50 focus:rounded-md focus:bg-accent focus:px-3 focus:py-2 focus:text-accent-fg"
      >
        Skip to content
      </a>
      <div className="container-x flex h-16 items-center justify-between gap-4">
        <Link href="/" aria-label="Northmile Labs home" className="shrink-0">
          <Logo />
        </Link>

        <nav aria-label="Main" className="hidden items-center gap-1 lg:flex">
          <div ref={megaRef} className="relative" onMouseEnter={open} onMouseLeave={scheduleClose}>
            <button
              type="button"
              aria-expanded={megaOpen}
              aria-controls="services-menu"
              onClick={() => {
                // A click right after hover-open should keep the menu open, not toggle it shut.
                if (Date.now() - hoverOpenedAt.current < 500) return setMegaOpen(true);
                setMegaOpen((v) => !v);
              }}
              className={cn(
                "inline-flex items-center gap-1 rounded-full px-3 py-2 text-sm transition-colors hover:text-fg",
                isActive("/services") ? "text-fg" : "text-muted",
              )}
            >
              Services
              <Icon name="chev" className={cn("h-4 w-4 transition-transform", megaOpen && "rotate-180")} />
            </button>
            <AnimatePresence>
              {megaOpen && (
                <m.div
                  id="services-menu"
                  initial={{ opacity: 0, y: 6 }}
                  animate={{ opacity: 1, y: 0 }}
                  exit={{ opacity: 0, y: 6 }}
                  transition={{ duration: 0.16 }}
                  className="absolute left-1/2 top-full w-[min(760px,92vw)] -translate-x-1/2 pt-3"
                >
                  <div className="card !bg-surface grid grid-cols-[1fr_240px] overflow-hidden shadow-2xl shadow-black/20">
                    <ul className="grid grid-cols-2 gap-1 p-3">
                      {services.map((s) => (
                        <li key={s.slug}>
                          <Link
                            href={`/services/${s.slug}`}
                            className="group flex gap-3 rounded-xl p-3 transition-colors hover:bg-surface-2"
                          >
                            <span className="mt-0.5 flex h-9 w-9 shrink-0 items-center justify-center rounded-lg border border-line bg-surface-2 text-accent">
                              <Icon name={s.icon} className="h-[18px] w-[18px]" />
                            </span>
                            <span>
                              <span className="block text-sm font-medium text-fg">{s.name}</span>
                              <span className="mt-0.5 line-clamp-2 block text-xs leading-relaxed text-muted">{s.short}</span>
                            </span>
                          </Link>
                        </li>
                      ))}
                    </ul>
                    <div className="flex flex-col justify-between border-l border-line bg-surface-2/50 p-5">
                      <div>
                        <p className="eyebrow">Featured</p>
                        <p className="mt-3 text-sm font-medium text-fg">AI receptionist</p>
                        <p className="mt-1.5 text-xs leading-relaxed text-muted">
                          Answers missed calls and messages, and books appointments 24/7.
                        </p>
                      </div>
                      <div className="mt-6 flex flex-col gap-2 text-sm">
                        <Link href="/services/ai-agents-automation" className="text-accent hover:underline">
                          How it works →
                        </Link>
                        <Link href="/services" className="text-muted hover:text-fg">
                          All services
                        </Link>
                      </div>
                    </div>
                  </div>
                </m.div>
              )}
            </AnimatePresence>
          </div>
          {nav.map((n) => (
            <Link
              key={n.href}
              href={n.href}
              aria-current={isActive(n.href) ? "page" : undefined}
              className={cn(
                "rounded-full px-3 py-2 text-sm transition-colors hover:text-fg",
                isActive(n.href) ? "text-fg" : "text-muted",
              )}
            >
              {n.label}
            </Link>
          ))}
        </nav>

        <div className="flex items-center gap-2">
          <div className="hidden sm:block">
            <ThemeToggle />
          </div>
          <Link href="/contact" className="hidden rounded-full px-3 py-2 text-sm text-muted hover:text-fg xl:inline-flex">
            Contact
          </Link>
          <a
            href={booking}
            {...(bookingExternal ? { target: "_blank", rel: "noopener noreferrer" } : {})}
            className={cn(buttonClass("primary", "sm"), "px-3.5 sm:px-4")}
          >
            <Icon name="calendar" className="h-4 w-4" />
            <span>
              Book a call
            </span>
          </a>
          <button
            type="button"
            className="inline-flex h-9 w-9 items-center justify-center rounded-full border border-line text-fg lg:hidden"
            aria-expanded={mobileOpen}
            aria-controls="mobile-menu"
            aria-label={mobileOpen ? "Close menu" : "Open menu"}
            onClick={() => setMobileOpen((v) => !v)}
          >
            <Icon name={mobileOpen ? "close" : "menu"} className="h-[18px] w-[18px]" />
          </button>
        </div>
      </div>

      <AnimatePresence>
        {mobileOpen && (
          <m.nav
            id="mobile-menu"
            aria-label="Mobile"
            initial={{ opacity: 0, height: 0 }}
            animate={{ opacity: 1, height: "calc(100dvh - 4rem)" }}
            exit={{ opacity: 0, height: 0 }}
            transition={{ duration: 0.22 }}
            className="overflow-y-auto border-t border-line lg:hidden"
          >
            <div className="container-x flex flex-col gap-8 py-6">
              <div>
                <p className="eyebrow mb-3">Services</p>
                <ul className="grid gap-1">
                  {services.map((s) => (
                    <li key={s.slug}>
                      <Link href={`/services/${s.slug}`} className="flex items-center gap-3 rounded-lg py-2.5 text-[15px] text-fg">
                        <Icon name={s.icon} className="h-[18px] w-[18px] text-accent" />
                        {s.name}
                      </Link>
                    </li>
                  ))}
                </ul>
              </div>
              <ul className="grid gap-1 border-t border-line pt-6">
                {[...nav, { href: "/faq", label: "FAQ" }, { href: "/contact", label: "Contact" }].map((n) => (
                  <li key={n.href}>
                    <Link href={n.href} className="block py-2.5 text-lg font-medium text-fg">
                      {n.label}
                    </Link>
                  </li>
                ))}
              </ul>
              <div className="flex items-center justify-between border-t border-line pt-6">
                <span className="text-sm text-muted">Theme</span>
                <ThemeToggle />
              </div>
            </div>
          </m.nav>
        )}
      </AnimatePresence>
    </header>
  );
}
