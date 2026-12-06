export type IconName =
  | "agent"
  | "web"
  | "mobile"
  | "tools"
  | "social"
  | "shield"
  | "phone"
  | "cart"
  | "clinic"
  | "home"
  | "building"
  | "fork"
  | "briefcase"
  | "box";

export type Service = {
  slug: string;
  name: string;
  short: string;
  icon: IconName;
  headline: string;
  intro: string;
  metaDescription: string;
  whoFor: string[];
  problems: { title: string; body: string }[];
  included: string[];
  deliverables: string[];
  timeline: { label: string; value: string }[];
  tech: string[];
  relatedDemo: string; // slug in content/work
  faqs: { q: string; a: string }[];
};

export const services: Service[] = [
  {
    slug: "ai-agents-automation",
    name: "AI Agents & Automation",
    short: "Agents that answer customers, qualify leads, book appointments and take repetitive work off your team.",
    icon: "agent",
    headline: "AI agents that do real work, reliably.",
    intro:
      "We design, build and run AI agents for customer service, reception, lead qualification and back-office work. They connect to the tools you already use and hand off to a human when they should.",
    metaDescription:
      "Custom AI agents and automation for small and mid-sized businesses: AI receptionists, customer-service agents, lead qualification and workflow automation, built and maintained by Northmile Labs.",
    whoFor: [
      "Clinics, home-service companies and agencies that miss calls and messages after hours",
      "Teams answering the same customer questions every day",
      "Businesses with leads that go cold before anyone follows up",
      "Operations teams copying data between email, spreadsheets and a CRM",
    ],
    problems: [
      { title: "Missed calls become lost revenue", body: "A caller who reaches voicemail usually calls the next business. An agent answers every time, at any hour." },
      { title: "Slow replies lose leads", body: "Leads go cold within hours. An agent replies in seconds, asks your qualifying questions and books the right ones." },
      { title: "Staff stuck on repetitive tasks", body: "Re-typing invoices, sorting emails and updating the CRM eats hours. Automation does it in the background." },
      { title: "AI that sounds good in a demo, then fails", body: "Most agent failures come from poor memory, bad hand-offs and no monitoring. We design for those failure points from day one." },
    ],
    included: [
      "Discovery workshop to map conversations, rules and hand-off points",
      "Agent design: tone, knowledge base, guardrails and escalation rules",
      "Integrations with your calendar, CRM, email, WhatsApp, SMS or phone line",
      "Testing against real-world conversation scripts before launch",
      "A simple dashboard of conversations, bookings and hand-offs",
      "Monthly monitoring, tuning and reporting after launch",
    ],
    deliverables: [
      "AI receptionist that answers calls and books appointments",
      "Website and WhatsApp chat agent trained on your services and policies",
      "Lead-qualification flow that scores and routes enquiries to your team",
      "Document processing that reads invoices or forms into your system",
      "Automated workflows between your inbox, CRM and spreadsheets",
    ],
    timeline: [
      { label: "Single-channel agent", value: "1–2 weeks" },
      { label: "Multi-channel agent with integrations", value: "2–4 weeks" },
      { label: "Workflow automation", value: "1–4 weeks per workflow" },
    ],
    tech: ["OpenAI API", "Anthropic API", "LangGraph", "Python", "Node.js", "Twilio", "WhatsApp Business API", "Azure"],
    relatedDemo: "ai-receptionist-dental-clinic",
    faqs: [
      { q: "Will the agent make things up?", a: "We limit the agent to your approved information, test it against realistic conversations before launch and set it to hand off to a person when it is unsure. We monitor live conversations every month and tune it." },
      { q: "Can it hand off to a human?", a: "Yes. You decide the rules: for example urgent issues, complaints or high-value leads go straight to a named person by call, SMS, email or WhatsApp." },
      { q: "What does it cost to run each month?", a: "Running costs depend on volume. You pay the AI and telephony providers at cost, plus our monthly plan for monitoring and improvements. We estimate both in your fixed quote." },
      { q: "Do we need to change our software?", a: "Usually not. We connect to the calendar, CRM and messaging tools you already use. If something has no integration, we tell you upfront." },
    ],
  },
  {
    slug: "web-applications-websites",
    name: "Web Applications & Websites",
    short: "Fast marketing sites, online stores, customer portals and dashboards that are easy to update.",
    icon: "web",
    headline: "Websites and web apps that load fast and bring in business.",
    intro:
      "From a marketing site that turns visitors into enquiries to a full customer portal, we build on modern, well-supported technology and hand you the keys.",
    metaDescription:
      "Websites, e-commerce stores, customer portals and dashboards built with Next.js and React. Fast, accessible, SEO-ready and maintained by Northmile Labs.",
    whoFor: [
      "Businesses whose website is slow, outdated or hard to edit",
      "Shops ready to sell online or move off a limiting platform",
      "Companies that want customers to log in, track orders or book online",
      "Teams that need one dashboard instead of five spreadsheets",
    ],
    problems: [
      { title: "A site that does not convert", body: "Visitors leave when pages are slow or unclear. We write and design for one goal per page and measure it." },
      { title: "Hard to update", body: "If every text change needs a developer, the site goes stale. We give you a simple way to edit content yourself." },
      { title: "Invisible on Google", body: "We build in technical SEO from the start: clean structure, speed, metadata and structured data." },
      { title: "Customers calling for basic information", body: "A portal lets customers check orders, invoices and bookings without phoning you." },
    ],
    included: [
      "Page structure, copy guidance and conversion-focused design",
      "Responsive build tested from small phones to large desktops",
      "Technical SEO, analytics and accessibility (WCAG 2.1 AA target)",
      "Content editing set-up so your team can update pages",
      "Hosting set-up, domain, SSL and launch checklist",
      "Training session and written handover notes",
    ],
    deliverables: [
      "Marketing website with blog and contact forms",
      "E-commerce store with payments, shipping and admin",
      "Customer portal with login, orders and invoices",
      "Internal or client-facing dashboard with charts and exports",
    ],
    timeline: [
      { label: "Marketing website", value: "1–2 weeks" },
        { label: "Portal or dashboard", value: "1–2 weeks" },
      { label: "E-commerce store", value: "2–3 weeks" },
    ],
    tech: ["Next.js", "React", "TypeScript", "Tailwind CSS", "Node.js", "PostgreSQL", "MongoDB", "Stripe", "Vercel", "Azure"],
    relatedDemo: "ecommerce-ai-shopping-assistant",
    faqs: [
      { q: "Can I edit the website myself?", a: "Yes. We set up content editing that suits your team, from simple file-based editing to a headless CMS, and show you how to use it." },
      { q: "Do you use WordPress or Shopify?", a: "We mainly build with Next.js and React because they are fast and flexible. If Shopify or another platform suits your business better, we will say so." },
      { q: "Will my site rank on Google?", a: "We build in the technical foundations: speed, structure, metadata and structured data. Rankings also depend on your content and competition, so we never promise positions." },
      { q: "Can you redesign my existing site?", a: "Yes. We review what works today, keep your search rankings safe with redirects and rebuild the rest." },
    ],
  },
  {
    slug: "mobile-apps",
    name: "Mobile Apps",
    short: "iOS and Android apps from one codebase, built for real users and published to the app stores.",
    icon: "mobile",
    headline: "One app, both stores, built to last.",
    intro:
      "We build cross-platform mobile apps with React Native, so you get iOS and Android from a single codebase without paying for two teams.",
    metaDescription:
      "Cross-platform iOS and Android app development with React Native. Booking, loyalty, field-service and customer apps built and maintained by Northmile Labs.",
    whoFor: [
      "Businesses that want customers to book, order or reorder from their phone",
      "Field teams that need jobs, photos and signatures in one place",
      "Founders testing a product idea with a first version",
      "Companies with an existing web app that need a mobile companion",
    ],
    problems: [
      { title: "Two platforms, double the cost", body: "One React Native codebase covers iOS and Android, so changes ship to both at once." },
      { title: "App store rejection", body: "We follow Apple and Google guidelines from the start and handle the submission process with you." },
      { title: "Apps that break after updates", body: "Phones and operating systems change every year. Our maintenance plans keep your app compatible." },
    ],
    included: [
      "User flows and screen designs before any code is written",
      "Cross-platform build for iOS and Android",
      "Push notifications, sign-in, payments and offline support where needed",
      "Backend and admin panel if your app needs one",
      "App Store and Google Play submission",
      "Crash reporting and analytics",
    ],
    deliverables: [
      "Customer booking or ordering app",
      "Loyalty and rewards app",
      "Field-service app with job lists, photos and signatures",
      "Companion app for an existing web platform",
    ],
    timeline: [
      { label: "First version (MVP)", value: "2–3 weeks" },
      { label: "Full app with backend", value: "3–5 weeks" },
      { label: "Store review", value: "Usually a few days" },
    ],
    tech: ["React Native", "Expo", "TypeScript", "Node.js", "Firebase", "PostgreSQL", "Azure", "AWS"],
    relatedDemo: "retail-inventory-order-tool",
    faqs: [
      { q: "Do I need both iOS and Android?", a: "Usually yes, and with one codebase it costs far less than building twice. If your customers are mostly on one platform, we can start there." },
      { q: "Who owns the app store accounts?", a: "You do. We help you set up Apple and Google developer accounts in your business name." },
      { q: "Can you take over an existing app?", a: "Yes. We start with a code review and tell you honestly whether to fix, extend or rebuild." },
    ],
  },
  {
    slug: "custom-internal-software",
    name: "Custom Internal Software",
    short: "Inventory, booking, CRM, admin and reporting tools shaped around how your team actually works.",
    icon: "tools",
    headline: "Software that fits your business, not the other way round.",
    intro:
      "Off-the-shelf tools force you into their process. We build focused internal software for inventory, bookings, customers and reporting, so your team spends less time on admin.",
    metaDescription:
      "Custom inventory, booking, CRM, admin and reporting software for small and mid-sized businesses. Built around your workflow by Northmile Labs.",
    whoFor: [
      "Teams running the business on spreadsheets that keep breaking",
      "Companies paying for several tools that each do part of the job",
      "Owners who cannot see stock, sales or bookings in one place",
      "Businesses with a process no off-the-shelf tool handles well",
    ],
    problems: [
      { title: "Spreadsheet chaos", body: "Multiple versions, broken formulas and no history. A proper system gives one source of truth with permissions and an audit trail." },
      { title: "Too many subscriptions", body: "Paying per seat for five tools adds up. One focused system can replace several." },
      { title: "No clear numbers", body: "Reports that take a day to build are out of date by the time you read them. Live dashboards fix that." },
    ],
    included: [
      "Workflow mapping with the people who will use the system",
      "Role-based access for owners, managers and staff",
      "Data import from your current spreadsheets or tools",
      "Reports, exports and dashboards",
      "Integrations with accounting, payments, email or e-commerce",
      "Training and written guides for your team",
    ],
    deliverables: [
      "Inventory and order management system",
      "Booking and scheduling tool",
      "Lightweight CRM for your sales process",
      "Admin panel and reporting dashboard",
    ],
    timeline: [
      { label: "Focused single-purpose tool", value: "1–2 weeks" },
      { label: "Multi-module system", value: "3–5 weeks" },
    ],
    tech: ["Next.js", "React", "Node.js", "Python", "PostgreSQL", "MongoDB", "Azure", "AWS", "Docker"],
    relatedDemo: "retail-inventory-order-tool",
    faqs: [
      { q: "Is custom software worth it compared with a subscription tool?", a: "Not always. If a well-priced tool fits 90% of your needs, we will recommend it. Custom software makes sense when your process is a real advantage or you are paying for several tools that do not talk to each other." },
      { q: "Can you move our data from spreadsheets?", a: "Yes. We clean and import your existing data as part of the project." },
      { q: "Where is the data stored?", a: "On reputable cloud providers such as Azure or AWS, in an account you own, with backups." },
    ],
  },
  {
    slug: "social-media-management",
    name: "Social Media Management",
    short: "Planned content, on-brand design, consistent posting, community replies and a clear monthly report.",
    icon: "social",
    headline: "Consistent social media, without it taking over your week.",
    intro:
      "We plan, design and publish your content, reply to comments and messages, and send you a plain-English report every month.",
    metaDescription:
      "Social media management for small businesses: content planning, design, scheduling, community replies and monthly reporting by Northmile Labs.",
    whoFor: [
      "Owners who know social media matters but have no time for it",
      "Businesses posting irregularly with no clear plan",
      "Local businesses that want more enquiries from Instagram and Facebook",
    ],
    problems: [
      { title: "Posting only when you remember", body: "A monthly calendar keeps you visible every week." },
      { title: "Unanswered comments and DMs", body: "Slow replies lose customers. We respond within agreed hours and pass on anything that needs you." },
      { title: "No idea what is working", body: "Our monthly report shows reach, engagement and enquiries, and what we will change next month." },
    ],
    included: [
      "Monthly content plan agreed with you in advance",
      "Post and story design in your brand style",
      "Captions, hashtags and scheduling",
      "Community replies within agreed hours",
      "Monthly performance report and review call",
    ],
    deliverables: [
      "Monthly content calendar",
      "Designed posts, carousels and stories",
      "Brand template kit for future posts",
      "Monthly report with recommendations",
    ],
    timeline: [
      { label: "Onboarding and first calendar", value: "Within 1 week" },
      { label: "Ongoing", value: "Monthly, cancel with 30 days' notice" },
    ],
    tech: ["Meta Business Suite", "LinkedIn", "Figma", "Canva", "Scheduling tools"],
    relatedDemo: "ecommerce-ai-shopping-assistant",
    faqs: [
      { q: "Which platforms do you manage?", a: "Usually Instagram, Facebook and LinkedIn. We recommend the two or three that matter most for your customers rather than spreading thin." },
      { q: "Do I approve posts before they go live?", a: "Yes. You approve the monthly calendar, and we can add a final approval step for each post if you prefer." },
      { q: "Do you run paid ads?", a: "Our core plan covers organic content. Paid campaigns can be added and quoted separately." },
    ],
  },
  {
    slug: "maintenance-hosting-support",
    name: "Maintenance, Hosting & Support",
    short: "Monitoring, updates, security patches, small changes and uptime, so your software keeps working.",
    icon: "shield",
    headline: "We launch it, then we keep it running.",
    intro:
      "Software needs care after launch. Every Northmile engagement includes a monthly plan for monitoring, updates, security patches and small improvements. We also take over sites and apps built by others.",
    metaDescription:
      "Monthly website, app and AI agent maintenance: hosting, monitoring, security updates, backups and small changes from Northmile Labs.",
    whoFor: [
      "Every Northmile client after launch",
      "Businesses whose original developer is no longer available",
      "Teams that want one partner responsible for hosting and uptime",
    ],
    problems: [
      { title: "Things break quietly", body: "Forms stop sending, certificates expire, integrations change. Monitoring catches problems before your customers do." },
      { title: "Security updates pile up", body: "Outdated dependencies are a common way in. We patch on a regular schedule." },
      { title: "No one to call", body: "You get a named contact, a clear response time and a monthly summary of what we did." },
    ],
    included: [
      "Uptime and error monitoring with alerts",
      "Security patches and dependency updates",
      "Daily backups with tested restores",
      "Hosting management, domains and SSL",
      "A monthly allowance of small changes",
      "Monthly report of work done and any recommendations",
    ],
    deliverables: [
      "Monitoring and alerting set-up",
      "Backup and restore plan",
      "Monthly maintenance report",
      "Technical handover documentation",
    ],
    timeline: [
      { label: "Takeover audit for existing systems", value: "1 week" },
      { label: "Ongoing", value: "Monthly plan" },
    ],
    tech: ["Vercel", "Azure", "AWS", "Docker", "GitHub", "Uptime monitoring", "Error tracking"],
    relatedDemo: "ai-receptionist-dental-clinic",
    faqs: [
      { q: "What counts as a small change?", a: "Text and image updates, minor layout tweaks, small bug fixes and similar tasks within your plan's monthly hours. Anything larger gets a separate fixed quote first." },
      { q: "Can you maintain software someone else built?", a: "Yes. We start with a one-week audit, then tell you what we found and what the monthly plan will cover." },
      { q: "Do unused hours roll over?", a: "[ROLLOVER POLICY — e.g. Unused hours roll over for one month.]" },
    ],
  },
];

export const getService = (slug: string) => services.find((s) => s.slug === slug);
