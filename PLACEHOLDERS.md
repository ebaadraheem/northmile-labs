# Pre-launch placeholder checklist

Every `[PLACEHOLDER]` that needs filling before northmilelabs.com goes live.
Anything still unfilled in `src/config/site.ts` shows **highlighted in yellow** on the site, so a final click-through will catch stragglers.

Tip: `grep -rn "\[" src/config src/content` lists what's left.

## A. Contact & booking (`src/config/site.ts` → `contact`)
- [ ] `email`: e.g. `hello@northmilelabs.com`
- [ ] `whatsappNumber`: display format, e.g. `+92 300 0000000`
- [ ] `whatsappLink`: `https://wa.me/923000000000` (digits only, no `+`)
- [ ] `usPhone`: display format, e.g. `+1 (555) 000-0000`
- [ ] `usPhoneLink`: `tel:+15550000000`
- [ ] `bookingUrl`: Calendly or Cal.com link for a **20-minute** intro call (also embedded on `/contact#book`)

## B. Social links (`site.ts` → `social`, `founder`)
- [ ] `social.linkedin`: company page
- [ ] `social.instagram`
- [ ] `social.facebook`
- [ ] `founder.linkedin`: your personal LinkedIn
- [ ] `founder.photo` (optional): add `public/images/ebaad.jpg` and set the path

## C. Research papers (`site.ts` → `papers`)
- [ ] `papers[0].link`: preprint for *Token Savings Are Not Free…*
- [ ] `papers[1].link`: preprint for *Does Quantization Change…*
- [ ] Check both titles match the versions currently under review

## D. Prices (`site.ts` → `pricing`; numbers only, e.g. `"4,500"`)
- [ ] `launch`: Launch tier, "Starting at $X"
- [ ] `growthProject`: Growth tier project price
- [ ] `growthRetainer`: Growth monthly retainer
- [ ] `partnerMonthly`: Partner tier per month
- [ ] `aiAgentSetup`: AI agent setup fee
- [ ] `aiAgentMonthly`: AI agent monthly plan
- [ ] `maintenanceMonthly`: maintenance-only plan
- [ ] `socialMonthly`: social media management plan

## E. Payment terms (`site.ts` → `payments`; shown in the FAQ)
- [ ] `methods`: e.g. "bank transfer (USD), Wise, Payoneer or card via Stripe"
- [ ] `schedule`: e.g. "40% to start, 40% at beta and 20% on launch"

## F. Policies stated as defaults (check they match how you work)
- [ ] `src/content/data/services.ts`: maintenance FAQ "Do unused hours roll over?" → `[ROLLOVER POLICY]`
- [ ] `src/content/data/faqs.ts`: revisions answer says **two rounds per design stage**
- [ ] `src/content/data/faqs.ts` + `services.ts`: **30 days' notice** to cancel monthly plans
- [ ] `src/config/site.ts`: `workingHours` is set to **Mon–Fri, 9am–6pm US Eastern**
- [ ] Timelines in `services.ts` and `company.ts` (e.g. "Marketing website 2–5 weeks", "quote in 3–5 business days")

## G. Legal (`src/content/legal/*.mdx` and `site.ts` → `legal`)
The same values appear in several files, so search and replace across all of them.
- [ ] `[LEGAL ENTITY NAME]`: privacy.mdx, terms.mdx
- [ ] `[REGISTERED ADDRESS]`: privacy.mdx, terms.mdx
- [ ] `[PRIVACY EMAIL@northmilelabs.com]`: privacy.mdx, cookies.mdx
- [ ] `[EMAIL@northmilelabs.com]`: terms.mdx
- [ ] `[GOVERNING LAW / JURISDICTION]` and `[JURISDICTION]`: terms.mdx
- [ ] `[LAST UPDATED DATE]`: all three files
- [ ] `[HOSTING PROVIDER]`, `[FORM/EMAIL PROVIDER]`, `[BOOKING PROVIDER]`, `[ANALYTICS PROVIDER]`: privacy.mdx, cookies.mdx
- [ ] `[RETENTION PERIOD]` ×3: privacy.mdx
- [ ] Remove the "Template notice" callout at the top of each page once a lawyer has reviewed it
- [ ] **Have all three pages reviewed by a qualified lawyer**

## H. Demo projects (`src/content/work/*.mdx`)
- [ ] `<Screenshot label="…" />` placeholders: replace with real images once demos are built, or keep the placeholders
- [ ] When real client projects launch, add them with `demo: false` and measured results

## I. Environment variables (Vercel → Settings → Environment Variables)
- [ ] `NEXT_PUBLIC_SITE_URL=https://northmilelabs.com`
- [ ] `FORM_PROVIDER` plus either `FORMSPREE_ENDPOINT`, or `RESEND_API_KEY` + `FORM_TO_EMAIL` + `FORM_FROM_EMAIL`
- [ ] Optional: `NEXT_PUBLIC_ANALYTICS_PROVIDER` + Plausible domain or GA4 ID
- [ ] Send a test submission from each form: contact, project brief and careers

## J. Final checks
- [ ] Domain connected in Vercel (apex + www), SSL active
- [ ] Sitemap submitted in Google Search Console
- [ ] Click through every page in light **and** dark mode with nothing highlighted yellow
- [ ] Run Lighthouse on `/`, `/services/ai-agents-automation` and `/contact`
