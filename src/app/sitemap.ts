import type { MetadataRoute } from "next";
export const dynamic = "force-static";
import { site } from "@/config/site";
import { services } from "@/content/data/services";
import { industries } from "@/content/data/industries";
import { getAllPosts, getAllWork } from "@/lib/content";

export default function sitemap(): MetadataRoute.Sitemap {
  const now = new Date();
  const u = (p: string) => `${site.url}${p}`;
  const staticPages = [
    ["/", 1],
    ["/services", 0.9],
    ["/pricing", 0.8],
    ["/work", 0.8],
    ["/industries", 0.7],
    ["/process", 0.7],
    ["/about", 0.7],
    ["/insights", 0.7],
    ["/faq", 0.6],
    ["/contact", 0.8],
    ["/start-a-project", 0.8],
    ["/careers", 0.4],
    ["/privacy", 0.2],
    ["/terms", 0.2],
    ["/cookies", 0.2],
  ] as const;
  return [
    ...staticPages.map(([p, priority]) => ({ url: u(p), lastModified: now, priority })),
    ...services.map((s) => ({ url: u(`/services/${s.slug}`), lastModified: now, priority: 0.8 })),
    ...industries.map((i) => ({ url: u(`/industries/${i.slug}`), lastModified: now, priority: 0.6 })),
    ...getAllWork().map((w) => ({ url: u(`/work/${w.meta.slug}`), lastModified: new Date(w.meta.date), priority: 0.6 })),
    ...getAllPosts().map((p) => ({ url: u(`/insights/${p.meta.slug}`), lastModified: new Date(p.meta.date), priority: 0.6 })),
  ];
}
