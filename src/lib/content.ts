import fs from "node:fs";
import path from "node:path";
import matter from "gray-matter";

const root = path.join(process.cwd(), "src", "content");

export type WorkMeta = {
  slug: string;
  title: string;
  summary: string;
  industry: string;
  service: string; // service slug
  tags: string[];
  cover: "receptionist" | "shop" | "inventory";
  image?: string; // optional real cover image in /public, used instead of the drawn cover
  date: string;
  demo?: boolean; // defaults to true; set false for real client work
  order: number;
  stack: string[];
  timeline: string;
};

export type PostMeta = {
  slug: string;
  title: string;
  description: string;
  date: string;
  author: string;
  readingTime: string;
  tags: string[];
};

function readDir<T>(dir: string): { meta: T; body: string }[] {
  const full = path.join(root, dir);
  if (!fs.existsSync(full)) return [];
  return fs
    .readdirSync(full)
    .filter((f) => f.endsWith(".mdx"))
    .map((file) => {
      const raw = fs.readFileSync(path.join(full, file), "utf8");
      const { data, content } = matter(raw);
      const slug = file.replace(/\.mdx$/, "");
      const words = content.split(/\s+/).length;
      return {
        meta: { slug, readingTime: `${Math.max(1, Math.round(words / 220))} min read`, ...data } as T,
        body: content,
      };
    });
}

export const getAllWork = () =>
  readDir<WorkMeta>("work").sort((a, b) => a.meta.order - b.meta.order);
export const getWork = (slug: string) => getAllWork().find((w) => w.meta.slug === slug);

export const getAllPosts = () =>
  readDir<PostMeta>("blog").sort((a, b) => +new Date(b.meta.date) - +new Date(a.meta.date));
export const getPost = (slug: string) => getAllPosts().find((p) => p.meta.slug === slug);

export const getLegal = (slug: string) => {
  const file = path.join(root, "legal", `${slug}.mdx`);
  const { data, content } = matter(fs.readFileSync(file, "utf8"));
  return { meta: data as { title: string; description: string }, body: content };
};
