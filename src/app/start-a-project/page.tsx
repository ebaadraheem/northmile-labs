import { PageHero, Section } from "@/components/ui/Section";
import { Reveal } from "@/components/ui/Reveal";
import { Icon } from "@/components/ui/Icon";
import { SmartForm } from "@/components/forms/SmartForm";
import { briefFields } from "@/components/forms/forms";
import { buildMetadata } from "@/lib/seo";

export const metadata = buildMetadata({
  title: "Start a project",
  description: "Send Northmile Labs a short project brief. We reply within 1 business day with questions or a time for a discovery call, then a fixed written quote.",
  path: "/start-a-project",
});

const next = [
  { t: "We read your brief", d: "Within 1 business day, we reply with questions or a time to talk." },
  { t: "Discovery call", d: "A 20–45 minute call to understand the details." },
  { t: "Fixed written quote", d: "Scope, timeline and price within 3–5 business days." },
];

export default function StartProjectPage() {
  return (
    <>
      <PageHero
        eyebrow="Start a project"
        title="Tell us what you want to build."
        intro="The more context you share, the more useful our first reply will be. It takes about five minutes."
      />
      <Section>
        <div className="grid gap-12 lg:grid-cols-[1.6fr_1fr]">
          <Reveal className="card p-6 sm:p-8">
            <SmartForm
              formName="project-brief"
              fields={briefFields}
              submitLabel="Send project brief"
              prefillFromQuery={{ service: "service", plan: "plan" }}
            />
          </Reveal>
          <aside className="space-y-4 lg:sticky lg:top-28 lg:self-start">
            <p className="eyebrow">What happens next</p>
            <ol className="space-y-3">
              {next.map((n, i) => (
                <li key={n.t} className="card flex gap-4 p-5">
                  <span className="flex h-8 w-8 shrink-0 items-center justify-center rounded-full border border-accent/40 font-mono text-xs text-accent">{i + 1}</span>
                  <span>
                    <span className="block font-medium text-fg">{n.t}</span>
                    <span className="mt-1 block text-sm text-muted">{n.d}</span>
                  </span>
                </li>
              ))}
            </ol>
            <p className="flex gap-2.5 rounded-xl border border-line p-4 text-sm text-muted">
              <Icon name="shield" className="mt-0.5 h-4 w-4 text-accent" />
              Happy to sign your NDA before we discuss details.
            </p>
          </aside>
        </div>
      </Section>
    </>
  );
}
