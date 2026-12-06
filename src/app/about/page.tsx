import { PageHero, Section, SectionHeader } from "@/components/ui/Section";
import { Reveal } from "@/components/ui/Reveal";
import { Icon } from "@/components/ui/Icon";
import { ButtonLink } from "@/components/ui/Button";
import { CtaBand } from "@/components/sections/CtaBand";
import { values } from "@/content/data/company";
import { founder, papers, site } from "@/config/site";
import { buildMetadata } from "@/lib/seo";
import { isUnfilled } from "@/lib/utils";
import { JsonLd } from "@/components/ui/JsonLd";

export const metadata = buildMetadata({
  title: "About Northmile Labs",
  description:
    "Northmile Labs is a founder-led software and AI agency based in Pakistan, working in your time zone. Meet founder Ebaad Raheem, software engineer and AI researcher.",
  path: "/about",
});

const personJsonLd = {
  "@context": "https://schema.org",
  "@type": "Person",
  name: founder.name,
  jobTitle: founder.role,
  worksFor: { "@type": "Organization", name: site.name },
  sameAs: [founder.github, founder.linkedin].filter((v) => !isUnfilled(v)),
};

export default function AboutPage() {
  return (
    <>
      <JsonLd data={personJsonLd} />
      <PageHero
        eyebrow="About"
        title="We go the extra mile, so you don't have to."
        intro="Northmile Labs is a compact, founder-led software and AI agency. We build websites, apps and AI agents for small and mid-sized businesses in the US, UK, Europe and the Gulf, then we stay to keep them running."
      />

      <Section>
        <div className="grid gap-12 lg:grid-cols-2">
          <SectionHeader eyebrow="The name" title="North for direction. The mile for finishing well." />
          <Reveal className="space-y-5 text-lg leading-relaxed text-muted">
            <p>
              Plenty of agencies build something, hand it over and disappear. The problems usually start a few weeks later:
              a form stops sending, an integration changes, nobody knows how to update the site.
            </p>
            <p>
              <span className="text-fg">North</span> is about a clear direction: agreeing what success looks like before
              writing any code. <span className="text-fg">The mile</span> is the extra mile: launching properly, training
              your team, and looking after the system every month afterwards.
            </p>
            <p>That is why maintenance and support are part of every engagement, not an upsell.</p>
          </Reveal>
        </div>
      </Section>

      {/* <section className="border-y border-line bg-bg-elev py-20 sm:py-28">
        <div className="container-x grid gap-12 lg:grid-cols-[320px_1fr] lg:gap-16">
          <Reveal>
            <div className="card relative aspect-[4/5] overflow-hidden">
              <div className="bg-grid absolute inset-0" aria-hidden />
              <div className="glow absolute inset-0" aria-hidden />
              {founder.photo ? (
                // eslint-disable-next-line @next/next/no-img-element
                <img src={founder.photo} alt={`${founder.name}, ${founder.role}`} className="absolute inset-0 h-full w-full object-cover" />
              ) : (
                <div className="absolute inset-0 flex items-center justify-center">
                  <span className="font-mono text-6xl font-semibold text-accent" aria-hidden>ER</span>
                </div>
              )}
            </div>
            <div className="mt-5">
              <p className="text-lg font-semibold text-fg">{founder.name}</p>
              <p className="text-sm text-muted">{founder.role}</p>
              <div className="mt-3 flex gap-2">
                {!isUnfilled(founder.linkedin) && (
                  <a href={founder.linkedin} target="_blank" rel="noopener noreferrer" aria-label={`${founder.name} on LinkedIn`} className="inline-flex h-9 w-9 items-center justify-center rounded-full border border-line text-muted hover:text-accent">
                    <Icon name="linkedin" className="h-4 w-4" />
                  </a>
                )}
                <a href={founder.github} target="_blank" rel="noopener noreferrer" aria-label={`${founder.name} on GitHub`} className="inline-flex h-9 w-9 items-center justify-center rounded-full border border-line text-muted hover:text-accent">
                  <Icon name="github" className="h-4 w-4" />
                </a>
              </div>
            </div>
          </Reveal>
          <div>
            <SectionHeader eyebrow="Founder" title="Built by an engineer who researches how AI agents fail." />
            <Reveal className="mt-8 space-y-5 leading-relaxed text-muted">
              <p>
                {founder.name} is a software engineer and AI researcher. As a software engineer for a Swiss company, he
                designed agentic AI workflows with LangGraph and LangChain and built a production web and mobile platform on
                Microsoft Azure. Before that, he built LLM-based conversational agents for client products and shipped a
                point-of-sale system and a client marketing website.
              </p>
              <p>
                Alongside client work, Ebaad researches large language model agents: how they remember information across
                long conversations, what different memory designs really cost to run, and how reliable smaller models stay
                when they are given misleading information. Two of his papers on these topics are currently under peer
                review.
              </p>
              <p>
                That research shapes how we build. When we put an AI agent in front of your customers, we have already
                thought hard about where it can go wrong, and we test for it.
              </p>
            </Reveal>
            <ul className="mt-8 grid gap-3 sm:grid-cols-2">
              {founder.credentials.map((c) => (
                <li key={c} className="flex gap-2.5 text-sm text-fg">
                  <Icon name="check" className="mt-0.5 h-4 w-4 text-accent" /> {c}
                </li>
              ))}
            </ul>
          </div>
        </div>
      </section> */}

      <Section>
        <SectionHeader
          eyebrow="Research"
          title="Research that makes our AI agents more reliable."
          intro="Both papers are under peer review. Preprints are linked below."
        />
        <div className="grid gap-5 md:grid-cols-2">
          {papers.map((p, i) => (
            <Reveal key={p.title} delay={i * 0.05} className="card flex flex-col p-6 sm:p-7">
              <div className="flex items-center justify-between gap-3">
                <span className="font-mono text-xs text-accent">{p.topic}</span>
                <span className="rounded-full border border-line px-2.5 py-0.5 font-mono text-[11px] text-muted">{p.status}</span>
              </div>
              <h3 className="mt-4 text-lg font-semibold leading-snug text-fg">{p.title}</h3>
              <p className="mt-3 flex-1 text-sm leading-relaxed text-muted">{p.summary}</p>
              {isUnfilled(p.link) ? (
                <span className="placeholder-tag mt-5 self-start text-xs">{p.link}</span>
              ) : (
                <a href={p.link} target="_blank" rel="noopener noreferrer" className="mt-5 inline-flex items-center gap-1.5 text-sm font-medium text-accent hover:underline">
                  Read the preprint <Icon name="external" className="h-4 w-4" />
                </a>
              )}
            </Reveal>
          ))}
        </div>
      </Section>

      <section className="border-y border-line bg-bg-elev py-20 sm:py-24">
        <div className="container-x">
          <SectionHeader eyebrow="Values" title="How we work." />
          <div className="mt-12 grid gap-4 sm:grid-cols-2 lg:grid-cols-4">
            {values.map((v, i) => (
              <Reveal key={v.title} delay={i * 0.05} className="card p-6">
                <h3 className="font-semibold text-fg">{v.title}</h3>
                <p className="mt-2 text-sm leading-relaxed text-muted">{v.body}</p>
              </Reveal>
            ))}
          </div>
        </div>
      </section>

         <Section>
        <div className="grid gap-12 lg:grid-cols-2 lg:items-center">
          <SectionHeader
            eyebrow="Remote, on your clock"
            title="Based in Pakistan. Working in your time zone."
            intro="We overlap with your business hours, so calls, replies and launches happen during your day. At the start of each project we agree a daily overlap window that suits you, whether you're in the US, UK, Europe or the Gulf."
          />
          <Reveal className="grid gap-3">
            {[
              { icon: "clock" as const, t: "Overlap with your business hours", d: "Daily window agreed at kickoff" },
              { icon: "mail" as const, t: `Reply ${site.responseTime}`, d: "Email, Slack or WhatsApp" },
              { icon: "calendar" as const, t: "Weekly demo call", d: "Video call at a time that suits you" },
              { icon: "globe" as const, t: "US · UK · Europe · Gulf", d: "Where our clients are" },
            ].map((r) => (
              <div key={r.t} className="card flex items-center gap-4 p-5">
                <Icon name={r.icon} className="h-5 w-5 text-accent" />
                <div>
                  <p className="font-medium text-fg">{r.t}</p>
                  <p className="text-sm text-muted">{r.d}</p>
                </div>
              </div>
            ))}
          </Reveal>
        </div>
        <Reveal className="mt-12">
          <ButtonLink href="/process" variant="secondary" arrow>See how we work</ButtonLink>
        </Reveal>
      </Section>

      <CtaBand />
    </>
  );
}
