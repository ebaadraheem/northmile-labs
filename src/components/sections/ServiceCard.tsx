import Link from "next/link";
import { Icon } from "@/components/ui/Icon";
import type { Service } from "@/content/data/services";

export function ServiceCard({ service, featured }: { service: Service; featured?: boolean }) {
  return (
    <Link
      href={`/services/${service.slug}`}
      className="card card-hover group flex h-full flex-col p-6"
    >
      <span className="flex h-11 w-11 items-center justify-center rounded-xl border border-line bg-surface-2 text-accent">
        <Icon name={service.icon} />
      </span>
      <h3 className="mt-5 text-lg font-semibold tracking-tight text-fg">{service.name}</h3>
      <p className="mt-2 flex-1 text-sm leading-relaxed text-muted">{service.short}</p>
      <span className="mt-6 inline-flex items-center gap-1.5 text-sm font-medium text-accent">
        {featured ? "See how it works" : "Learn more"}
        <Icon name="arrow" className="h-4 w-4 transition-transform group-hover:translate-x-0.5" />
      </span>
    </Link>
  );
}
