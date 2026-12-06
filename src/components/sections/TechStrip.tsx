import { techStack } from "@/config/site";

/** Text-only strip of technologies we use (no fake client logos). */
export function TechStrip({ label = "Technologies we build with" }: { label?: string }) {
  const items = [...techStack, ...techStack];
  return (
    <div className="border-y border-line bg-bg-elev/60 py-6">
      <p className="sr-only">{label}: {techStack.join(", ")}</p>
      <div className="container-x flex items-center gap-6" aria-hidden>
        <p className="hidden shrink-0 font-mono text-xs uppercase tracking-wider text-subtle md:block">{label}</p>
        <div className="relative flex-1 overflow-hidden [mask-image:linear-gradient(to_right,transparent,#000_8%,#000_92%,transparent)]">
          <ul className="flex w-max gap-10 motion-safe:animate-[marquee_40s_linear_infinite]">
            {items.map((t, i) => (
              <li key={`${t}-${i}`} className="whitespace-nowrap font-mono text-sm text-muted">
                {t}
              </li>
            ))}
          </ul>
        </div>
      </div>
    </div>
  );
}
