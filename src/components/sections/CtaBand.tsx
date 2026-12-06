import { ButtonLink } from "@/components/ui/Button";
import { Reveal } from "@/components/ui/Reveal";
import { bookingHref } from "@/lib/links";
import { site } from "@/config/site";

export function CtaBand({
  title = "Tell us what is slowing your business down.",
  body = `Book a free 20-minute call. You will get honest advice on what to build first, and a fixed quote if we are a good fit. We reply ${site.responseTime}.`,
  secondary = { href: "/start-a-project", label: "Send a project brief" },
}: {
  title?: string;
  body?: string;
  secondary?: { href: string; label: string };
}) {
  return (
    <section className="py-20 sm:py-24">
      <div className="container-x">
        <Reveal>
          <div className="noise card relative overflow-hidden px-6 py-14 text-center sm:px-12 sm:py-16">
            <div className="glow pointer-events-none absolute inset-0" aria-hidden />
            <div className="bg-grid pointer-events-none absolute inset-0 opacity-70" aria-hidden />
            <div className="relative mx-auto max-w-2xl">
              <p className="eyebrow">Start here</p>
              <h2 className="mt-4 text-balance text-3xl font-semibold tracking-tight text-fg sm:text-4xl">{title}</h2>
              <p className="mx-auto mt-4 max-w-xl text-pretty text-muted">{body}</p>
              <div className="mt-8 flex flex-col justify-center gap-3 sm:flex-row">
                <ButtonLink href={bookingHref()} size="lg" arrow>
                  Book a free 20-minute call
                </ButtonLink>
                <ButtonLink href={secondary.href} size="lg" variant="secondary">
                  {secondary.label}
                </ButtonLink>
              </div>
            </div>
          </div>
        </Reveal>
      </div>
    </section>
  );
}
