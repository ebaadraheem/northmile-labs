import { PageHero, Section, SectionHeader } from "@/components/ui/Section";
import { Reveal } from "@/components/ui/Reveal";
import { Icon } from "@/components/ui/Icon";
import { Ph } from "@/components/ui/Ph";
import { AiAgentPlanCard, ComparisonTable, PricingCards } from "@/components/sections/PricingTable";
import { FaqAccordion } from "@/components/sections/FaqAccordion";
import { CtaBand } from "@/components/sections/CtaBand";
import { JsonLd } from "@/components/ui/JsonLd";
import { faqs } from "@/content/data/faqs";
import { pricing } from "@/config/site";
import { buildMetadata } from "@/lib/seo";
import { faqJsonLd } from "@/lib/jsonld";

export const metadata = buildMetadata({
  title: "Pricing & engagement models",
  description:
    "Northmile Labs engagement models: Launch (fixed-price project), Growth (project plus monthly retainer), Partner (dedicated monthly team) and an AI agent setup plus monthly plan. Every project gets a fixed written quote.",
  path: "/pricing",
});

const pricingFaqs = faqs.filter((f) => f.category === "Pricing & payment");

export default function PricingPage() {
  return (
    <>
      <JsonLd data={faqJsonLd(pricingFaqs)} />
      <PageHero
        eyebrow="Pricing"
        title="Clear starting points. A fixed quote every time."
        intro="Choose how you want to work with us. After a free discovery call, you get a written scope and a fixed price before any work starts."
      />
      <Section>
        <PricingCards />
        <Reveal className="mt-6 flex items-start gap-3 rounded-xl border border-line bg-surface p-5 text-sm text-muted">
          <Icon name="shield" className="mt-0.5 h-5 w-5 text-accent" />
          <p>
            <span className="font-medium text-fg">Every project gets a fixed written quote.</span> Prices above are starting
            points. Your quote depends on scope and is agreed in writing before we begin. Anything new you ask for later is
            quoted separately first.
          </p>
        </Reveal>
      </Section>
      <Section className="pt-0 sm:pt-0">
        <AiAgentPlanCard />
      </Section>
      <Section className="pt-0 sm:pt-0">
        <SectionHeader eyebrow="Compare" title="What each model includes." />
        <div className="mt-10">
          <ComparisonTable />
        </div>
        <div className="mt-8 grid gap-4 sm:grid-cols-2">
          <div className="card p-6">
            <p className="font-semibold text-fg">Maintenance-only plan</p>
            <p className="mt-2 text-sm text-muted">
              For sites and apps we did not build. Starts with a one-week audit. Starting at $<Ph value={pricing.maintenanceMonthly} />/month.
            </p>
          </div>
          <div className="card p-6">
            <p className="font-semibold text-fg">Social media management</p>
            <p className="mt-2 text-sm text-muted">
              Planning, design, posting, replies and a monthly report. Starting at $<Ph value={pricing.socialMonthly} />/month.
            </p>
          </div>
        </div>
      </Section>
      <Section className="pt-0 sm:pt-0">
        <div className="grid gap-12 lg:grid-cols-[1fr_1.6fr]">
          <SectionHeader eyebrow="Pricing FAQ" title="Money questions, answered." />
          <FaqAccordion items={pricingFaqs} />
        </div>
      </Section>
      <CtaBand title="Get a fixed quote for your project." />
    </>
  );
}
