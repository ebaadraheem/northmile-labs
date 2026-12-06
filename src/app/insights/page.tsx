import Link from "next/link";
import { PageHero, Section } from "@/components/ui/Section";
import { Reveal } from "@/components/ui/Reveal";
import { Icon } from "@/components/ui/Icon";
import { CtaBand } from "@/components/sections/CtaBand";
import { getAllPosts } from "@/lib/content";
import { buildMetadata } from "@/lib/seo";
import { formatDate } from "@/lib/utils";

export const metadata = buildMetadata({
  title: "Insights",
  description: "Plain-English articles on AI agents, websites, apps and software maintenance for small and mid-sized businesses.",
  path: "/insights",
});

export default function InsightsPage() {
  const posts = getAllPosts();
  return (
    <>
      <PageHero
        eyebrow="Insights"
        title="Plain-English guides for busy business owners."
        intro="What AI agents can really do, what software actually costs, and how to choose. No jargon, no hype."
      />
      <Section>
        <ul className="grid gap-5 md:grid-cols-2 lg:grid-cols-3">
          {posts.map(({ meta }, i) => (
            <Reveal as="li" key={meta.slug} delay={i * 0.05}>
              <Link href={`/insights/${meta.slug}`} className="card card-hover group flex h-full flex-col p-6 sm:p-7">
                <p className="font-mono text-xs text-subtle">
                  <time dateTime={meta.date}>{formatDate(meta.date)}</time> · {meta.readingTime}
                </p>
                <h2 className="mt-4 text-xl font-semibold tracking-tight text-fg">{meta.title}</h2>
                <p className="mt-3 flex-1 text-sm leading-relaxed text-muted">{meta.description}</p>
                <span className="mt-6 inline-flex items-center gap-1.5 text-sm font-medium text-accent">
                  Read article <Icon name="arrow" className="h-4 w-4 transition-transform group-hover:translate-x-0.5" />
                </span>
              </Link>
            </Reveal>
          ))}
        </ul>
      </Section>
      <CtaBand />
    </>
  );
}
