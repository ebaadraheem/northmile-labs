import type { IconName } from "./services";

export type Industry = {
  slug: string;
  name: string;
  icon: IconName;
  summary: string;
  metaDescription: string;
  problems: string[];
  solutions: { title: string; body: string; service: string }[];
  note?: string;
};

export const industries: Industry[] = [
  {
    slug: "ecommerce-retail",
    name: "E-commerce & Retail",
    icon: "cart",
    summary: "Online stores, shopping assistants and stock systems that keep orders flowing and shelves accurate.",
    metaDescription: "Software and AI for e-commerce and retail: online stores, AI shopping assistants, inventory and order management by Northmile Labs.",
    problems: [
      "Shoppers leave with unanswered questions about sizes, stock or delivery",
      "Stock levels differ between the shop, the website and the spreadsheet",
      "Orders, returns and customer messages spread across several inboxes",
      "Slow product pages losing sales on mobile",
    ],
    solutions: [
      { title: "Fast online store", body: "A store built for speed on mobile, with payments, shipping rules and an admin your team can use.", service: "web-applications-websites" },
      { title: "AI shopping assistant", body: "Answers product questions, recommends items and checks order status any time of day.", service: "ai-agents-automation" },
      { title: "Inventory and order tool", body: "One place for stock, purchase orders and fulfilment across channels.", service: "custom-internal-software" },
    ],
  },
  {
    slug: "clinics-healthcare",
    name: "Clinics & Healthcare Practices",
    icon: "clinic",
    summary: "AI reception, online booking and reminders that reduce missed calls and no-shows.",
    metaDescription: "AI receptionists, online booking and patient communication for dental, medical and wellness clinics, designed to keep patient information secure.",
    problems: [
      "Front desk overwhelmed at peak times, so calls go to voicemail",
      "After-hours enquiries lost to the clinic down the road",
      "No-shows and late cancellations leaving gaps in the schedule",
      "Staff time spent on repeat questions about hours, insurance and prices",
    ],
    solutions: [
      { title: "AI receptionist", body: "Answers calls and messages 24/7, books into your scheduling system and hands urgent cases to staff.", service: "ai-agents-automation" },
      { title: "Online booking and reminders", body: "Self-service booking with SMS or WhatsApp reminders to cut no-shows.", service: "web-applications-websites" },
      { title: "Practice website", body: "A clear, accessible site with services, team, insurance information and booking.", service: "web-applications-websites" },
    ],
    },
  {
    slug: "home-services",
    name: "Home Services",
    icon: "home",
    summary: "Never miss a job request: instant answers, quotes and bookings for plumbers, cleaners, HVAC and more.",
    metaDescription: "AI receptionists, lead follow-up and booking tools for home-service businesses such as HVAC, plumbing, cleaning and landscaping.",
    problems: [
      "Calls missed while the team is on a job",
      "Leads from ads and directories not followed up quickly",
      "Quotes and job details scattered across texts and notes",
    ],
    solutions: [
      { title: "AI call and text answering", body: "Captures job details, gives price ranges you approve and books visits while you work.", service: "ai-agents-automation" },
      { title: "Lead follow-up automation", body: "Every enquiry gets an instant reply and a reminder sequence until it is booked or closed.", service: "ai-agents-automation" },
      { title: "Job management app", body: "Jobs, photos, notes and signatures in one mobile app for your crew.", service: "mobile-apps" },
    ],
  },
  {
    slug: "real-estate",
    name: "Real Estate",
    icon: "building",
    summary: "Respond to every buyer and tenant enquiry quickly, qualify them and book viewings automatically.",
    metaDescription: "Lead qualification agents, listing websites and CRM automation for real-estate agents, brokers and property managers.",
    problems: [
      "Portal enquiries arriving faster than agents can reply",
      "Time wasted on unqualified leads",
      "Viewing schedules managed by back-and-forth messages",
      "Tenant maintenance requests lost in inboxes",
    ],
    solutions: [
      { title: "Lead qualification agent", body: "Asks budget, timeline and needs, then books qualified leads into an agent's calendar.", service: "ai-agents-automation" },
      { title: "Listings website", body: "Fast property search with filters, maps and enquiry forms connected to your CRM.", service: "web-applications-websites" },
      { title: "Tenant request portal", body: "Tenants log issues with photos; your team tracks them to completion.", service: "custom-internal-software" },
    ],
  },
  {
    slug: "restaurants-hospitality",
    name: "Restaurants & Hospitality",
    icon: "fork",
    summary: "Reservations, ordering and guest messages handled smoothly, even on your busiest night.",
    metaDescription: "Reservation agents, online ordering, websites and social media for restaurants, cafes and hospitality businesses.",
    problems: [
      "Phones ringing during service with booking and menu questions",
      "High commission on third-party ordering apps",
      "Inconsistent social media presence",
    ],
    solutions: [
      { title: "Reservation and enquiry agent", body: "Handles bookings, opening hours and menu questions by phone, web chat or WhatsApp.", service: "ai-agents-automation" },
      { title: "Direct online ordering", body: "Your own ordering page, so you keep more of each order.", service: "web-applications-websites" },
      { title: "Social media management", body: "Regular, appetising content and quick replies to guest messages.", service: "social-media-management" },
    ],
  },
  {
    slug: "professional-services",
    name: "Professional Services",
    icon: "briefcase",
    summary: "Client intake, document handling and portals for law firms, accountants, consultants and agencies.",
    metaDescription: "Client intake automation, document processing and client portals for law firms, accounting practices and consultancies.",
    problems: [
      "Hours spent on intake calls with prospects who are not a fit",
      "Documents chased and re-typed by hand",
      "Clients emailing for status updates",
    ],
    solutions: [
      { title: "Intake and qualification agent", body: "Collects the facts of each enquiry, checks fit and books consultations.", service: "ai-agents-automation" },
      { title: "Document processing", body: "Extracts data from forms, invoices and statements into your systems for review.", service: "ai-agents-automation" },
      { title: "Client portal", body: "Secure uploads, status updates and invoices in one place.", service: "web-applications-websites" },
    ],
  },
];

export const getIndustry = (slug: string) => industries.find((i) => i.slug === slug);
