import { notFound } from "next/navigation";
import Link from "next/link";
import type { Metadata } from "next";
import { PageHero, Section, SectionHeader } from "@/components/ui/Section";
import { Reveal } from "@/components/ui/Reveal";
import { Icon } from "@/components/ui/Icon";
import { ButtonLink } from "@/components/ui/Button";
import { JsonLd } from "@/components/ui/JsonLd";
import { Breadcrumbs } from "@/components/ui/Breadcrumbs";
import { FaqAccordion } from "@/components/sections/FaqAccordion";
import { CaseStudyCard } from "@/components/sections/CaseStudyCard";
import { CtaBand } from "@/components/sections/CtaBand";
import { getService, services } from "@/content/data/services";
import { getAllWork, getWork } from "@/lib/content";
import { buildMetadata } from "@/lib/seo";
import { faqJsonLd, serviceJsonLd } from "@/lib/jsonld";
import { bookingHref } from "@/lib/links";

type Props = { params: Promise<{ slug: string }> };

export function generateStaticParams() {
  return services.map((s) => ({ slug: s.slug }));
}
export const dynamicParams = false;

export async function generateMetadata({ params }: Props): Promise<Metadata> {
  const s = getService((await params).slug);
  if (!s) return {};
  return buildMetadata({ title: s.name, description: s.metaDescription, path: `/services/${s.slug}` });
}

export default async function ServicePage({ params }: Props) {
  const s = getService((await params).slug);
  if (!s) notFound();
  const demos = getAllWork().filter((w) => w.meta.service === s.slug);
  const fallback = getWork(s.relatedDemo);
  const shown = demos.length ? demos : fallback ? [fallback] : [];
  const others = services.filter((o) => o.slug !== s.slug).slice(0, 5);
  const path = `/services/${s.slug}`;

  return (
    <>
      <JsonLd data={[serviceJsonLd(s.name, s.metaDescription, path), faqJsonLd(s.faqs)]} />
      <PageHero
        crumbs={<Breadcrumbs items={[{ name: "Services", path: "/services" }, { name: s.name, path }]} />}
        eyebrow={s.name}
        title={s.headline}
        intro={s.intro}
      >
        <div className="flex flex-col gap-3 sm:flex-row">
          <ButtonLink href={bookingHref()} arrow>Book a free 20-minute call</ButtonLink>
          <ButtonLink href={`/start-a-project?service=${s.slug}`} variant="secondary">Get a fixed quote</ButtonLink>
        </div>
      </PageHero>

      <Section>
        <div className="grid gap-12 lg:grid-cols-[1fr_1.4fr]">
          <SectionHeader eyebrow="Who it is for" title="Built for teams like yours." />
          <ul className="grid gap-3 sm:grid-cols-2">
            {s.whoFor.map((w, i) => (
              <Reveal as="li" key={w} delay={i * 0.04} className="card flex gap-3 p-5 text-sm text-fg">
                <Icon name="check" className="mt-0.5 h-4 w-4 text-accent" /> {w}
              </Reveal>
            ))}
          </ul>
        </div>
      </Section>

      <section className="border-y border-line bg-bg-elev py-20 sm:py-24">
        <div className="container-x">
          <SectionHeader eyebrow="Problems we solve" title="What changes for your business." />
          <div className="mt-12 grid gap-4 md:grid-cols-2">
            {s.problems.map((p, i) => (
              <Reveal key={p.title} delay={(i % 2) * 0.05} className="card p-6 sm:p-7">
                <h3 className="font-semibold text-fg">{p.title}</h3>
                <p className="mt-2 text-sm leading-relaxed text-muted">{p.body}</p>
              </Reveal>
            ))}
          </div>
        </div>
      </section>

      <Section>
        <div className="grid gap-12 lg:grid-cols-2">
          <div>
            <SectionHeader eyebrow="What is included" title="Everything needed to launch well." />
            <ul className="mt-8 space-y-3">
              {s.included.map((it) => (
                <li key={it} className="flex gap-3 text-fg">
                  <Icon name="check" className="mt-0.5 h-5 w-5 text-accent" /> {it}
                </li>
              ))}
            </ul>
          </div>
          <div className="space-y-6">
            <Reveal className="card p-6 sm:p-7">
              <p className="eyebrow">Example deliverables</p>
              <ul className="mt-4 space-y-2.5">
                {s.deliverables.map((d) => (
                  <li key={d} className="flex gap-3 text-sm text-fg">
                    <Icon name="box" className="mt-0.5 h-4 w-4 text-subtle" /> {d}
                  </li>
                ))}
              </ul>
            </Reveal>
            <Reveal delay={0.05} className="card p-6 sm:p-7">
              <p className="eyebrow">Typical timeline</p>
              <dl className="mt-4 divide-y divide-line">
                {s.timeline.map((t) => (
                  <div key={t.label} className="flex justify-between gap-4 py-2.5 text-sm">
                    <dt className="text-muted">{t.label}</dt>
                    <dd className="font-medium text-fg">{t.value}</dd>
                  </div>
                ))}
              </dl>
            </Reveal>
            <Reveal delay={0.1} className="card p-6 sm:p-7">
              <p className="eyebrow">Tech we use</p>
              <ul className="mt-4 flex flex-wrap gap-2">
                {s.tech.map((t) => (
                  <li key={t} className="rounded-full border border-line bg-surface-2 px-3 py-1 font-mono text-xs text-fg">{t}</li>
                ))}
              </ul>
            </Reveal>
          </div>
        </div>
      </Section>

      {shown.length > 0 && (
        <section className="border-y border-line bg-bg-elev py-20 sm:py-24">
          <div className="container-x">
            <SectionHeader
              eyebrow={shown.length > 1 ? "Related demos" : "Related demo"}
              title="See how we would approach it."
              intro="Demonstration builds with screenshots and a short screen recording. Outcomes are expected, not measured client results."
            />
            <div className="mt-12 grid gap-5 md:grid-cols-2 lg:grid-cols-3">
              {shown.map((d, i) => (
                <Reveal key={d.meta.slug} delay={(i % 3) * 0.05}>
                  <CaseStudyCard item={d.meta} />
                </Reveal>
              ))}
            </div>
          </div>
        </section>
      )}

      <Section>
        <div className="grid gap-12 lg:grid-cols-[1fr_1.6fr]">
          <SectionHeader eyebrow="FAQ" title={`${s.name}: common questions`} />
          <Reveal><FaqAccordion items={s.faqs} /></Reveal>
        </div>
      </Section>

      <Section tight className="border-t border-line">
        <p className="eyebrow">Other services</p>
        <ul className="mt-5 flex flex-wrap gap-2">
          {others.map((o) => (
            <li key={o.slug}>
              <Link href={`/services/${o.slug}`} className="inline-flex items-center gap-2 rounded-full border border-line px-4 py-2 text-sm text-fg transition-colors hover:border-accent/60">
                <Icon name={o.icon} className="h-4 w-4 text-accent" /> {o.name}
              </Link>
            </li>
          ))}
        </ul>
      </Section>

      <CtaBand title="Tell us what you want to fix first." />
    </>
  );
}
