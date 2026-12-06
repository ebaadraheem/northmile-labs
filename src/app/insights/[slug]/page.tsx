import { notFound } from "next/navigation";
import Link from "next/link";
import type { Metadata } from "next";
import { Section } from "@/components/ui/Section";
import { Mdx } from "@/components/ui/Mdx";
import { Breadcrumbs } from "@/components/ui/Breadcrumbs";
import { JsonLd } from "@/components/ui/JsonLd";
import { Icon } from "@/components/ui/Icon";
import { CtaBand } from "@/components/sections/CtaBand";
import { getAllPosts, getPost } from "@/lib/content";
import { buildMetadata } from "@/lib/seo";
import { articleJsonLd } from "@/lib/jsonld";
import { formatDate } from "@/lib/utils";
import { founder } from "@/config/site";

type Props = { params: Promise<{ slug: string }> };
export function generateStaticParams() {
  return getAllPosts().map((p) => ({ slug: p.meta.slug }));
}
export const dynamicParams = false;

export async function generateMetadata({ params }: Props): Promise<Metadata> {
  const p = getPost((await params).slug);
  if (!p) return {};
  return buildMetadata({
    title: p.meta.title,
    description: p.meta.description,
    path: `/insights/${p.meta.slug}`,
    type: "article",
    publishedTime: p.meta.date,
  });
}

export default async function PostPage({ params }: Props) {
  const p = getPost((await params).slug);
  if (!p) notFound();
  const { meta } = p;
  const path = `/insights/${meta.slug}`;
  const more = getAllPosts().filter((x) => x.meta.slug !== meta.slug).slice(0, 2);
  return (
    <>
      <JsonLd data={articleJsonLd({ title: meta.title, description: meta.description, path, date: meta.date, author: meta.author, image: `${path}/opengraph-image` })} />
      <section className="relative overflow-hidden border-b border-line">
        <div className="bg-grid pointer-events-none absolute inset-0" aria-hidden />
        <div className="container-x relative max-w-3xl pb-14 pt-32 sm:pt-40">
          <Breadcrumbs items={[{ name: "Insights", path: "/insights" }, { name: meta.title, path }]} />
          <h1 className="text-balance text-4xl font-semibold tracking-tight text-fg sm:text-5xl">{meta.title}</h1>
          <p className="mt-5 text-lg text-muted">{meta.description}</p>
          <p className="mt-6 font-mono text-xs text-subtle">
            By {meta.author ?? founder.name} · <time dateTime={meta.date}>{formatDate(meta.date)}</time> · {meta.readingTime}
          </p>
        </div>
      </section>
      <Section>
        <article className="mx-auto max-w-3xl">
          <Mdx source={p.body} />
        </article>
        {more.length > 0 && (
          <div className="mx-auto mt-16 max-w-3xl border-t border-line pt-10">
            <p className="eyebrow">Keep reading</p>
            <ul className="mt-5 grid gap-4 sm:grid-cols-2">
              {more.map(({ meta: m }) => (
                <li key={m.slug}>
                  <Link href={`/insights/${m.slug}`} className="card card-hover group block h-full p-5">
                    <span className="font-medium text-fg">{m.title}</span>
                    <span className="mt-3 flex items-center gap-1.5 text-sm text-accent">
                      Read <Icon name="arrow" className="h-4 w-4" />
                    </span>
                  </Link>
                </li>
              ))}
            </ul>
          </div>
        )}
      </Section>
      <CtaBand />
    </>
  );
}
