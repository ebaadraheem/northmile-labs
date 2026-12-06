import { notFound } from "next/navigation";
import Link from "next/link";
import type { Metadata } from "next";
import { Section } from "@/components/ui/Section";
import { Mdx } from "@/components/ui/Mdx";
import { Breadcrumbs } from "@/components/ui/Breadcrumbs";
import { JsonLd } from "@/components/ui/JsonLd";
import { Icon } from "@/components/ui/Icon";
import { DemoBadge } from "@/components/sections/CaseStudyCard";
import { CtaBand } from "@/components/sections/CtaBand";
import { getAllWork, getWork } from "@/lib/content";
import { getService } from "@/content/data/services";
import { buildMetadata } from "@/lib/seo";
import { articleJsonLd } from "@/lib/jsonld";

type Props = { params: Promise<{ slug: string }> };
export function generateStaticParams() {
  return getAllWork().map((w) => ({ slug: w.meta.slug }));
}
export const dynamicParams = false;

export async function generateMetadata({ params }: Props): Promise<Metadata> {
  const w = getWork((await params).slug);
  if (!w) return {};
  return buildMetadata({ title: w.meta.demo === false ? w.meta.title : `${w.meta.title} (demo)`, description: w.meta.summary, path: `/work/${w.meta.slug}`, type: "article" });
}

export default async function WorkDetail({ params }: Props) {
  const w = getWork((await params).slug);
  if (!w) notFound();
  const { meta } = w;
  const service = getService(meta.service);
  const path = `/work/${meta.slug}`;
  return (
    <>
      <JsonLd data={articleJsonLd({ title: meta.title, description: meta.summary, path, date: meta.date })} />
      <section className="relative overflow-hidden border-b border-line">
        <div className="bg-grid pointer-events-none absolute inset-0" aria-hidden />
        <div className="glow pointer-events-none absolute inset-x-0 top-0 h-[380px]" aria-hidden />
        <div className="container-x relative pb-14 pt-32 sm:pt-40">
          <Breadcrumbs items={[{ name: "Work", path: "/work" }, { name: meta.title, path }]} />
          {meta.demo !== false && <DemoBadge />}
          <h1 className="mt-5 max-w-3xl text-balance text-4xl font-semibold tracking-tight text-fg sm:text-5xl">{meta.title}</h1>
          <p className="mt-5 max-w-2xl text-lg text-muted">{meta.summary}</p>
        </div>
      </section>
      <Section>
        <div className="grid gap-12 lg:grid-cols-[1fr_280px]">
          <article className="min-w-0 max-w-3xl">
            <Mdx source={w.body} />
          </article>
          <aside className="lg:sticky lg:top-28 lg:self-start">
            <dl className="card space-y-5 p-6 text-sm">
              <div>
                <dt className="font-mono text-xs uppercase tracking-wider text-subtle">Industry</dt>
                <dd className="mt-1 text-fg">{meta.industry}</dd>
              </div>
              {service && (
                <div>
                  <dt className="font-mono text-xs uppercase tracking-wider text-subtle">Service</dt>
                  <dd className="mt-1">
                    <Link href={`/services/${service.slug}`} className="text-accent hover:underline">{service.name}</Link>
                  </dd>
                </div>
              )}
              <div>
                <dt className="font-mono text-xs uppercase tracking-wider text-subtle">Typical timeline</dt>
                <dd className="mt-1 text-fg">{meta.timeline}</dd>
              </div>
              <div>
                <dt className="font-mono text-xs uppercase tracking-wider text-subtle">Stack</dt>
                <dd className="mt-2 flex flex-wrap gap-1.5">
                  {meta.stack.map((t) => (
                    <span key={t} className="rounded-full border border-line bg-surface-2 px-2.5 py-0.5 font-mono text-[11px] text-fg">{t}</span>
                  ))}
                </dd>
              </div>
            </dl>
            <Link href="/work" className="mt-5 inline-flex items-center gap-1.5 text-sm text-muted hover:text-fg">
              <Icon name="arrow" className="h-4 w-4 rotate-180" /> All demo projects
            </Link>
          </aside>
        </div>
      </Section>
      <CtaBand title="Want a version of this for your business?" />
    </>
  );
}
