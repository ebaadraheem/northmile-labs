import Link from "next/link";
import { PageHero, Section } from "@/components/ui/Section";
import { Reveal } from "@/components/ui/Reveal";
import { Icon } from "@/components/ui/Icon";
import { CtaBand } from "@/components/sections/CtaBand";
import { industries } from "@/content/data/industries";
import { buildMetadata } from "@/lib/seo";

export const metadata = buildMetadata({
  title: "Industries we serve",
  description:
    "Software and AI agents for e-commerce and retail, clinics and healthcare practices, home services, real estate, restaurants and hospitality, and professional services.",
  path: "/industries",
});

export default function IndustriesPage() {
  return (
    <>
      <PageHero
        eyebrow="Industries"
        title="Built for businesses that run on customer enquiries."
        intro="We focus on industries where a faster reply, a smoother booking or a cleaner back office turns straight into revenue and time saved."
      />
      <Section>
        <div className="grid gap-6">
          {industries.map((ind, i) => (
            <Reveal key={ind.slug} delay={0.03 * i}>
              <article id={ind.slug} className="card grid gap-8 p-6 sm:p-8 lg:grid-cols-[1fr_1.5fr]">
                <div>
                  <span className="flex h-11 w-11 items-center justify-center rounded-xl border border-line bg-surface-2 text-accent">
                    <Icon name={ind.icon} />
                  </span>
                  <h2 className="mt-5 text-2xl font-semibold tracking-tight text-fg">{ind.name}</h2>
                  <p className="mt-2 text-muted">{ind.summary}</p>
                  <p className="mt-6 text-xs font-mono uppercase tracking-wider text-subtle">Typical problems</p>
                  <ul className="mt-3 space-y-2">
                    {ind.problems.map((p) => (
                      <li key={p} className="flex gap-2.5 text-sm text-muted">
                        <span className="mt-2 h-1 w-1 shrink-0 rounded-full bg-subtle" /> {p}
                      </li>
                    ))}
                  </ul>
                </div>
                <div className="flex flex-col">
                  <p className="text-xs font-mono uppercase tracking-wider text-subtle">What we build</p>
                  <ul className="mt-3 grid flex-1 gap-3">
                    {ind.solutions.map((s) => (
                      <li key={s.title}>
                        <Link href={`/services/${s.service}`} className="group block rounded-xl border border-line bg-surface-2/50 p-4 transition-colors hover:border-accent/50">
                          <span className="flex items-center gap-2 font-medium text-fg">
                            {s.title}
                            <Icon name="arrow" className="h-4 w-4 text-accent transition-transform group-hover:translate-x-0.5" />
                          </span>
                          <span className="mt-1 block text-sm text-muted">{s.body}</span>
                        </Link>
                      </li>
                    ))}
                  </ul>
                  {ind.note && (
                    <p className="mt-4 rounded-xl border border-accent/30 bg-accent-soft p-4 text-sm leading-relaxed text-fg">
                      <span className="font-medium">Patient data: </span>
                      {ind.note}
                    </p>
                  )}
                  <Link href={`/industries/${ind.slug}`} className="mt-5 inline-flex items-center gap-1.5 self-start text-sm font-medium text-accent hover:underline">
                    More on {ind.name.toLowerCase()} <Icon name="arrow" className="h-4 w-4" />
                  </Link>
                </div>
              </article>
            </Reveal>
          ))}
        </div>
      </Section>
      <CtaBand title="Don't see your industry? Tell us how your business works." />
    </>
  );
}
