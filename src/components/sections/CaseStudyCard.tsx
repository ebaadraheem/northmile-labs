import Link from "next/link";
import Image from "next/image";
import { Icon } from "@/components/ui/Icon";
import type { WorkMeta } from "@/lib/content";

export function DemoBadge() {
  return (
    <span className="inline-flex items-center gap-1.5 rounded-full border border-amber-500/40 bg-amber-50 px-2.5 py-0.5 font-mono text-[11px] uppercase tracking-wider text-amber-800 shadow-sm dark:bg-[#2a1d08] dark:text-amber-300">
      Demo project
    </span>
  );
}

export function CaseStudyCard({ item }: { item: WorkMeta }) {
  return (
    <Link href={`/work/${item.slug}`} className="card card-hover group flex h-full flex-col overflow-hidden">
      <div className="relative aspect-[16/10] overflow-hidden border-b border-line bg-surface-2">
        {item.image ? (
          <Image
            src={item.image}
            alt=""
            fill
            sizes="(min-width: 1024px) 380px, (min-width: 768px) 50vw, 100vw"
            className="object-cover object-left-top transition-transform duration-500 group-hover:scale-[1.02]"
          />
        ) : (
          <>
            <div className="bg-grid absolute inset-0" aria-hidden />
            <CoverArt kind={item.cover} />
          </>
        )}
        {item.demo !== false && (
          <div className="absolute left-4 top-4">
            {/* <DemoBadge /> */}
          </div>
        )}
      </div>
      <div className="flex flex-1 flex-col p-6">
        <p className="font-mono text-xs text-subtle">{item.industry}</p>
        <h3 className="mt-2 text-lg font-semibold tracking-tight text-fg">{item.title}</h3>
        <p className="mt-2 flex-1 text-sm leading-relaxed text-muted">{item.summary}</p>
        <ul className="mt-5 flex flex-wrap gap-1.5">
          {item.tags.slice(0, 4).map((t) => (
            <li key={t} className="rounded-full border border-line px-2.5 py-0.5 text-xs text-muted">
              {t}
            </li>
          ))}
        </ul>
        <span className="mt-6 inline-flex items-center gap-1.5 text-sm font-medium text-accent">
          Read the case study <Icon name="arrow" className="h-4 w-4 transition-transform group-hover:translate-x-0.5" />
        </span>
      </div>
    </Link>
  );
}

/** Lightweight SVG cover illustrations, so demos don't need stock screenshots. */
function CoverArt({ kind }: { kind: string }) {
  if (kind === "receptionist")
    return (
      <svg viewBox="0 0 320 200" className="absolute inset-0 h-full w-full" aria-hidden>
        <g className="fill-surface stroke-line-strong">
          <rect x="40" y="46" width="170" height="34" rx="12" />
          <rect x="110" y="92" width="170" height="34" rx="12" />
          <rect x="40" y="138" width="140" height="34" rx="12" />
        </g>
        <rect x="110" y="92" width="170" height="34" rx="12" className="fill-accent-soft stroke-accent" />
        <g className="fill-muted" opacity=".55">
          <rect x="54" y="60" width="110" height="6" rx="3" />
          <rect x="54" y="152" width="90" height="6" rx="3" />
        </g>
        <rect x="124" y="106" width="120" height="6" rx="3" className="fill-accent" />
        <circle cx="262" cy="60" r="14" className="fill-accent" />
        <path d="M256 60l4 4 8-8" className="stroke-accent-fg" strokeWidth="2.5" fill="none" strokeLinecap="round" />
      </svg>
    );
  if (kind === "shop")
    return (
      <svg viewBox="0 0 320 200" className="absolute inset-0 h-full w-full" aria-hidden>
        {[0, 1, 2].map((i) => (
          <g key={i}>
            <rect x={36 + i * 86} y="40" width="74" height="96" rx="10" className="fill-surface stroke-line-strong" />
            <rect x={44 + i * 86} y="48" width="58" height="46" rx="6" className={i === 1 ? "fill-accent-soft" : "fill-surface-2"} />
            <rect x={44 + i * 86} y="104" width="44" height="5" rx="2.5" className="fill-muted" opacity=".5" />
            <rect x={44 + i * 86} y="116" width="26" height="5" rx="2.5" className="fill-accent" />
          </g>
        ))}
        <rect x="150" y="146" width="140" height="34" rx="12" className="fill-surface stroke-accent" />
        <circle cx="168" cy="163" r="7" className="fill-accent" />
        <rect x="182" y="160" width="90" height="6" rx="3" className="fill-muted" opacity=".55" />
      </svg>
    );
  return (
    <svg viewBox="0 0 320 200" className="absolute inset-0 h-full w-full" aria-hidden>
      <rect x="36" y="34" width="248" height="140" rx="12" className="fill-surface stroke-line-strong" />
      <rect x="36" y="34" width="248" height="26" rx="12" className="fill-surface-2" />
      {[0, 1, 2, 3].map((i) => (
        <g key={i}>
          <rect x="52" y={74 + i * 22} width="70" height="6" rx="3" className="fill-muted" opacity=".5" />
          <rect x="140" y={74 + i * 22} width="40" height="6" rx="3" className="fill-muted" opacity=".35" />
          <rect x="200" y={71 + i * 22} width={i === 2 ? 30 : 64} height="12" rx="6" className={i === 2 ? "fill-amber-500/70" : "fill-accent-soft"} />
        </g>
      ))}
    </svg>
  );
}
