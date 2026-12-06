/**
 * ─────────────────────────────────────────────────────────────
 *  NORTHMILE LABS — SINGLE SOURCE OF TRUTH
 *  Edit company details, contact info, prices and links here.
 *  Anything in [SQUARE BRACKETS] is a placeholder to fill before launch.
 * ─────────────────────────────────────────────────────────────
 */

export const site = {
  name: 'Northmile Labs',
  domain: 'northmilelabs.com',
  url: process.env.NEXT_PUBLIC_SITE_URL ?? 'https://northmilelabs.com',
  tagline: 'We go the extra mile.',
  shortDescription:
    'A software and AI agency. We build websites, apps and AI agents for growing businesses, then launch them and keep them running.',
  location: 'Based in Pakistan, serving the US, UK, Europe and the Gulf',
  workingHours: 'Calls scheduled in your working day, wherever you are',
  responseTime: 'within 1 business day',
  markets: ['United States', 'United Kingdom', 'Europe', 'the Gulf']
}

export const contact = {
  email: 'northmilelabs@gmail.com',
  whatsappNumber: '+92 326 5545081', // display format, e.g. +92 300 0000000
  whatsappLink: 'https://wa.me/923265545081', // e.g. https://wa.me/923000000000
  bookingUrl: 'https://cal.com/northmile-labs' // e.g. https://cal.com/northmile/intro
}

export const social = {
  linkedin: 'https://www.linkedin.com/in/northmile-labs-5b75ba454/',
  instagram: '[INSTAGRAM URL]',
  x: 'https://x.com/northmilelabs'
}

export const founder = {
  name: 'Ebaad Raheem',
  role: 'Founder & Lead Engineer',
  photo: null as string | null, // e.g. "/images/ebaad.jpg" — leave null to show the monogram
  linkedin: '[FOUNDER LINKEDIN URL]',
  github: 'https://github.com/ebaadraheem',
  credentials: [
    'Software engineer and AI researcher',
    'Microsoft Certified: Azure Developer Associate (AZ-204)',
    'Production software engineering for a Swiss company',
    'Built LLM-based agents for client products'
  ]
}

export const papers = [
  {
    title:
      'Token Savings Are Not Free: Retention and Call Costs of Four Memory Strategies',
    topic: 'Agent memory',
    summary:
      'How different memory designs for AI agents trade off what they remember against how many model calls and tokens they cost.',
    status: 'Under review',
    link: 'https://papers.ssrn.com/sol3/papers.cfm?abstract_id=6976218'
  },
  {
    title:
      "Does Quantization Change Small Language Models' Responses to Misleading Context?",
    topic: 'Model reliability',
    summary:
      'Whether compressing small language models makes them easier to mislead, and which failure modes hold up under careful statistical testing.',
    status: 'Under review',
    link: 'https://papers.ssrn.com/sol3/papers.cfm?abstract_id=7215738'
  }
]

/** Prices are shown as "Starting at $X". Replace each [X] with a number, e.g. "4,500". */
export const pricing = {
  currency: 'USD',
  launch: '500', // ~5-page site or a simple single-channel agent
  growthProject: '800', // site + one automation, or a small web app
  growthRetainer: '150', // ~15 hours/month of improvements
  partnerMonthly: '1,000', // ~80 hours/month of dedicated capacity
  aiAgentSetup: '800', // one channel + calendar booking
  aiAgentMonthly: '150', // monitoring, tuning, report (usage billed at cost)
  maintenanceMonthly: '100', // updates, backups, monitoring, ~1 hour of changes
  socialMonthly: '150' // ~8–12 posts/month, 1–2 platforms, replies, report
}
export const payments = {
  methods: 'bank transfer (USD), Wise, Payoneer, Stripe, Paypal card payments',
  schedule: '40% to start, 40% at beta, 20% on launch'
}

export const legal = {
  entityName: '[LEGAL ENTITY NAME]',
  registeredAddress: '[REGISTERED ADDRESS]',
  governingLaw: '[GOVERNING LAW / JURISDICTION]',
  privacyEmail: '[PRIVACY EMAIL@northmilelabs.com]',
  lastUpdated: '[LAST UPDATED DATE]'
}

export const techStack = [
  'React',
  'Next.js',
  'TypeScript',
  'Node.js',
  'Python',
  'React Native',
  'PostgreSQL',
  'MongoDB',
  'Azure',
  'AWS',
  'OpenAI API',
  'Anthropic API',
  'LangGraph',
  'Docker'
]

export const isPlaceholder = (value: string | null | undefined) =>
  !value || /^\[.*\]$/.test(value.trim()) || value.includes('[')
