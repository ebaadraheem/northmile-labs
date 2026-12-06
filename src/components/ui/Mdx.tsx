import { MDXRemote } from "next-mdx-remote/rsc";
import remarkGfm from "remark-gfm";
import Link from "next/link";
import Image from "next/image";
import { DemoVideo } from "./DemoVideo";
import { Icon } from "./Icon";
import { CookieSettingsButton } from "@/components/layout/CookieConsent";
import { cn } from "@/lib/utils";

function Callout({ children, tone = "demo" }: { children: React.ReactNode; tone?: "demo" | "note" }) {
  return (
    <div
      className={cn(
        "not-prose my-8 rounded-xl border px-5 py-4 text-sm leading-relaxed [&_p]:m-0",
        tone === "demo"
          ? "border-amber-500/30 bg-amber-500/[0.07] text-fg"
          : "border-accent/30 bg-accent-soft text-fg",
      )}
    >
      {children}
    </div>
  );
}

function Screenshot({ label, src, width, height }: { label: string; src?: string; width?: number | string; height?: number | string }) {
  // MDX passes attributes as strings (JS expressions are disabled for safety), so convert here.
  const w = Number(width), h = Number(height);
  return (
    <figure className="not-prose my-10">
      {src && w && h ? (
        <div className="overflow-hidden rounded-xl border border-line bg-surface-2 shadow-[0_30px_60px_-30px_rgb(0_0_0/0.35)]">
          <Image src={src} alt={label} width={w} height={h} sizes="(min-width: 1024px) 768px, 100vw" className="block h-auto w-full" />
        </div>
      ) : (
        <div className="relative flex aspect-[16/9] items-center justify-center overflow-hidden rounded-xl border border-dashed border-line-strong bg-surface-2">
          <div className="bg-grid absolute inset-0" aria-hidden />
          <p className="relative font-mono text-xs text-subtle">[SCREENSHOT PLACEHOLDER]</p>
        </div>
      )}
      <figcaption className="mt-3 text-center text-sm text-muted">
        {label}
        {src && <span className="font-mono text-xs text-subtle"> · Simulated data</span>}
      </figcaption>
    </figure>
  );
}

const A = ({ href = "", children, ...rest }: React.AnchorHTMLAttributes<HTMLAnchorElement>) =>
  href.startsWith("/") || href.startsWith("#") ? (
    <Link href={href}>{children}</Link>
  ) : (
    <a href={href} target="_blank" rel="noopener noreferrer" {...rest}>
      {children}
      <Icon name="external" className="ml-0.5 inline h-3.5 w-3.5 align-[-2px]" />
    </a>
  );

const Table = (props: React.TableHTMLAttributes<HTMLTableElement>) => (
  <div className="not-prose relative my-8 overflow-x-auto rounded-xl border border-line">
    <table className="w-full min-w-[480px] border-collapse text-left text-sm [&_td]:border-t [&_td]:border-line [&_td]:px-4 [&_td]:py-3 [&_td]:text-muted [&_th]:bg-surface-2 [&_th]:px-4 [&_th]:py-3 [&_th]:font-medium [&_th]:text-fg" {...props} />
  </div>
);

const components = { Callout, Screenshot, DemoVideo, a: A, table: Table, CookieSettings: CookieSettingsButton };

export function Mdx({ source }: { source: string }) {
  return (
    <div className="prose prose-nm max-w-none prose-headings:tracking-tight prose-h2:text-2xl prose-a:font-medium prose-a:no-underline hover:prose-a:underline prose-li:my-1.5 prose-code:before:content-none prose-code:after:content-none sm:prose-lg">
      <MDXRemote source={source} components={components} options={{ mdxOptions: { remarkPlugins: [remarkGfm] } }} />
    </div>
  );
}
