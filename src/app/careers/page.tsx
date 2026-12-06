import { PageHero, Section, SectionHeader } from "@/components/ui/Section";
import { Reveal } from "@/components/ui/Reveal";
import { Icon } from "@/components/ui/Icon";
import { SmartForm } from "@/components/forms/SmartForm";
import { careersFields } from "@/components/forms/forms";
import { buildMetadata } from "@/lib/seo";

export const metadata = buildMetadata({
  title: "Careers",
  description: "Northmile Labs works with trusted freelance specialists in engineering, AI, design and content. Apply to join our network.",
  path: "/careers",
});

export default function CareersPage() {
  return (
    <>
      <PageHero
        eyebrow="Careers"
        title="Work with us as a freelance specialist."
        intro="We are a small core team. When a project needs extra hands, such as a designer, a mobile specialist or a content writer, we bring in trusted freelancers. If you do careful work and communicate clearly, we would like to hear from you."
      />
      <Section>
        <div className="grid gap-12 lg:grid-cols-[1fr_1.4fr]">
          <div>
            <SectionHeader eyebrow="What we look for" title="Craft, clarity and reliability." />
            <ul className="mt-8 space-y-3">
              {[
                "Work you can show: a portfolio, GitHub or shipped products",
                "Clear written English and reliable communication",
                "Some overlap with client time zones (US, UK, Europe or the Gulf)",
                "Care for the details users notice, and the ones they don't",
                "Paid fairly and on time, per project or by the hour",
              ].map((t) => (
                <li key={t} className="flex gap-3 text-fg">
                  <Icon name="check" className="mt-0.5 h-5 w-5 text-accent" /> {t}
                </li>
              ))}
            </ul>
          </div>
          <Reveal className="card p-6 sm:p-8">
            <h2 className="mb-6 text-xl font-semibold text-fg">Apply</h2>
            <SmartForm formName="careers" fields={careersFields} submitLabel="Send application" />
          </Reveal>
        </div>
      </Section>
    </>
  );
}
