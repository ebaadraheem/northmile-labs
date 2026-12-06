import { pricing } from "@/config/site";

export const processSteps = [
  {
    n: "01",
    title: "Discover",
    duration: "Free · 20 minutes, then a workshop",
    body: "We learn how your business works, what is costing you time or customers, and what success looks like. You leave the first call with useful advice, whether or not we work together.",
    outputs: ["Goals and success measures", "Current tools and workflows", "Rough budget and timeline"],
  },
  {
    n: "02",
    title: "Plan & fixed quote",
    duration: "3–5 business days",
    body: "We turn what we learned into a written scope, a timeline with milestones and a fixed price. No hourly surprises.",
    outputs: ["Written scope of work", "Milestone timeline", "Fixed written quote"],
  },
  {
    n: "03",
    title: "Build in weekly sprints",
    duration: "Weekly demos",
    body: "We build in one-week cycles and show you working software on a call every week. You give feedback early, so the result matches what you need.",
    outputs: ["Weekly live demo", "Shared progress board", "Staging link you can try"],
  },
  {
    n: "04",
    title: "Launch",
    duration: "Launch week",
    body: "We test, migrate data, set up hosting and monitoring, and go live at a time that suits you. Then we train your team.",
    outputs: ["Launch checklist", "Training session", "Handover documentation"],
  },
  {
    n: "05",
    title: "Maintain & improve",
    duration: "Monthly",
    body: "Your maintenance plan keeps everything secure and running. Each month we report what we did and suggest the next improvement.",
    outputs: ["Monitoring and updates", "Small changes", "Monthly report"],
  },
];

export const communication = [
  { title: "Weekly call", body: "30–45 minutes on video with a live demo of what was built that week." },
  { title: "Slack or WhatsApp", body: "A shared channel for quick questions, with replies within 1 business day." },
  { title: "Shared project board", body: "See every task, what is in progress and what is next, at any time." },
  { title: "Written updates", body: "A short summary after every call so decisions are never lost." },
];

export const clientProvides = [
  "One main contact who can make decisions",
  "Access to accounts we need to connect to (domain, hosting, CRM, calendar)",
  "Brand assets: logo, colours, photos",
  "Content, or a decision for us to write it",
  "About one hour a week for the review call and feedback",
];

export const whyNorthmile = [
  {
    title: "AI built to be dependable",
    body: "We design agents around the places they usually fail, like forgetting details or bad hand-offs, and test for them before launch.",
    icon: "agent",
  },
  {
    title: "Founder-level attention",
    body: "You work directly with the person building your project, not an account manager passing messages along.",
    icon: "briefcase",
  },
  {
    title: "Fixed written quotes",
    body: "You know the price before we start. Anything new gets quoted before work begins.",
    icon: "check",
  },
  {
    title: "You own the code",
    body: "Code, designs and accounts belong to your business. No lock-in.",
    icon: "shield",
  },
  {
    title: "Ongoing maintenance",
    body: "Every engagement includes a monthly plan. We stay after launch and keep things running.",
    icon: "tools",
  },
  {
    title: "Working in your time zone",
    body: "We overlap with your business hours, so replies and calls happen during your day.",
    icon: "clock",
  },
  {
    title: "Cost advantage",
    body: "Modern technology and careful work at a lower price than a typical US agency, because our overheads are lower.",
    icon: "box",
  },
] as const;

export const values = [
  { title: "Go the extra mile", body: "We build it, launch it and keep it running. Finishing well matters more than starting fast." },
  { title: "Say it plainly", body: "Clear prices, clear timelines, clear reports. If something is a bad idea, we tell you." },
  { title: "Own the outcome", body: "We measure success by what changes in your business, not by lines of code." },
  { title: "Build to last", body: "Simple, well-documented systems that another engineer could pick up tomorrow." },
];

export type Tier = {
  id: string;
  name: string;
  price: string;
  priceSuffix?: string;
  retainer?: string;
  bestFor: string;
  features: string[];
  cta: string;
  highlighted?: boolean;
};

export const tiers: Tier[] = [
  {
    id: "launch",
    name: "Launch",
    price: pricing.launch,
    bestFor: "A defined project with a clear finish line: a website, an agent or a first app.",
    features: [
      "Fixed-price project",
      "Discovery, design, build and launch",
      "Weekly demos",
      "Hosting and monitoring set-up",
      "Basic maintenance plan after launch",
    ],
    cta: "Start a Launch project",
  },
  {
    id: "growth",
    name: "Growth",
    price: pricing.growthProject,
    retainer: pricing.growthRetainer,
    bestFor: "Businesses that want a launch plus steady monthly improvements.",
    features: [
      "Everything in Launch",
      "Monthly retainer for improvements",
      "Priority response times",
      "Monthly strategy and analytics review",
      "AI agent tuning included",
    ],
    cta: "Talk about Growth",
    highlighted: true,
  },
  {
    id: "partner",
    name: "Partner",
    price: pricing.partnerMonthly,
    priceSuffix: "/month",
    bestFor: "Companies that need ongoing development capacity, like an in-house team.",
    features: [
      "Dedicated monthly development capacity",
      "Founder as your technical lead",
      "Roadmap planning each quarter",
      "Specialists added as needed",
      "Same-day responses in your time zone",
    ],
    cta: "Discuss a partnership",
  },
];

export const comparisonRows: { feature: string; values: [string | boolean, string | boolean, string | boolean] }[] = [
  { feature: "Fixed written quote", values: [true, true, true] },
  { feature: "You own the code", values: [true, true, true] },
  { feature: "Weekly demos", values: [true, true, true] },
  { feature: "Monthly maintenance", values: ["Basic", "Included", "Included"] },
  { feature: "Monthly improvements", values: [false, "Retainer hours", "Dedicated capacity"] },
  { feature: "Response time", values: ["1 business day", "Priority", "Same day"] },
  { feature: "Strategy review", values: [false, "Monthly", "Monthly + quarterly roadmap"] },
  { feature: "AI agent tuning", values: ["Add-on", true, true] },
];

export const aiAgentPlan = {
  name: "AI Agent setup + monthly plan",
  setup: pricing.aiAgentSetup,
  monthly: pricing.aiAgentMonthly,
  body: "A ready-to-run AI receptionist or lead agent, set up for your business and looked after every month.",
  features: [
    "Agent trained on your services, prices and policies",
    "Phone, web chat, SMS or WhatsApp",
    "Calendar and CRM integration",
    "Human hand-off rules you control",
    "Monthly monitoring, tuning and report",
  ],
  note: "AI and telephony usage is billed at cost, and estimated in your quote.",
};
