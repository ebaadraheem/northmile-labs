"use client";

import { useMemo, useState } from "react";
import { CaseStudyCard } from "./CaseStudyCard";
import type { WorkMeta } from "@/lib/content";
import { cn } from "@/lib/utils";

export function WorkGrid({ items, serviceNames }: { items: WorkMeta[]; serviceNames: Record<string, string> }) {
  const filters = useMemo(() => {
    const set = new Set<string>();
    items.forEach((i) => set.add(i.service));
    return ["all", ...set];
  }, [items]);
  const [active, setActive] = useState("all");
  const shown = active === "all" ? items : items.filter((i) => i.service === active);

  return (
    <>
      <div role="group" aria-label="Filter demo projects by service" className="flex flex-wrap gap-2">
        {filters.map((f) => (
          <button
            key={f}
            type="button"
            aria-pressed={active === f}
            onClick={() => setActive(f)}
            className={cn(
              "rounded-full border px-4 py-2 text-sm transition-colors",
              active === f ? "border-accent bg-accent-soft text-fg" : "border-line text-muted hover:border-line-strong hover:text-fg",
            )}
          >
            {f === "all" ? "All projects" : serviceNames[f] ?? f}
          </button>
        ))}
      </div>
      <p className="sr-only" aria-live="polite">{shown.length} projects shown</p>
      <div className="mt-10 grid gap-5 md:grid-cols-2 lg:grid-cols-3">
        {shown.map((w) => (
          <CaseStudyCard key={w.slug} item={w} />
        ))}
      </div>
    </>
  );
}
