# Northmile Labs website

Marketing site for **Northmile Labs** (northmilelabs.com), built with Next.js 15 (App Router), TypeScript, Tailwind CSS v4, MDX and a small amount of Framer Motion.

- The whole site is a static export (`out/`), hosted on Cloudflare Pages. Forms post straight to Formspree from the browser.
- Dark theme by default, with a light-mode toggle. Contrast meets WCAG AA in both themes.
- No fake logos, testimonials or stats. Demo projects are labelled as demos.

---

## 1. Local setup

Requirements: **Node.js 20+** and npm.

```bash
npm install
cp .env.example .env.local     # then edit values (see section 2)
npm run dev                    # http://localhost:3000
```

Other scripts:

| Command | What it does |
| --- | --- |
| `npm run build` | Production build (also type-checks) |
| `npm start` | Serve the production build locally |
| `npm run typecheck` | TypeScript check only |

---

## 2. Environment variables

Set these in `.env.local` for local work and in **Cloudflare → Workers & Pages → your project → Settings → Variables and Secrets** for production. They are read at build time, so redeploy after changing them.

| Variable | Required | Purpose |
| --- | --- | --- |
| `NEXT_PUBLIC_SITE_URL` | Yes | Public URL used for canonical links, sitemap and OG images. Use `https://northmilelabs.com`. |
| `NEXT_PUBLIC_FORMSPREE_ENDPOINT` | Yes | Your Formspree form endpoint, e.g. `https://formspree.io/f/abcd1234`. Empty = submissions are only logged in the browser console (local dev). |
| `NEXT_PUBLIC_ANALYTICS_PROVIDER` | No | `plausible`, `ga4` or `none` (default). Analytics loads **only** after a visitor accepts the cookie banner. |
| `NEXT_PUBLIC_PLAUSIBLE_DOMAIN` | If Plausible | Usually `northmilelabs.com` |
| `NEXT_PUBLIC_GA4_ID` | If GA4 | `G-XXXXXXXXXX` |

**Form spam protection** is built in. It uses a hidden honeypot field and ignores submissions that arrive too fast after the page loads. Formspree adds its own spam filtering on top.

---

## 3. Editing content

### Company details, contact info, prices and links
Everything lives in **`src/config/site.ts`**: name, email, WhatsApp, US number, booking link, socials, founder details, paper links, prices, payment terms and legal entity details.

Any value still written as `[LIKE THIS]` shows up on the site highlighted in yellow, so you can't miss it.

### Copy for services, industries, FAQ, process and pricing tiers
| File | Contains |
| --- | --- |
| `src/content/data/services.ts` | The 6 services: who it's for, problems solved, what's included, deliverables, timelines, tech stack, related demo and FAQs |
| `src/content/data/industries.ts` | The 6 industries: problems, solutions and the healthcare data note |
| `src/content/data/faqs.ts` | All FAQs. `featured: true` puts one on the homepage |
| `src/content/data/company.ts` | Process steps, communication, "Why Northmile", values, pricing tiers, comparison table and the AI agent plan |

Page layouts live in `src/app/**/page.tsx`. The homepage is `src/app/page.tsx`.

### Add a blog post (Insights)
Create `src/content/blog/my-post-slug.mdx`:

```mdx
---
title: "Post title"
description: "One or two sentences for the listing page and search results."
date: "2026-12-15"
author: "Ebaad Raheem"
tags: ["AI agents"]
---

Your content in Markdown. Use [links](/contact), **bold**, lists and tables.
```

The post appears automatically on `/insights`, in the sitemap and with its own generated OG image.

### Add a case study or demo (Work)
Create `src/content/work/my-project.mdx`:

```mdx
---
title: "Project title"
summary: "One-sentence summary."
industry: "Clinics & healthcare"
service: "ai-agents-automation"     # must match a slug in services.ts
tags: ["AI agent", "Voice"]
cover: "receptionist"               # receptionist | shop | inventory
date: "2026-12-15"
order: 4
stack: ["Next.js", "PostgreSQL"]
timeline: "6 weeks"
---

## The problem
...
<Screenshot label="Describe the screenshot" />
## Expected outcomes
<Callout tone="note">These are expected outcomes, not measured results.</Callout>
```

MDX components you can use:
- `<Screenshot src="/work/slug/image.webp" width="2400" height="1500" label="..." />`: a real screenshot (put files in `public/work/<slug>/`).
- `<DemoVideo src="/work/slug/video.mp4" poster="/work/slug/video-poster.webp" width="1920" height="1200" label="..." />`: a muted screen recording that plays when scrolled into view.
- `<Callout>`: amber "demo" notice. Use `<Callout tone="note">` for a teal note.
- `<Screenshot label="..." />`: a screenshot placeholder.

For **real client work**, add `demo: false` to the frontmatter to remove the "Demo project" badge. Delete the demo callouts too, and replace "Expected outcomes" with measured results you can back up.

### Legal pages
`src/content/legal/privacy.mdx`, `terms.mdx` and `cookies.mdx`. They are **templates**: fill in the placeholders and have a lawyer review them before launch.

### Founder photo
Put an image in `public/images/` and set `founder.photo` in `site.ts`, e.g. `"/images/ebaad.jpg"`. Until then, the About page shows a monogram.

### Booking calendar
Set `contact.bookingUrl` to your Calendly or Cal.com link. Every "Book a call" button then opens it, and `/contact#book` embeds it. Until it's set, the buttons go to the contact page.

---

## 4. Deploying to Cloudflare Pages with northmilelabs.com

1. In Cloudflare, go to **Workers & Pages → Create → Pages → Connect to Git** and pick this repo.
2. Build settings: framework preset **Next.js (Static HTML Export)**, build command `npx next build`, output directory `out`.
3. Add the environment variables from section 2 (at least `NEXT_PUBLIC_SITE_URL` and `NEXT_PUBLIC_FORMSPREE_ENDPOINT`), then **Save and Deploy**.
4. Open the project's **Custom domains** tab and add `northmilelabs.com` and `www.northmilelabs.com`. Follow the DNS records Cloudflare shows (or move the domain's nameservers to Cloudflare).
5. SSL is issued automatically. Security headers come from `public/_headers`.
6. Submit `https://northmilelabs.com/sitemap.xml` in Google Search Console.

---

## 5. Demo media
The 21 demo projects have screenshots and short videos generated by `tools/demo-media` (see its README). Add `image: "/work/<slug>/<file>.webp"` to a case study's frontmatter to use a real image as its card cover.

## 6. Project structure

```
src/
  app/                    Routes (App Router). Each folder = a URL.
    opengraph-image.tsx   Generated social share image
    sitemap.ts, robots.ts
  components/
    layout/               Header (mega-menu), Footer, cookie banner, floating contact, theme
    sections/             CTA band, FAQ accordion, cards, process timeline, pricing, tech strip, hero visual
    forms/                Form component + field definitions
    ui/                   Buttons, icons, logo, MDX renderer, reveal animation, JSON-LD
  config/site.ts          ← single source of truth for company details
  content/
    data/                 Services, industries, FAQs, process, pricing copy
    work/                 Case studies (MDX)
    blog/                 Insights posts (MDX)
    legal/                Privacy, terms, cookies (MDX)
  lib/                    SEO helpers, JSON-LD, content loading
```

## 7. SEO and accessibility features
- Every page has its own title, description, canonical URL, Open Graph and Twitter card.
- Generated OG images: one site-wide, plus one per Insights post.
- `sitemap.xml` and `robots.txt` are generated automatically.
- JSON-LD covers Organization, Service, FAQPage, Article, BreadcrumbList and Person.
- Accessibility:
  - Skip link, visible focus states and semantic landmarks
  - Native `<details>` accordions and a keyboard-operable mega-menu
  - Animations respect `prefers-reduced-motion`
  - Content stays visible without JavaScript
