import { payments, site } from "@/config/site";

export type Faq = { q: string; a: string; category: string; featured?: boolean };

export const faqCategories = [
  "Pricing & payment",
  "Timelines & process",
  "Ownership & legal",
  "Communication",
  "After launch",
] as const;

export const faqs: Faq[] = [
  // Pricing & payment
  {
    category: "Pricing & payment",
    featured: true,
    q: "How much does a project cost?",
    a: "It depends on scope, which is why every project gets a fixed written quote after a free discovery call. Our pricing page shows starting points for each engagement model so you can gauge the budget before we talk.",
  },
  {
    category: "Pricing & payment",
    q: "Why are you more affordable than US agencies?",
    a: "Our team is based in Pakistan, where costs are lower, and we keep overheads small. You get the same modern technology and communication in your time zone at a lower price. We compete on value, not on cutting corners.",
  },
  {
    category: "Pricing & payment",
    q: "Is the price fixed or hourly?",
    a: "Projects are fixed-price, based on a written scope. If you ask for something outside that scope, we quote it separately before doing any work, so there are no surprise invoices.",
  },
  {
    category: "Pricing & payment",
    q: "How do I pay?",
    a: `We accept ${payments.methods}. A typical schedule is ${payments.schedule}. Monthly plans are billed at the start of each month.`,
  },
  // Timelines & process
  {
    category: "Timelines & process",
    featured: true,
    q: "How long does a project take?",
    a: "A marketing website usually takes 1–2 weeks, an AI agent 3–4 weeks and a web or mobile app 5–6 weeks. Your quote includes a timeline with milestones.",
  },
  {
    category: "Timelines & process",
    q: "How many revisions do I get?",
    a: "We show you working software every week, so feedback happens continuously rather than in big rounds. Each design stage includes two rounds of revisions, and changes within the agreed scope are always included.",
  },
  {
    category: "Timelines & process",
    q: "What do you need from me to start?",
    a: "A main contact who can make decisions, access to any existing accounts we need to connect to, your brand assets and content (or a decision to have us write it), and about an hour a week for the review call.",
  },
  {
    category: "Timelines & process",
    q: "Can you start small and grow?",
    a: "Yes. Many clients start with a single website or AI agent and add to it later. We build in a way that makes that easy.",
  },
  // Ownership & legal
  {
    category: "Ownership & legal",
    featured: true,
    q: "Who owns the code?",
    a: "You do. Once the project is paid for, you own the code, designs and content we create for you. Accounts for hosting, domains and app stores are set up in your business name.",
  },
  {
    category: "Ownership & legal",
    q: "Will you sign an NDA?",
    a: "Yes. We are happy to sign your NDA before discovery, or we can provide our standard mutual NDA.",
  },
  {
    category: "Ownership & legal",
    q: "How do you handle my data and my customers' data?",
    a: "We only access what we need, use reputable cloud providers, and keep sensitive data inside the platforms that are meant to hold it. For healthcare and other regulated clients, we keep sensitive data inside platforms suitable for that use, and agree the necessary data-protection terms before any such data is involved.",
  },
  // Communication
   {
    category: "Communication",
    featured: true,
    q: "You're based in Pakistan. How does the time difference work?",
    a: "We schedule calls and replies within your business hours, whether you're in the US, UK, Europe or the Gulf. At the start of each project we agree a daily overlap window that suits you, and we always reply within 1 business day.",
  },
  {
    category: "Communication",
    q: "How will we communicate?",
    a: "A weekly video call with a live demo, a shared project board you can check at any time, and Slack or WhatsApp for quick questions. We reply within 1 business day, usually much faster.",
  },
  {
    category: "Communication",
    q: "Who will I actually work with?",
    a: "You work directly with the founder, who leads every project. When a project needs an extra specialist, such as a designer, we bring in trusted freelancers and stay responsible for the result.",
  },
  // After launch
  {
    category: "After launch",
    featured: true,
    q: "What happens after launch?",
    a: "Your monthly maintenance plan starts. We monitor your site or app, apply security updates, keep backups, make small changes and send you a monthly report. Larger improvements are quoted separately.",
  },
  {
    category: "After launch",
    q: "Do you provide hosting?",
    a: "Yes. We set up and manage hosting on providers such as Vercel, Azure or AWS, in an account you own. Hosting costs are billed by the provider at cost or included in your plan, depending on your preference.",
  },
  {
    category: "After launch",
    q: "Is maintenance required?",
    a: "Maintenance is part of every engagement because software that is not looked after slowly breaks. Plans are monthly and you can cancel with 30 days' notice. If you leave, we hand over everything cleanly.",
  },
  {
    category: "After launch",
    q: "What if something breaks?",
    a: "Monitoring alerts us to most problems before you notice them. If you spot an issue, message us and we respond within 1 business day, faster for anything that stops your business working.",
  },
];

export const featuredFaqs = faqs.filter((f) => f.featured);
