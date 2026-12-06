import { notFound } from "next/navigation";
import Link from "next/link";
import type { Metadata } from "next";
import { PageHero, Section, SectionHeader } from "@/components/ui/Section";
import { Reveal } from "@/components/ui/Reveal";
import { Icon } from "@/components/ui/Icon";
import { ButtonLink } from "@/components/ui/Button";
import { Breadcrumbs } from "@/components/ui/Breadcrumbs";
import { CaseStudyCard } from "@/components/sections/CaseStudyCard";
import { CtaBand } from "@/components/sections/CtaBand";
import { getIndustry, industries } from "@/content/data/industries";
import { getAllWork } from "@/lib/content";
import { buildMetadata } from "@/lib/seo";
import { bookingHref } from "@/lib/links";

type Props = { params: Promise<{ slug: string }> };
export function generateStaticParams() {
  return industries.map((i) => ({ slug: i.slug }));
}
export const dynamicParams = false;

export async function generateMetadata({ params }: Props): Promise<Metadata> {
  const ind = getIndustry((await params).slug);
  if (!ind) return {};
  return buildMetadata({ title: `Software & AI for ${ind.name}`, description: ind.metaDescription, path: `/industries/${ind.slug}` });
}

export default async function IndustryPage({ params }: Props) {
  const ind = getIndustry((await params).slug);
  if (!ind) notFound();
  const serviceSlugs = new Set(ind.solutions.map((s) => s.service));
  const demos = getAllWork().filter((w) => serviceSlugs.has(w.meta.service)).slice(0, 2);

  return (
    <>
      <PageHero
        crumbs={<Breadcrumbs items={[{ name: "Industries", path: "/industries" }, { name: ind.name, path: `/industries/${ind.slug}` }]} />} eyebrow={ind.name} title={ind.summary}>
        <div className="flex flex-col gap-3 sm:flex-row">
          <ButtonLink href={bookingHref()} arrow>Book a free 20-minute call</ButtonLink>
          <ButtonLink href="/industries" variant="secondary">All industries</ButtonLink>
        </div>
      </PageHero>
      <Section>
        <div className="grid gap-12 lg:grid-cols-2">
          <div>
            <SectionHeader eyebrow="Typical problems" title="Sound familiar?" />
            <ul className="mt-8 space-y-3">
              {ind.problems.map((p) => (
                <li key={p} className="card flex gap-3 p-4 text-fg">
                  <Icon name="x" className="mt-0.5 h-4 w-4 text-subtle" /> {p}
                </li>
              ))}
            </ul>
          </div>
          <div>
            <SectionHeader eyebrow="What we build" title="Practical fixes, not a big-bang project." />
            <ul className="mt-8 space-y-3">
              {ind.solutions.map((s, i) => (
                <Reveal as="li" key={s.title} delay={i * 0.05}>
                  <Link href={`/services/${s.service}`} className="card card-hover group block p-5">
                    <span className="flex items-center gap-2 font-medium text-fg">
                      <Icon name="check" className="h-4 w-4 text-accent" /> {s.title}
                    </span>
                    <span className="mt-1.5 block pl-6 text-sm text-muted">{s.body}</span>
                  </Link>
                </Reveal>
              ))}
            </ul>
            {ind.note && (
              <p className="mt-6 rounded-xl border border-accent/30 bg-accent-soft p-5 text-sm leading-relaxed text-fg">
                <span className="font-medium">How we handle patient data. </span>
                {ind.note}
              </p>
            )}
          </div>
        </div>
      </Section>
      {demos.length > 0 && (
        <section className="border-t border-line bg-bg-elev py-20">
          <div className="container-x">
            <SectionHeader eyebrow="Related demos" title="Example builds" />
            <div className="mt-10 grid gap-5 md:grid-cols-2">
              {demos.map((d) => <CaseStudyCard key={d.meta.slug} item={d.meta} />)}
            </div>
          </div>
        </section>
      )}
      <CtaBand />
    </>
  );
}
