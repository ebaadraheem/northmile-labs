import Link from "next/link";
import { ButtonLink } from "@/components/ui/Button";

export const metadata = { title: "Page not found", robots: { index: false } };

export default function NotFound() {
  return (
    <section className="relative overflow-hidden">
      <div className="bg-grid pointer-events-none absolute inset-0" aria-hidden />
      <div className="container-x relative flex min-h-[80dvh] flex-col items-center justify-center py-32 text-center">
        <p className="font-mono text-sm text-accent">404 · off the map</p>
        <h1 className="mt-4 text-4xl font-semibold tracking-tight text-fg sm:text-5xl">This page took a wrong turn.</h1>
        <p className="mt-4 max-w-md text-lg text-muted">
          The page you&apos;re looking for doesn&apos;t exist or has moved. Let&apos;s get you back on route.
        </p>
        <div className="mt-9 flex flex-col gap-3 sm:flex-row">
          <ButtonLink href="/" arrow>Back to home</ButtonLink>
          <ButtonLink href="/contact" variant="secondary">Contact us</ButtonLink>
        </div>
        <ul className="mt-12 flex flex-wrap justify-center gap-x-6 gap-y-2 text-sm text-muted">
          {[["/services", "Services"], ["/work", "Work"], ["/pricing", "Pricing"], ["/faq", "FAQ"]].map(([h, l]) => (
            <li key={h}><Link href={h} className="hover:text-fg">{l}</Link></li>
          ))}
        </ul>
      </div>
    </section>
  );
}
