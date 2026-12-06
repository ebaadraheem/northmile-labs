import type { Field } from "./SmartForm";
import { services } from "@/content/data/services";

export const contactFields: Field[] = [
  { type: "text", name: "name", label: "Your name", required: true, autoComplete: "name", half: true },
  { type: "email", name: "email", label: "Work email", required: true, autoComplete: "email", half: true },
  { type: "tel", name: "phone", label: "Phone or WhatsApp", autoComplete: "tel", half: true },
  { type: "text", name: "company", label: "Company", autoComplete: "organization", half: true },
  { type: "textarea", name: "message", label: "How can we help?", required: true, rows: 5, minLength: 10, placeholder: "A sentence or two is plenty." },
];

export const briefFields: Field[] = [
  { type: "text", name: "name", label: "Your name", required: true, autoComplete: "name", half: true },
  { type: "email", name: "email", label: "Work email", required: true, autoComplete: "email", half: true },
  { type: "text", name: "company", label: "Company name", required: true, autoComplete: "organization", half: true },
  { type: "url", name: "website", label: "Current website", placeholder: "https://", half: true },
  {
    type: "select", name: "business_type", label: "Business type", required: true, half: true,
    options: [
      { value: "ecommerce-retail", label: "E-commerce or retail" },
      { value: "clinic-healthcare", label: "Clinic or healthcare practice" },
      { value: "home-services", label: "Home services" },
      { value: "real-estate", label: "Real estate" },
      { value: "restaurant-hospitality", label: "Restaurant or hospitality" },
      { value: "professional-services", label: "Professional services" },
      { value: "startup", label: "Startup or new product" },
      { value: "other", label: "Other" },
    ],
  },
  {
    type: "select", name: "service", label: "Service you need", required: true, half: true,
    options: [...services.map((s) => ({ value: s.slug, label: s.name })), { value: "not-sure", label: "Not sure yet" }],
  },
  {
    type: "select", name: "budget", label: "Budget range (USD)", required: true, half: true,
    options: [
      { value: "under-5k", label: "Under $5,000" },
      { value: "5-10k", label: "$5,000 – $10,000" },
      { value: "10-25k", label: "$10,000 – $25,000" },
      { value: "25-50k", label: "$25,000 – $50,000" },
      { value: "50k-plus", label: "$50,000+" },
      { value: "monthly", label: "Monthly plan / retainer" },
      { value: "not-sure", label: "Not sure yet" },
    ],
  },
  {
    type: "select", name: "timeline", label: "Ideal timeline", required: true, half: true,
    options: [
      { value: "asap", label: "As soon as possible" },
      { value: "1-3-months", label: "Within 1–3 months" },
      { value: "3-6-months", label: "Within 3–6 months" },
      { value: "exploring", label: "Just exploring" },
    ],
  },
  {
    type: "select", name: "plan", label: "Engagement model", half: true,
    options: [
      { value: "launch", label: "Launch (fixed-price project)" },
      { value: "growth", label: "Growth (project + retainer)" },
      { value: "partner", label: "Partner (dedicated monthly team)" },
      { value: "ai-agent", label: "AI Agent setup + monthly plan" },
      { value: "not-sure", label: "Not sure yet" },
    ],
  },
  { type: "tel", name: "phone", label: "Phone or WhatsApp", autoComplete: "tel", half: true },
  {
    type: "textarea", name: "description", label: "Describe the project", required: true, rows: 7, minLength: 30,
    placeholder: "What problem are you trying to solve? What tools do you use today? What would success look like in six months?",
  },
];

export const careersFields: Field[] = [
  { type: "text", name: "name", label: "Full name", required: true, autoComplete: "name", half: true },
  { type: "email", name: "email", label: "Email", required: true, autoComplete: "email", half: true },
  {
    type: "select", name: "specialty", label: "Specialty", required: true, half: true,
    options: [
      { value: "frontend", label: "Front-end (React / Next.js)" },
      { value: "backend", label: "Back-end (Node.js / Python)" },
      { value: "mobile", label: "Mobile (React Native)" },
      { value: "ai", label: "AI / LLM engineering" },
      { value: "design", label: "UI/UX or brand design" },
      { value: "social", label: "Social media / content" },
      { value: "devops", label: "DevOps / cloud" },
      { value: "other", label: "Other" },
    ],
  },
  { type: "text", name: "location", label: "Location and time zone", required: true, half: true, placeholder: "e.g. Lahore, PKT" },
  { type: "url", name: "portfolio", label: "Portfolio, GitHub or LinkedIn", required: true, placeholder: "https://" },
  { type: "textarea", name: "message", label: "Tell us about your best recent project", required: true, rows: 5, minLength: 30 },
];
