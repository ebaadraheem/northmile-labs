import { PageHero, Section } from "@/components/ui/Section";
import { WorkGrid } from "@/components/sections/WorkGrid";
import { CtaBand } from "@/components/sections/CtaBand";
import { getAllWork } from "@/lib/content";
import { services } from "@/content/data/services";
import { buildMetadata } from "@/lib/seo";

export const metadata = buildMetadata({
  title: "Work & demo projects",
  description:
    "Example projects from Northmile Labs: an AI receptionist for a dental clinic, an e-commerce store with an AI shopping assistant, and an inventory and order tool for retail.",
  path: "/work",
});

export default function WorkPage() {
  const items = getAllWork().map((w) => w.meta);
  const serviceNames = Object.fromEntries(services.map((s) => [s.slug, s.name]));
  return (
    <>
      <PageHero
        eyebrow="Work"
        title="Projects that show how we build."
        intro="Each project walks through the problem, our approach and the architecture. They are labelled as demos and list expected outcomes, not client results."
      />
      <Section>
        <WorkGrid items={items} serviceNames={serviceNames} />
      </Section>
      <CtaBand title="Want something like this for your business?" />
    </>
  );
}
