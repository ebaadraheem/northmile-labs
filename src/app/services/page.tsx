import Link from "next/link";
import { PageHero, Section, SectionHeader } from "@/components/ui/Section";
import { Reveal } from "@/components/ui/Reveal";
import { Icon } from "@/components/ui/Icon";
import { ServiceCard } from "@/components/sections/ServiceCard";
import { CtaBand } from "@/components/sections/CtaBand";
import { TechStrip } from "@/components/sections/TechStrip";
import { ButtonLink } from "@/components/ui/Button";
import { services } from "@/content/data/services";
import { buildMetadata } from "@/lib/seo";
import { bookingHref } from "@/lib/links";

export const metadata = buildMetadata({
  title: "Services: AI agents, websites, apps and maintenance",
  description:
    "AI agents and automation, web applications and websites, mobile apps, custom internal software, social media management, and maintenance and hosting from Northmile Labs.",
  path: "/services",
});

export default function ServicesPage() {
  return (
    <>
      <PageHero
        eyebrow="Services"
        title="We build it, launch it and keep it running."
        intro="Six services delivered by one founder-led team. Every engagement starts with a fixed written quote and includes ongoing maintenance after launch."
      >
        <div className="flex flex-col gap-3 sm:flex-row">
          <ButtonLink href={bookingHref()} arrow>Book a free 20-minute call</ButtonLink>
          <ButtonLink href="/pricing" variant="secondary">See engagement models</ButtonLink>
        </div>
      </PageHero>
      <Section>
        <div className="grid gap-4 sm:grid-cols-2 lg:grid-cols-3">
          {services.map((s, i) => (
            <Reveal key={s.slug} delay={(i % 3) * 0.05}>
              <ServiceCard service={s} />
            </Reveal>
          ))}
        </div>
      </Section>
      <TechStrip />
      <Section>
        <SectionHeader
          eyebrow="Not sure where to start?"
          title="Most clients start with one problem."
          intro="Missed calls, a slow website, or a spreadsheet that runs the business. Tell us the problem and we will suggest the smallest useful first step."
        />
        <div className="mt-10 grid gap-4 md:grid-cols-3">
          {[
            { p: "We miss calls and leads after hours", s: services[0] },
            { p: "Our website is slow and brings in few enquiries", s: services[1] },
            { p: "We run operations on spreadsheets", s: services[3] },
          ].map(({ p, s }, i) => (
            <Reveal key={p} delay={i * 0.05}>
              <Link href={`/services/${s.slug}`} className="card card-hover group block h-full p-6">
                <p className="text-sm text-muted">&ldquo;{p}&rdquo;</p>
                <p className="mt-4 flex items-center gap-2 font-medium text-fg">
                  <Icon name={s.icon} className="h-4 w-4 text-accent" /> {s.name}
                  <Icon name="arrow" className="h-4 w-4 text-accent transition-transform group-hover:translate-x-0.5" />
                </p>
              </Link>
            </Reveal>
          ))}
        </div>
      </Section>
      <CtaBand />
    </>
  );
}
