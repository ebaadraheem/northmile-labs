"""Generate MDX case studies + copy media into the site. usage: python3 casestudies.py /path/to/site"""
import os, sys, shutil, importlib.util
from PIL import Image
ROOT = os.path.dirname(os.path.abspath(__file__))
SITE = sys.argv[1]
sys.path.insert(0, os.path.join(ROOT, "kit"))

AI, WEB, MOB, INT, SOC, MNT = "ai-agents-automation", "web-applications-websites", "mobile-apps", "custom-internal-software", "social-media-management", "maintenance-hosting-support"

CS = [
 dict(slug="hvac-missed-call-text-back", service=AI, order=4, cover="receptionist", industry="Home services",
   title="Missed-call text-back for an HVAC company",
   summary="When a call goes unanswered, an AI agent texts back within seconds, qualifies the job and books it into the technician schedule.",
   tags=["AI agent", "SMS", "Scheduling", "Lead capture"], stack=["Python", "LangGraph", "OpenAI / Anthropic API", "Twilio SMS", "Field-service scheduling API", "Next.js dashboard"], timeline="3–5 weeks (estimate)",
   problem="A heating and cooling company with four technicians misses calls all day, because the owner and techs are on jobs. Most missed callers never leave a voicemail; they ring the next company on the list. Evening and weekend calls during heat waves are the most valuable and the most likely to be missed.",
   approach=["**Reply in seconds.** The moment a call is missed, the agent sends a friendly text from the business number.",
             "**Qualify like the office would.** It asks about the system, its age and the urgency, using the company's own question list and service area.",
             "**Offer a real slot.** It checks the technician calendar, quotes the approved diagnostic fee and books the visit.",
             "**Escalate what matters.** Leaks, no heat in winter or anything unusual goes straight to the on-call tech by SMS."],
   arch=["**Telephony:** a missed-call webhook from the phone provider triggers the agent.", "**Agent:** explicit conversation steps with guardrails; it can only quote prices from an approved list.",
         "**Scheduling:** two-way sync with the field-service calendar, so bookings land with job notes for the tech.", "**Dashboard:** every lead with source, urgency, outcome and an AI summary."],
   shots={"dashboard": "Lead inbox: every missed call, web form and ad lead with urgency and outcome", "phones": "The customer's text conversation, and the job as the technician sees it next morning"},
   video="A missed call turns into a booked job by text, start to finish",
   outcomes=["Every missed call gets a reply within seconds, day or night.", "More of those callers booked, instead of lost to competitors.", "Technicians arrive knowing the system, age and symptoms.", "A clear view of where leads come from and which ones convert."],
   maint="Monthly review of conversations, price list and service-area updates, seasonal question changes (cooling vs heating) and a short report."),
 dict(slug="real-estate-lead-qualifier", service=AI, order=5, cover="receptionist", industry="Real estate",
   title="Lead qualification agent for a real-estate brokerage",
   summary="A website and portal assistant that answers listing questions, checks finance and timeline, and books viewings straight into agent calendars.",
   tags=["AI agent", "Web chat", "CRM", "Calendar"], stack=["Next.js", "OpenAI / Anthropic API", "LangGraph", "CRM API", "Google / Microsoft calendar", "PostgreSQL"], timeline="4–6 weeks (estimate)",
   problem="A 12-agent brokerage receives enquiries from its website, property portals and WhatsApp faster than agents can reply. Hot buyers wait hours for an answer, while agents spend time on people who are a year away from buying.",
   approach=["**Answer listing questions instantly** from the listing data: price, rooms, schools, parking, availability.", "**Qualify politely:** buying or renting, finance status, budget, timeline and must-haves.",
             "**Book viewings** in the listing agent's real calendar, and send a confirmation.", "**Score and route** every lead, and put early-stage buyers into a useful monthly listings email instead of a sales call."],
   arch=["**Channels:** website chat widget, portal email parsing and WhatsApp Business.", "**Knowledge:** live listing feed, so answers never go stale.", "**CRM sync:** contact, score, transcript summary and viewing created automatically.", "**Rules:** the brokerage sets which questions to ask and which agent gets which area."],
   shots={"leads": "Leads ranked by score, with the qualification summary and suggested next step", "listing-chat": "The assistant on a listing page after booking a viewing"},
   video="A buyer asks about a listing and books a Saturday viewing in under a minute",
   outcomes=["Every enquiry answered within seconds, including evenings.", "Agents spend their time on qualified buyers and sellers.", "Viewings booked without phone tag.", "Consistent notes in the CRM for every lead."],
   maint="Monthly tuning of questions and routing, checks on the listing feed, and a report on lead sources and conversion."),
 dict(slug="invoice-processing-accounting", service=AI, order=6, cover="inventory", industry="Professional services",
   title="Invoice and receipt processing for an accounting firm",
   summary="Documents from email and a client portal are read automatically, checked, and queued for one-click approval and export.",
   tags=["Document AI", "Automation", "Review queue", "Accounting export"], stack=["Python", "Vision-capable LLM API", "Azure Blob Storage", "PostgreSQL", "Next.js", "Accounting software API"], timeline="4–8 weeks (estimate)",
   problem="A small bookkeeping firm handles invoices and receipts for 60 clients. Staff re-type vendor names, dates, amounts and tax from PDFs and phone photos, which is slow, error-prone and piles up at month end.",
   approach=["**Collect documents automatically** from a shared inbox and a simple client upload portal.", "**Extract the fields** that matter: vendor, invoice number, dates, line items, tax and total.",
             "**Check the maths.** Line items plus tax must equal the total; anything that doesn't add up, or a vendor never seen before, goes to a person.", "**Approve and export** high-confidence documents in batches to the accounting system."],
   arch=["**Extraction:** a vision-capable model reads PDFs and photos; results are validated with plain rules, not just trusted.", "**Confidence scoring:** per field, with the reason for any low score shown to the reviewer.",
         "**Review UI:** the document and extracted fields side by side, with one-click fixes.", "**Audit trail:** who approved what, and the original file kept with every record."],
   shots={"inbox": "The document inbox: read, checked and ready to approve", "review": "A low-confidence invoice: the totals don't match, so a person confirms"},
   video="New documents are read, checked and approved in one batch",
   outcomes=["Most documents approved in a click instead of typed.", "Errors caught by arithmetic checks before they reach the books.", "Month-end backlogs shrink.", "A searchable record of every document and approval."],
   maint="Monthly accuracy review, new vendor rules, and updates when clients' document formats change."),
 dict(slug="restaurant-online-ordering", service=WEB, order=7, cover="shop", industry="Restaurants & hospitality",
   title="Website and direct online ordering for a restaurant",
   summary="A fast restaurant website with its own ordering, live order status and a built-in rewards program, so fewer orders go through high-commission apps.",
   tags=["Next.js", "Online ordering", "Payments", "Kitchen display"], stack=["Next.js", "TypeScript", "PostgreSQL", "Stripe", "Twilio SMS", "Vercel"], timeline="5–8 weeks (estimate)",
   problem="A busy curry and grill restaurant takes a third of its orders through delivery marketplaces that charge high commission. Its own website is slow, the menu is a PDF, and phone orders tie up staff during the dinner rush.",
   approach=["**A fast, photo-led website** with the menu as real pages, good for search and quick on phones.", "**Direct ordering** for pickup and local delivery, with spice levels, sides and saved cards.",
             "**A kitchen board** that shows new, preparing and ready orders with timers.", "**Rewards built in:** every 8th order earns a free main, which brings customers back to order direct."],
   arch=["**Storefront:** Next.js pages generated ahead of time; menu edits publish instantly.", "**Ordering + payments:** Stripe checkout, tax and tips, with order webhooks.",
         "**Kitchen display:** a tablet view that updates live, plus SMS updates to customers.", "**Admin:** menu, stock-outs, prep time and online-ordering pause switch."],
   shots={"website": "Homepage: clear call to order direct, hours and benefits", "kitchen": "Kitchen board during Friday dinner service"},
   video="Ordering a dish for pickup on a phone, from menu to confirmation",
   outcomes=["More orders placed direct, with no marketplace commission.", "Fewer phone orders during service.", "Customers see exactly when food is ready.", "A rewards program that encourages repeat direct orders."],
   maint="Monthly updates, menu and price changes on request, payment and SMS monitoring, and a sales summary."),
 dict(slug="law-firm-website-intake", service=WEB, order=8, cover="shop", industry="Professional services",
   title="Law firm website with a structured case-review intake",
   summary="A clear, trustworthy website and a mobile-friendly case-review form that sorts enquiries by practice area, fit and urgency.",
   tags=["Website", "Intake form", "Triage dashboard", "Accessibility"], stack=["Next.js", "TypeScript", "PostgreSQL", "Azure Blob Storage", "Resend email", "Vercel"], timeline="4–6 weeks (estimate)",
   problem="A two-partner employment and family law firm relies on phone calls for new enquiries. Calls arrive while attorneys are in meetings, details get lost, and urgent deadlines (like a severance offer that expires in two weeks) aren't spotted quickly.",
   approach=["**A plain-language website** that explains practice areas, fees and what to expect.", "**A three-step case review** that asks the right questions for each practice area, in everyday words.",
             "**Secure document upload** straight into the case file.", "**Automatic triage:** practice area, fit and deadlines flagged, with a conflict-check status for the team."],
   arch=["**Website:** Next.js with accessible forms (WCAG 2.1 AA target).", "**Intake:** validated multi-step form with file uploads to private storage.",
         "**Triage dashboard:** filters by area and urgency, with an intake summary for the attorney.", "**Notifications:** instant acknowledgement to the prospect, alerts to the firm for urgent cases."],
   shots={"website": "Homepage with a clear route to a free case review", "intake-triage": "Triage view with an intake summary and the key deadline highlighted"},
   video="Submitting a case review on a phone, including documents",
   outcomes=["Enquiries captured 24/7 with the right details the first time.", "Urgent deadlines visible to an attorney immediately.", "Less time on calls with people outside the firm's practice areas.", "A consistent, professional first impression."],
   maint="Monthly updates and backups, form and content changes, and a report on enquiries by practice area."),
 dict(slug="property-tenant-portal", service=WEB, order=9, cover="shop", industry="Property management",
   title="Resident portal and maintenance tracking for a property manager",
   summary="Residents pay rent, log repairs with photos and see updates; managers track every request from report to done.",
   tags=["Customer portal", "Payments", "Maintenance", "Mobile web"], stack=["Next.js", "TypeScript", "PostgreSQL", "Stripe ACH", "Azure", "Twilio SMS"], timeline="8–12 weeks (estimate)",
   problem="A company managing 126 units across four buildings collects rent by check and takes repair requests by phone, text and email. Requests get lost, residents chase updates, and nobody can see how long repairs take.",
   approach=["**One resident portal** for rent, AutoPay, receipts, documents and building notices.", "**Repair requests in 30 seconds:** category, description, photos and entry permission.",
             "**A manager board** to assign vendors, schedule visits and close jobs with invoices attached.", "**Automatic updates** to residents at every step."],
   arch=["**Portal:** mobile-first web app, installable on phones, with secure sign-in.", "**Payments:** bank-transfer rent with AutoPay and receipts.",
         "**Requests:** workflow from new → scheduled → in progress → done, with vendor assignment.", "**Reporting:** rent collected, online payment share and average time to fix."],
   shots={"tenant-portal": "Resident home: rent, requests, payments and building notices", "manager-board": "Manager's requests board across all buildings"},
   video="A resident reports a dripping faucet with a photo and gets a visit scheduled",
   outcomes=["Faster, more reliable rent collection with AutoPay.", "Every repair tracked; nothing lost in an inbox.", "Residents informed without calling the office.", "Clear numbers on repair times and vendor performance."],
   maint="Monthly security updates, payment monitoring, small feature requests and a quarterly review with the manager."),
 dict(slug="fitness-class-booking-app", service=MOB, order=10, cover="receptionist", industry="Fitness & wellness",
   title="Class booking app for an indoor cycling studio",
   summary="An iOS and Android app to book classes and pick a bike, manage class packs and auto-fill waitlists, with a simple admin for the studio.",
   tags=["React Native", "Bookings", "Payments", "Push notifications"], stack=["React Native (Expo)", "TypeScript", "Node.js", "PostgreSQL", "Stripe", "Push notifications"], timeline="8–12 weeks (estimate)",
   problem="A cycling studio uses a generic booking tool that charges per member and feels clunky on phones. Members can't pick their favourite bike, waitlists are managed by hand, and some quiet classes run half empty.",
   approach=["**Book in two taps:** see live spots, pick a bike from the seat map, confirm.", "**Packs and memberships** bought in the app, with credits and expiry shown clearly.",
             "**Waitlists that fill themselves** when someone cancels.", "**Smart pushes** to members likely to fill quiet classes."],
   arch=["**App:** one React Native codebase for iOS and Android.", "**Backend:** class schedule, seat map, credits and waitlist logic with a full audit trail.",
         "**Payments:** in-app purchase of packs through Stripe.", "**Admin:** today's classes, fill rates and member management."],
   shots={"app-screens": "Schedule, bike picker and pass screens", "studio-admin": "Studio admin: today's classes, fill rates and suggestions"},
   video="Booking a class and choosing a bike in under 10 seconds",
   outcomes=["Faster booking and fewer no-shows thanks to reminders.", "Higher class fill through waitlists and targeted pushes.", "No per-member fees to a third-party platform.", "A branded app members use every week."],
   maint="Monthly updates, new iOS and Android version testing, store submissions and small feature requests."),
 dict(slug="field-service-cleaning-app", service=MOB, order=11, cover="inventory", industry="Cleaning services",
   title="Field app for a residential cleaning company",
   summary="Cleaners see their day, tick off room-by-room checklists with photos and collect a client signature; the office watches progress live.",
   tags=["React Native", "Offline", "Photos", "Dispatch"], stack=["React Native (Expo)", "TypeScript", "Node.js", "PostgreSQL", "Azure Blob Storage", "Maps API"], timeline="8–10 weeks (estimate)",
   problem="A cleaning company with six cleaners runs on WhatsApp messages and paper job sheets. Access notes get missed, clients dispute what was cleaned, and the office can't see who is running late.",
   approach=["**One list of today's jobs** with addresses, access codes and notes.", "**Checklists and before/after photos** per room, working offline.",
             "**Client sign-off on the phone**, with a photo report emailed automatically.", "**A live dispatch view** of who is on site, driving or late."],
   arch=["**App:** offline-first React Native; syncs when signal returns.", "**Media:** compressed photo uploads to private cloud storage.",
         "**Dispatch:** live job status and map for the office.", "**Reports:** automatic PDF summary per job."],
   shots={"app-screens": "Jobs, checklist with photos, and client sign-off", "dispatch": "Office dispatch: live map and job progress"},
   video="Completing a deep clean: checklist, photos, signature and report",
   outcomes=["Fewer disputes, thanks to photo reports.", "No missed access notes or tasks.", "The office knows about delays before clients call.", "Paper job sheets gone."],
   maint="Monthly app updates, OS compatibility testing, checklist changes and support for new cleaners."),
 dict(slug="cafe-loyalty-app", service=MOB, order=12, cover="shop", industry="Restaurants & hospitality",
   title="Order-ahead and loyalty app for a café",
   summary="Customers reorder their usual in one tap, add a morning deal, pick up without queuing and collect digital stamps.",
   tags=["React Native", "Order ahead", "Loyalty", "Analytics"], stack=["React Native (Expo)", "TypeScript", "Node.js", "PostgreSQL", "Stripe", "POS integration"], timeline="8–10 weeks (estimate)",
   problem="A two-location café has a long queue between 8 and 10 AM, and some regulars leave rather than wait. Paper stamp cards get lost, and the owner has no way to reach customers with an offer.",
   approach=["**Order ahead** with saved favourites and a pickup time.", "**Digital stamps** that add themselves with every order.",
             "**Morning offers** that lift the average order.", "**An owner dashboard** with peak times, top items and win-back campaigns."],
   arch=["**App:** React Native for iOS and Android.", "**Orders:** sent to the point-of-sale and a barista screen, with live status to the customer.",
         "**Loyalty:** stamp and reward logic on the server, so it can't be gamed.", "**Messaging:** push offers to segments such as lapsed regulars."],
   shots={"app-screens": "Home and rewards, order ahead, and live order status", "owner-dashboard": "Owner dashboard: app orders by hour and top items"},
   video="Reordering the usual, adding a pastry deal and collecting a stamp",
   outcomes=["Shorter morning queues.", "Higher average order with simple offers.", "Regulars come back more often with digital rewards.", "A direct way to reach customers."],
   maint="Monthly updates, menu and offer changes, OS testing and store submissions."),
 dict(slug="auto-repair-job-board", service=INT, order=13, cover="inventory", industry="Auto services",
   title="Job board and text approvals for an auto repair shop",
   summary="Every car in the shop on one board, from check-in to pickup, with estimates approved by customers through a text link.",
   tags=["Internal tool", "Kanban", "SMS approvals", "Estimates"], stack=["Next.js", "TypeScript", "Node.js", "PostgreSQL", "Twilio SMS", "Azure"], timeline="6–8 weeks (estimate)",
   problem="A four-bay repair shop tracks jobs on a whiteboard and calls customers to approve estimates. Calls go unanswered, cars sit waiting, and nobody can see at a glance what's blocking each bay.",
   approach=["**A live job board** with columns from checked in to ready for pickup.", "**Estimates with photos** texted to the customer, approved with one tap.",
             "**Automatic status texts** so customers stop calling to ask.", "**Simple numbers:** cars in the shop, waiting on approval, approved value today."],
   arch=["**Web app:** board on the shop TV and tablets, detail view for service writers.", "**Estimates:** parts and labour lines, inspection photos, approval link with audit trail.",
         "**Messaging:** two-way SMS with templates.", "**History:** every vehicle's visits and reminders for the next service."],
   shots={"job-board": "The shop board: every vehicle and what it's waiting on", "job-detail": "Job detail: estimate, inspection photos and timeline"},
   video="A customer approves an estimate by text and the car moves into repair",
   outcomes=["Faster approvals and fewer idle bays.", "Fewer \"is my car ready?\" calls.", "Clear visibility for the owner.", "Estimates backed by photos, which builds trust."],
   maint="Monthly updates and backups, new estimate templates and small workflow changes."),
 dict(slug="solar-crm-pipeline", service=INT, order=14, cover="inventory", industry="Solar & energy",
   title="Sales CRM and quote builder for a solar installer",
   summary="A focused pipeline for leads, surveys, proposals and installs, plus a quote builder that turns a roof and a bill into a clear proposal.",
   tags=["CRM", "Quote builder", "E-signature", "Pipeline"], stack=["Next.js", "TypeScript", "PostgreSQL", "E-signature API", "Calendar API", "Azure"], timeline="8–12 weeks (estimate)",
   problem="A residential solar installer manages deals in a spreadsheet and builds proposals by hand in a slide tool. Quotes take hours, follow-ups slip, and the owner can't forecast installs.",
   approach=["**A pipeline built for solar:** new lead → survey → proposal → signed → install.", "**A quote builder** that sizes the system, applies incentives and shows savings clearly.",
             "**One-click proposals** sent for e-signature, with automatic follow-up reminders.", "**Forecasts** from real pipeline stages, not guesses."],
   arch=["**Web app:** pipeline board, deal pages and quote builder.", "**Pricing engine:** panel, battery and labour rules the owner controls.",
         "**Documents:** branded PDF proposals and e-signature.", "**Integrations:** calendar for surveys, email for follow-ups."],
   shots={"pipeline": "Pipeline: every deal by stage, with value and next step", "quote-builder": "Quote builder: system size, price, financing and 25-year savings"},
   video="Adjusting a system size and sending the proposal for e-signature",
   outcomes=["Proposals in minutes instead of hours.", "No forgotten follow-ups.", "A forecast the owner can trust.", "Consistent, professional proposals."],
   maint="Monthly updates, price and incentive rule changes, and new proposal templates."),
 dict(slug="event-rental-availability", service=INT, order=15, cover="inventory", industry="Events & rentals",
   title="Availability calendar and delivery planning for an event rental company",
   summary="Live stock by day, automatic double-booking checks and delivery sheets for every truck.",
   tags=["Internal tool", "Availability", "Bookings", "Logistics"], stack=["Next.js", "TypeScript", "Node.js", "PostgreSQL", "Maps API", "Stripe"], timeline="8–10 weeks (estimate)",
   problem="An event rental company books chairs, tables, marquees and lighting from a shared spreadsheet. On busy weekends items get double-booked, and drivers work from handwritten notes.",
   approach=["**An availability calendar** showing every item and booking by day.", "**Automatic checks** when quoting: what's free, what's short, and smart alternatives.",
             "**Delivery and collection sheets** per truck, with load checklists and client notes.", "**Online deposits** to confirm bookings."],
   arch=["**Inventory model:** stock per item, with holds, bookings, returns and maintenance.", "**Booking engine:** date-range availability and conflict detection.",
         "**Logistics:** route sheets per truck and ETA texts to clients.", "**Payments:** deposit links and balance tracking."],
   shots={"availability": "Availability calendar for the week", "deliveries": "Saturday's delivery route with load checklist and client notes"},
   video="A new booking is checked, adjusted and confirmed without a double-booking",
   outcomes=["No more double-booked weekends.", "Faster, more confident quotes.", "Drivers with clear, complete instructions.", "Better use of stock on busy dates."],
   maint="Monthly updates and backups, new item categories and seasonal pricing changes."),
 dict(slug="bakery-social-content", service=SOC, order=16, cover="shop", industry="Bakery & food",
   title="Social media management for a neighbourhood bakery",
   summary="A monthly content plan, on-brand posts and reels, quick replies to comments and DMs, and approvals from the owner's phone.",
   tags=["Content plan", "Design", "Community replies", "Approvals"], stack=["Content calendar", "Figma", "Scheduling tools", "Meta Business Suite"], timeline="1–2 weeks to start, then monthly",
   problem="A busy bakery posts when someone remembers, usually late at night. Comments and DMs about custom cakes go unanswered for days, and there's no plan around seasonal specials.",
   approach=["**A monthly plan** built around the bakery's calendar: specials, holidays and behind-the-scenes.", "**Consistent design** using a simple brand kit, so the grid looks like one bakery.",
             "**Approvals in one tap** from the owner's phone.", "**Same-day replies** to comments and DMs, with cake enquiries passed on with the details."],
   arch=["**Planning:** shared calendar with post types and dates.", "**Production:** photos and short videos edited to the brand kit.",
         "**Publishing:** scheduled across Instagram, Facebook and TikTok.", "**Reporting:** monthly reach, engagement and enquiries."],
   shots={"content-calendar": "June content plan with posts, reels, stories and promos", "profile-replies": "A consistent profile grid, and comments answered the same day"},
   video="The owner approves next week's posts from their phone",
   outcomes=["Regular posting without the owner's evenings.", "Faster replies, so fewer lost cake orders.", "A recognisable, consistent look.", "Clear monthly numbers on what's working."],
   maint="Monthly: new plan, production, posting, replies and a report with recommendations."),
 dict(slug="medspa-monthly-report", service=SOC, order=17, cover="shop", industry="Health & beauty",
   title="Content and monthly reporting for a skin clinic",
   summary="Educational carousels and reels, careful review of medical claims, and a plain-English monthly report that links social activity to consult enquiries.",
   tags=["Reporting", "Carousels", "Reels", "Compliance review"], stack=["Figma", "Scheduling tools", "Meta Business Suite", "Looker Studio"], timeline="1–2 weeks to start, then monthly",
   problem="A skin clinic posts promotional images that get little engagement, and the owner can't tell whether social media brings in any consults. Medical claims in captions also need careful wording.",
   approach=["**Educational content** (myths, before/after with consent, meet the team) instead of only promotions.", "**Clinical review:** every claim checked by a clinician before posting.",
             "**A design board** for carousels so the owner sees the whole post before approving.", "**A monthly report** that connects reach and DMs to booked consults."],
   arch=["**Design:** brand kit with fonts, colours and slide layouts.", "**Workflow:** draft → clinician check → owner approval → scheduled.",
         "**Tracking:** link-in-bio and DM tagging to count enquiries from social.", "**Reports:** shared link and PDF each month."],
   shots={"monthly-report": "Monthly report: reach, engagement, enquiries and next month's plan", "design-board": "Design board for a five-slide educational carousel"},
   video="The monthly report, with numbers and recommendations",
   outcomes=["Higher engagement from useful content.", "Clear evidence of which posts lead to consults.", "Safe, reviewed wording on medical topics.", "A plan that improves each month."],
   maint="Monthly content, clinician review workflow, posting, replies and the report."),
 dict(slug="realtor-brand-templates", service=SOC, order=18, cover="shop", industry="Real estate",
   title="Listing post templates for a real-estate team",
   summary="A branded template kit that turns a listing number into ready-to-post graphics and captions for every platform.",
   tags=["Templates", "Brand kit", "Scheduling", "Automation"], stack=["Figma", "Next.js", "Listing feed (MLS) API", "Scheduling tools"], timeline="2–3 weeks to set up, then monthly",
   problem="A real-estate team's listing posts all look different because each agent makes their own. It takes about an hour per post, so many listings never get posted at all.",
   approach=["**A template kit** for just listed, open house, under contract, sold, market updates and agent intros.", "**Fill from the listing:** paste a listing number and the details and photos fill in.",
             "**Every size at once:** feed, story and LinkedIn versions together.", "**A weekly schedule** managed for the team, with results tracked."],
   arch=["**Templates:** designed in the team's brand, exported as code-driven layouts.", "**Data:** listing feed lookup for address, price, rooms and photos.",
         "**Publishing:** scheduled to Instagram, Facebook and LinkedIn.", "**Reporting:** reach and leads from listing posts."],
   shots={"template-kit": "The template kit in the team's brand", "weekly-schedule": "This week's scheduled posts across platforms"},
   video="Creating a just-listed post from a listing number",
   outcomes=["A listing post in minutes, not an hour.", "One consistent brand across every agent.", "Every listing promoted, every time.", "Visible results from listing posts."],
   maint="Monthly scheduling, new templates for campaigns, and a short results report."),
 dict(slug="ecommerce-uptime-monitoring", service=MNT, order=19, cover="inventory", industry="E-commerce & retail",
   title="Monitoring and monthly care for an online store",
   summary="Uptime and checkout checks every minute, fast incident response, safe updates and a plain-English monthly report.",
   tags=["Monitoring", "Incident response", "Updates", "Reports"], stack=["Next.js", "Vercel", "Uptime monitoring", "Error tracking", "Stripe", "GitHub"], timeline="1 week to onboard, then monthly",
   problem="A small online clothing store only finds out about problems when customers email. A broken checkout on a Saturday night can cost a weekend of sales before anyone notices.",
   approach=["**Check what matters every minute:** homepage, product pages, checkout, payments, emails, SSL and backups.", "**Alert a person, fast,** with a clear owner and response time.",
             "**Fix safely:** test on a copy, roll back if needed, and pin risky dependencies.", "**Explain it plainly** in a monthly report."],
   arch=["**Monitoring:** synthetic checks from several regions, including a test checkout.", "**Alerting:** SMS and chat alerts with an on-call rota.",
         "**Deploys:** preview environments and instant rollback.", "**Backups:** nightly, with monthly restore tests."],
   shots={"status": "Status dashboard: checks, response time and incident log", "monthly-report": "The monthly care report the store owner receives"},
   video="A checkout incident detected, fixed and explained in 14 minutes",
   outcomes=["Problems caught before customers notice.", "Short, well-handled incidents.", "Updates applied regularly and safely.", "An owner who knows exactly what was done."],
   maint="This is the maintenance plan itself: monitoring, updates, backups, small changes and the monthly report."),
 dict(slug="legacy-site-takeover-audit", service=MNT, order=20, cover="inventory", industry="Travel & tourism",
   title="Takeover audit and fix plan for a neglected website",
   summary="A one-week audit of an older website, a fixed-price plan to make it safe and fast, then ongoing care.",
   tags=["Audit", "Security", "Speed", "SEO"], stack=["WordPress", "Staging environment", "Off-site backups", "Image CDN", "Uptime monitoring"], timeline="1-week audit + 2-week fix plan (estimate)",
   problem="A kayak tour company's website was built years ago and nobody has updated it since the original developer left. It still takes bookings, but it's slow on phones and the owner is worried about security.",
   approach=["**Audit first, change nothing:** a read-only review of security, backups, speed, SEO and accessibility.", "**Explain it plainly,** with every finding ranked by severity.",
             "**Fix in a fixed-price plan:** security first, then speed and SEO.", "**Keep it healthy** with monthly care afterwards."],
   arch=["**Safety:** full off-site backup and a staging copy before any update.", "**Security:** core and plugin updates, abandoned plugins replaced.",
         "**Speed:** compressed images and video, caching and a CDN.", "**SEO:** sitemap, redirects for old pages, fixed broken links."],
   shots={"audit-overview": "Audit overview: scores, findings and the two-week fix plan", "before-after": "Results after the fix plan"},
   video="The audit scan runs and findings are ranked by severity",
   outcomes=["Known security holes closed.", "Real backups that have been test-restored.", "Much faster pages on phones.", "A clear plan and price before any work starts."],
   maint="Monthly care after the fix plan: updates, backups, monitoring and small content changes."),
 dict(slug="mobile-app-maintenance", service=MNT, order=21, cover="inventory", industry="Field inspections",
   title="Ongoing maintenance for a field inspection app",
   summary="Crash monitoring, OS readiness testing, staged releases and store submissions for an iOS and Android app used by 1,900 inspectors.",
   tags=["App maintenance", "Releases", "Crash monitoring", "OS updates"], stack=["React Native", "Crash reporting", "CI/CD", "TestFlight / Play testing", "App Store Connect", "Google Play Console"], timeline="2-week takeover, then monthly",
   problem="An inspection company's app works, but every new iOS or Android version risks breaking the camera or background uploads. Releases are irregular and crashes are only noticed when inspectors complain.",
   approach=["**Watch app health:** crash-free users, store ratings and open issues.", "**Test new OS versions early,** in beta, before inspectors upgrade.",
             "**Release safely:** automated tests, real-device testing, beta testers, then staged rollout.", "**Handle the stores:** submissions, review responses and release notes."],
   arch=["**Pipeline:** automated builds and tests on every change.", "**Testing:** simulators plus a set of real devices, including beta OS versions.",
         "**Rollout:** 10% → 50% → 100%, halted automatically if crash rates rise.", "**Reporting:** monthly health report and roadmap."],
   shots={"app-health": "App health: crash-free users, releases and OS readiness", "release-pipeline": "A release moving through the pipeline to 100% rollout"},
   video="Release 3.8.2 goes from build to 100% rollout",
   outcomes=["Fewer crashes and better store ratings.", "No surprises when Apple or Google release a new OS.", "Predictable, low-risk releases.", "A clear record of every change."],
   maint="This is the maintenance plan itself: monitoring, OS testing, releases, store management and monthly reporting."),
]

def load(slug):
    spec = importlib.util.spec_from_file_location(slug, os.path.join(ROOT, "specs", slug + ".py"))
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m

for c in CS:
    slug = c["slug"]; src = os.path.join(ROOT, "final", slug); dst = os.path.join(SITE, "public", "work", slug)
    os.makedirs(dst, exist_ok=True)
    m = load(slug)
    shot_names = [s[0] for s in m.SHOTS]
    dims = {}
    for n in shot_names:
        shutil.copy(os.path.join(src, n + ".webp"), os.path.join(dst, n + ".webp"))
        dims[n] = Image.open(os.path.join(src, n + ".webp")).size
    vw, vh = int(m.VIDEO[1] * 1.5), int(m.VIDEO[2] * 1.5)
    shutil.copy(os.path.join(src, "video.mp4"), os.path.join(dst, "video.mp4"))
    shutil.copy(os.path.join(src, "video-poster.webp"), os.path.join(dst, "video-poster.webp"))
    base = f"/work/{slug}"
    fm = "\n".join([
        "---", f'title: "{c["title"]}"', f'summary: "{c["summary"]}"', f'industry: "{c["industry"]}"', f'service: "{c["service"]}"',
        "tags: [" + ", ".join(f'"{t}"' for t in c["tags"]) + "]", f'image: "{base}/{shot_names[0]}.webp"', f'cover: "{c["cover"]}"', 'date: "2026-12-01"', f'order: {c["order"]}',
        "stack: [" + ", ".join(f'"{t}"' for t in c["stack"]) + "]", f'timeline: "{c["timeline"]}"', "---"])
    sh = lambda n: f'<Screenshot src="{base}/{n}.webp" width="{dims[n][0]}" height="{dims[n][1]}" label="{c["shots"][n]}" />'
    body = f"""
<Callout>
This is a **demo project**. It shows how we would build this for a real business. The company, people and numbers are illustrative.
</Callout>

## The problem

{c["problem"]}

## Our approach

{chr(10).join(f"{i+1}. {a}" for i, a in enumerate(c["approach"]))}

<DemoVideo src="{base}/video.mp4" poster="{base}/video-poster.webp" width="{vw}" height="{vh}" label="{c["video"]}" />

## How it's built

{chr(10).join(f"- {a}" for a in c["arch"])}

{sh(shot_names[0])}
{sh(shot_names[1])}

## Expected outcomes

<Callout tone="note">
These are the outcomes this design is built to achieve, not measured results from a client.
</Callout>

{chr(10).join(f"- {o}" for o in c["outcomes"])}

## What maintenance looks like

{c["maint"]}
"""
    open(os.path.join(SITE, "src", "content", "work", slug + ".mdx"), "w").write(fm + "\n" + body)
    print("wrote", slug, dims, (vw, vh))
