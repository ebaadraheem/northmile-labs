import { PageHero, Section, SectionHeader } from "@/components/ui/Section";
import { Reveal } from "@/components/ui/Reveal";
import { Icon } from "@/components/ui/Icon";
import { ProcessTimeline } from "@/components/sections/ProcessTimeline";
import { CtaBand } from "@/components/sections/CtaBand";
import { clientProvides, communication } from "@/content/data/company";
import { buildMetadata } from "@/lib/seo";
import { site } from "@/config/site";

export const metadata = buildMetadata({
  title: "Our process",
  description:
    "How Northmile Labs works: discover, plan with a fixed quote, build in weekly sprints with demos, launch, then maintain and improve. Clear communication in US business hours.",
  path: "/process",
});

export default function ProcessPage() {
  return (
    <>
      <PageHero
        eyebrow="Process"
        title="A simple process, with no surprises."
        intro="Five steps from the first call to a system that keeps running. You see working software every week and you know the price before we start."
      />
      <Section>
        <div className="mx-auto max-w-4xl">
          <ProcessTimeline />
        </div>
      </Section>
      <section className="border-y border-line bg-bg-elev py-20 sm:py-24">
        <div className="container-x">
          <SectionHeader
            eyebrow="Communication"
            title="You always know what is happening."
            intro={`We overlap with your business hours, whether you're in the US, UK, Europe or the Gulf, and reply ${site.responseTime}.`}
          />
          <div className="mt-12 grid gap-4 sm:grid-cols-2 lg:grid-cols-4">
            {communication.map((c, i) => (
              <Reveal key={c.title} delay={i * 0.05} className="card p-6">
                <h3 className="font-semibold text-fg">{c.title}</h3>
                <p className="mt-2 text-sm leading-relaxed text-muted">{c.body}</p>
              </Reveal>
            ))}
          </div>
          <Reveal className="mt-6 flex flex-wrap items-center gap-x-6 gap-y-2 font-mono text-xs text-subtle">
            <span>Tools:</span>
            {["Slack or WhatsApp", "Google Meet or Zoom", "Shared project board (Linear, Trello or Notion)", "GitHub"].map((t) => (
              <span key={t} className="rounded-full border border-line px-3 py-1 text-muted">{t}</span>
            ))}
          </Reveal>
        </div>
      </section>
      <Section>
        <div className="grid gap-12 lg:grid-cols-2">
          <SectionHeader
            eyebrow="What we need from you"
            title="A little of your time, at the right moments."
            intro="Projects go fastest when decisions are quick. Here is what we will ask for."
          />
          <ul className="space-y-3">
            {clientProvides.map((c, i) => (
              <Reveal as="li" key={c} delay={i * 0.04} className="card flex gap-3 p-5 text-fg">
                <Icon name="check" className="mt-0.5 h-5 w-5 text-accent" /> {c}
              </Reveal>
            ))}
          </ul>
        </div>
      </Section>
      <CtaBand title="Start with step one: a free 20-minute call." />
    </>
  );
}
