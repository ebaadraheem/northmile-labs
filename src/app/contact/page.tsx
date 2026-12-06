import { PageHero, Section, SectionHeader } from "@/components/ui/Section";
import { Reveal } from "@/components/ui/Reveal";
import { Icon } from "@/components/ui/Icon";
import { Ph } from "@/components/ui/Ph";
import { ButtonLink } from "@/components/ui/Button";
import { SmartForm } from "@/components/forms/SmartForm";
import { contactFields } from "@/components/forms/forms";
import { contact, site } from "@/config/site";
import { buildMetadata } from "@/lib/seo";
import { isUnfilled } from "@/lib/utils";
import { mailHref, whatsappHref } from "@/lib/links";

export const metadata = buildMetadata({
  title: "Contact us",
  description: "Contact Northmile Labs by email, WhatsApp or phone, or book a free 20-minute call. We reply within 1 business day.",
  path: "/contact",
});

export default function ContactPage() {
  const channels = [
    { icon: "mail" as const, label: "Email", value: contact.email, href: mailHref() },
    { icon: "whatsapp" as const, label: "WhatsApp Business", value: contact.whatsappNumber, href: whatsappHref() },
  ];
  return (
    <>
      <PageHero
        eyebrow="Contact"
        title="Let's talk about your business."
        intro={`Send a quick message, book a call, or message us on WhatsApp. We reply ${site.responseTime}.`}
      />
      <Section>
        <div className="grid gap-12 lg:grid-cols-[1.4fr_1fr]">
          <Reveal className="card p-6 sm:p-8">
            <h2 className="text-xl font-semibold text-fg">Send a message</h2>
            <p className="mb-7 mt-1.5 text-sm text-muted">
              Prefer to share more detail? Use the{" "}
              <a href="/start-a-project" className="text-accent hover:underline">full project brief</a>.
            </p>
            <SmartForm formName="contact" fields={contactFields} submitLabel="Send message" />
          </Reveal>
          <div className="space-y-4">
            {channels.map((c) => {
              const inner = (
                <>
                  <span className="flex h-10 w-10 items-center justify-center rounded-lg border border-line bg-surface-2 text-accent">
                    <Icon name={c.icon} className="h-[18px] w-[18px]" />
                  </span>
                  <span>
                    <span className="block text-xs text-subtle">{c.label}</span>
                    <span className="block font-medium text-fg"><Ph value={c.value} /></span>
                  </span>
                </>
              );
              return c.href ? (
                <a key={c.label} href={c.href} className="card card-hover flex items-center gap-4 p-5">{inner}</a>
              ) : (
                <div key={c.label} className="card flex items-center gap-4 p-5">{inner}</div>
              );
            })}
            <div className="card p-5">
              <p className="flex items-center gap-2 font-medium text-fg">
                <Icon name="clock" className="h-[18px] w-[18px] text-accent" /> Response time
              </p>
              <p className="mt-2 text-sm text-muted">
                We reply {site.responseTime}. Working hours: {site.workingHours}.
              </p>
              <p className="mt-3 font-mono text-xs text-subtle">{site.location}</p>
            </div>
          </div>
        </div>
      </Section>
      <section id="book" className="scroll-mt-24 border-t border-line bg-bg-elev py-20 sm:py-24">
        <div className="container-x">
          <SectionHeader
            eyebrow="Book a call"
            title="Book a free 20-minute call."
            intro="Pick a time that suits you. We'll ask about your business, what's slowing you down and what you'd like to fix first. No hard sell."
          />
          <Reveal className="mt-10">
            {isUnfilled(contact.bookingUrl) ? (
              <div className="card flex min-h-[420px] flex-col items-center justify-center gap-4 border-dashed p-8 text-center">
                <Icon name="calendar" className="h-8 w-8 text-accent" />
                <p className="font-medium text-fg">Booking calendar</p>
                <p className="max-w-md text-sm text-muted">
                  The embedded calendar appears here once a booking link is set in <code className="font-mono">src/config/site.ts</code>.
                </p>
                <span className="placeholder-tag text-xs">{contact.bookingUrl}</span>
                <ButtonLink href={whatsappHref()} variant="secondary">Message us on WhatsApp instead</ButtonLink>
              </div>
            ) : (
              <div className="card overflow-hidden">
                <iframe
                  src={contact.bookingUrl}
                  title="Book a free 20-minute call with Northmile Labs"
                  loading="lazy"
                  className="h-[720px] w-full bg-white"
                />
              </div>
            )}
          </Reveal>
        </div>
      </section>
    </>
  );
}
