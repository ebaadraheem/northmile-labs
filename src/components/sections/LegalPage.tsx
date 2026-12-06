import { Section } from "@/components/ui/Section";
import { Mdx } from "@/components/ui/Mdx";
import { getLegal } from "@/lib/content";

export function LegalPage({ slug }: { slug: "privacy" | "terms" | "cookies" }) {
  const { meta, body } = getLegal(slug);
  return (
    <>
      <section className="border-b border-line">
        <div className="container-x max-w-3xl pb-12 pt-32 sm:pt-40">
          <p className="eyebrow">Legal</p>
          <h1 className="mt-4 text-4xl font-semibold tracking-tight text-fg sm:text-5xl">{meta.title}</h1>
        </div>
      </section>
      <Section>
        <article className="mx-auto max-w-3xl">
          <Mdx source={body} />
        </article>
      </Section>
    </>
  );
}
