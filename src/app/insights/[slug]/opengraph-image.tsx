import { ogSize, renderOg } from "@/lib/og";
export const dynamic = "force-static";
import { getAllPosts, getPost } from "@/lib/content";

export const alt = "Northmile Labs insight";
export const size = ogSize;
export const contentType = "image/png";

export function generateStaticParams() {
  return getAllPosts().map((p) => ({ slug: p.meta.slug }));
}

export default async function Image({ params }: { params: Promise<{ slug: string }> }) {
  const post = getPost((await params).slug);
  return renderOg({ eyebrow: "Insights", title: post?.meta.title ?? "Northmile Labs" });
}
