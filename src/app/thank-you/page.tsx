import { ButtonLink } from "@/components/ui/Button";
import { Icon } from "@/components/ui/Icon";
import { buildMetadata } from "@/lib/seo";
import { site } from "@/config/site";
import { bookingHref } from "@/lib/links";

export const metadata = buildMetadata({
  title: "Thank you",
  description: "Thanks for getting in touch with Northmile Labs.",
  path: "/thank-you",
  noIndex: true,
});

export default function ThankYouPage() {
  return (
    <section className="relative overflow-hidden">
      <div className="bg-grid pointer-events-none absolute inset-0" aria-hidden />
      <div className="glow pointer-events-none absolute inset-x-0 top-0 h-[420px]" aria-hidden />
      <div className="container-x relative flex min-h-[80dvh] flex-col items-center justify-center py-32 text-center">
        <span className="flex h-14 w-14 items-center justify-center rounded-full border border-accent/40 bg-accent-soft text-accent">
          <Icon name="check" className="h-7 w-7" strokeWidth={2} />
        </span>
        <h1 className="mt-6 text-4xl font-semibold tracking-tight text-fg sm:text-5xl">Thanks, we&apos;ve got it.</h1>
        <p className="mt-4 max-w-lg text-lg text-muted">
          We&apos;ll reply {site.responseTime}. If it&apos;s urgent, book a call and we&apos;ll talk sooner.
        </p>
        <div className="mt-9 flex flex-col gap-3 sm:flex-row">
          <ButtonLink href={bookingHref()} arrow>Book a free 20-minute call</ButtonLink>
          <ButtonLink href="/insights" variant="secondary">Read our insights</ButtonLink>
        </div>
      </div>
    </section>
  );
}
