import Link from "next/link";
import { Logo } from "@/components/ui/Logo";
import { Icon } from "@/components/ui/Icon";
import { Ph } from "@/components/ui/Ph";
import { contact, site, social } from "@/config/site";
import { services } from "@/content/data/services";
import { isUnfilled } from "@/lib/utils";
import { mailHref, whatsappHref } from "@/lib/links";

const cols = [
  { title: "Services", links: services.map((s) => ({ href: `/services/${s.slug}`, label: s.name })) },
  {
    title: "Company",
    links: [
      { href: "/about", label: "About" },
      { href: "/process", label: "Process" },
      { href: "/pricing", label: "Pricing" },
      { href: "/industries", label: "Industries" },
      { href: "/careers", label: "Careers" },
      { href: "/contact", label: "Contact" },
    ],
  },
  {
    title: "Resources",
    links: [
      { href: "/work", label: "Demo projects" },
      { href: "/insights", label: "Insights" },
      { href: "/faq", label: "FAQ" },
      { href: "/start-a-project", label: "Start a project" },
    ],
  },
  {
    title: "Legal",
    links: [
      { href: "/privacy", label: "Privacy Policy" },
      { href: "/terms", label: "Terms of Service" },
      { href: "/cookies", label: "Cookie Policy" },
    ],
  },
];

const socials = [
  { href: social.linkedin, label: "LinkedIn", icon: "linkedin" as const },
  { href: social.instagram, label: "Instagram", icon: "instagram" as const },
  { href: social.x, label: "X", icon: "x" as const },
];

export function Footer() {
  return (
    <footer className="relative border-t border-line bg-bg-elev">
      <div className="container-x grid gap-12 py-16 lg:grid-cols-[1.2fr_2fr]">
        <div className="max-w-sm">
          <Logo />
          <p className="mt-5 text-sm leading-relaxed text-muted">{site.shortDescription}</p>
          <ul className="mt-6 space-y-2.5 text-sm">
            <li>
              <a href={mailHref()} className="inline-flex items-center gap-2.5 text-muted hover:text-fg">
                <Icon name="mail" className="h-4 w-4 text-accent" /> <Ph value={contact.email} />
              </a>
            </li>
            <li>
              <a href={whatsappHref()} className="inline-flex items-center gap-2.5 text-muted hover:text-fg">
                <Icon name="whatsapp" className="h-4 w-4 text-accent" /> WhatsApp <Ph value={contact.whatsappNumber} />
              </a>
            </li>
          </ul>
          <ul className="mt-6 flex gap-2" aria-label="Social media">
            {socials.map((s) => (
              <li key={s.label}>
                <a
                  href={isUnfilled(s.href) ? "#" : s.href}
                  aria-label={`Northmile Labs on ${s.label}`}
                  target={isUnfilled(s.href) ? undefined : "_blank"}
                  rel="noopener noreferrer"
                  className="inline-flex h-9 w-9 items-center justify-center rounded-full border border-line text-muted transition-colors hover:border-accent/60 hover:text-accent"
                >
                  <Icon name={s.icon} className="h-4 w-4" />
                </a>
              </li>
            ))}
          </ul>
        </div>
        <div className="grid grid-cols-2 gap-10 sm:grid-cols-4">
          {cols.map((c) => (
            <nav key={c.title} aria-label={c.title}>
              <p className="text-sm font-medium text-fg">{c.title}</p>
              <ul className="mt-4 space-y-2.5">
                {c.links.map((l) => (
                  <li key={l.href}>
                    <Link href={l.href} className="text-sm text-muted transition-colors hover:text-fg">
                      {l.label}
                    </Link>
                  </li>
                ))}
              </ul>
            </nav>
          ))}
        </div>
      </div>
      <div className="border-t border-line">
        <div className="container-x flex flex-col gap-3 py-6 text-xs text-subtle sm:flex-row sm:items-center sm:justify-between">
          <p className="font-mono">{site.location}</p>
          <p>
            © {new Date().getFullYear()} {site.name}. All rights reserved.
          </p>
        </div>
      </div>
    </footer>
  );
}
