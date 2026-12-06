import { Icon } from "@/components/ui/Icon";

/** Accessible accordion using native <details>: keyboard and screen-reader friendly with zero JS. */
export function FaqAccordion({ items }: { items: { q: string; a: string }[] }) {
  return (
    <div className="divide-y divide-line rounded-2xl border border-line bg-surface">
      {items.map((f) => (
        <details key={f.q} className="group px-5 sm:px-6 [&_summary::-webkit-details-marker]:hidden">
          <summary className="flex cursor-pointer list-none items-center justify-between gap-6 py-5 text-left text-[15px] font-medium text-fg">
            {f.q}
            <span className="flex h-7 w-7 shrink-0 items-center justify-center rounded-full border border-line text-muted transition-transform duration-200 group-open:rotate-45 group-open:text-accent">
              <Icon name="x" className="h-3.5 w-3.5 rotate-45" />
            </span>
          </summary>
          <p className="-mt-1 pb-5 pr-10 text-[15px] leading-relaxed text-muted">{f.a}</p>
        </details>
      ))}
    </div>
  );
}
