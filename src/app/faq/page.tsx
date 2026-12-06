import { PageHero, Section } from "@/components/ui/Section";
import { FaqAccordion } from "@/components/sections/FaqAccordion";
import { CtaBand } from "@/components/sections/CtaBand";
import { JsonLd } from "@/components/ui/JsonLd";
import { faqCategories, faqs } from "@/content/data/faqs";
import { buildMetadata } from "@/lib/seo";
import { faqJsonLd } from "@/lib/jsonld";

export const metadata = buildMetadata({
  title: "Frequently asked questions",
  description:
    "Answers about Northmile Labs pricing, timelines, code ownership, time zones, communication, payment, NDAs, maintenance, hosting, revisions and life after launch.",
  path: "/faq",
});

const slug = (s: string) => s.toLowerCase().replace(/[^a-z]+/g, "-");

export default function FaqPage() {
  return (
    <>
      <JsonLd data={faqJsonLd(faqs)} />
      <PageHero eyebrow="FAQ" title="Straight answers to common questions." intro="Can't find what you need? Ask us directly. We reply within 1 business day." />
      <Section>
        <div className="grid gap-12 lg:grid-cols-[220px_1fr]">
          <nav aria-label="FAQ categories" className="lg:sticky lg:top-28 lg:self-start">
            <ul className="flex flex-wrap gap-2 lg:flex-col lg:gap-1">
              {faqCategories.map((c) => (
                <li key={c}>
                  <a href={`#${slug(c)}`} className="block rounded-full border border-line px-3 py-1.5 text-sm text-muted hover:text-fg lg:rounded-lg lg:border-0 lg:px-3">
                    {c}
                  </a>
                </li>
              ))}
            </ul>
          </nav>
          <div className="space-y-12">
            {faqCategories.map((c) => (
              <section key={c} id={slug(c)} aria-labelledby={`${slug(c)}-h`}>
                <h2 id={`${slug(c)}-h`} className="mb-5 text-xl font-semibold text-fg">{c}</h2>
                <FaqAccordion items={faqs.filter((f) => f.category === c)} />
              </section>
            ))}
          </div>
        </div>
      </Section>
      <CtaBand title="Still have a question? Ask us directly." />
    </>
  );
}
