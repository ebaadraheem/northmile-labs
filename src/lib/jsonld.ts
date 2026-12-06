import { contact, site, social, founder } from "@/config/site";
import { isUnfilled } from "./utils";

const clean = (arr: string[]) => arr.filter((v) => !isUnfilled(v));

export const organizationJsonLd = () => ({
  "@context": "https://schema.org",
  "@type": "Organization",
  "@id": `${site.url}/#organization`,
  name: site.name,
  url: site.url,
  logo: `${site.url}/icon.svg`,
  description: site.shortDescription,
  slogan: site.tagline,
  founder: { "@type": "Person", name: founder.name, jobTitle: founder.role },
  areaServed: ["US", "GB", "EU", "AE", "SA", "QA"],
  address: { "@type": "PostalAddress", addressCountry: "PK" },
  ...(isUnfilled(contact.email) ? {} : { email: contact.email }),
  sameAs: clean([social.linkedin, social.instagram, social.x]),
  contactPoint: {
    "@type": "ContactPoint",
    contactType: "sales",
    availableLanguage: ["English", "Urdu"],
    ...(isUnfilled(contact.whatsappNumber) ? {} : { telephone: contact.whatsappNumber.replace(/\s/g, "") }),
  },
});

export const serviceJsonLd = (name: string, description: string, path: string) => ({
  "@context": "https://schema.org",
  "@type": "Service",
  name,
  description,
  url: `${site.url}${path}`,
  provider: { "@id": `${site.url}/#organization` },
  areaServed: ["US", "GB", "EU", "AE"],
});

export const faqJsonLd = (items: { q: string; a: string }[]) => ({
  "@context": "https://schema.org",
  "@type": "FAQPage",
  mainEntity: items.map((f) => ({
    "@type": "Question",
    name: f.q,
    acceptedAnswer: { "@type": "Answer", text: f.a },
  })),
});

export const articleJsonLd = (a: { title: string; description: string; path: string; date: string; author?: string; image?: string }) => ({
  "@context": "https://schema.org",
  "@type": "Article",
  headline: a.title,
  description: a.description,
  datePublished: a.date,
  dateModified: a.date,
  url: `${site.url}${a.path}`,
  image: `${site.url}${a.image ?? "/opengraph-image"}`,
  author: { "@type": "Person", name: a.author ?? founder.name },
  publisher: { "@id": `${site.url}/#organization` },
});

export const breadcrumbJsonLd = (items: { name: string; path: string }[]) => ({
  "@context": "https://schema.org",
  "@type": "BreadcrumbList",
  itemListElement: items.map((it, i) => ({
    "@type": "ListItem",
    position: i + 1,
    name: it.name,
    item: `${site.url}${it.path}`,
  })),
});
