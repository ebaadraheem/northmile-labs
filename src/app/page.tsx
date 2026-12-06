import Link from 'next/link'
import type { Metadata } from 'next'
import { ButtonLink } from '@/components/ui/Button'
import { Icon, type AnyIcon } from '@/components/ui/Icon'
import { Reveal } from '@/components/ui/Reveal'
import { Section, SectionHeader } from '@/components/ui/Section'
import { JsonLd } from '@/components/ui/JsonLd'
import { AgentFlow } from '@/components/sections/AgentFlow'
import { TechStrip } from '@/components/sections/TechStrip'
import { ServiceCard } from '@/components/sections/ServiceCard'
import { CaseStudyCard } from '@/components/sections/CaseStudyCard'
import { PricingCards } from '@/components/sections/PricingTable'
import { FaqAccordion } from '@/components/sections/FaqAccordion'
import { CtaBand } from '@/components/sections/CtaBand'
import { services } from '@/content/data/services'
import { industries } from '@/content/data/industries'
import { whyNorthmile } from '@/content/data/company'
import { featuredFaqs } from '@/content/data/faqs'
import { getAllWork } from '@/lib/content'
import { bookingHref } from '@/lib/links'
import { buildMetadata } from '@/lib/seo'
import { faqJsonLd } from '@/lib/jsonld'

export const metadata: Metadata = {
  ...buildMetadata({
    title:
      'Northmile Labs | Software & AI agents that win customers and save time',
    description:
      'Northmile Labs builds websites, apps and AI agents for small and mid-sized businesses, then launches and maintains them. Fixed quotes, you own the code, and communication in your time zone.',
    path: '/'
  }),
  title: {
    absolute:
      'Northmile Labs | Software & AI agents that win customers and save time'
  }
}

const receptionistSteps = [
  {
    n: '1',
    title: 'A customer calls or messages',
    body: 'By phone, web chat, SMS or WhatsApp, at any hour, including when your team is busy.'
  },
  {
    n: '2',
    title: 'The agent answers in seconds',
    body: 'It uses your services, prices and policies to answer questions in a natural, friendly way.'
  },
  {
    n: '3',
    title: 'It qualifies and books',
    body: 'It asks your qualifying questions, checks your live calendar and books the appointment.'
  },
  {
    n: '4',
    title: 'Your team stays in control',
    body: 'You get a summary of every conversation. Urgent or complex cases go straight to a person.'
  }
]

const processPreview = [
  {
    n: '01',
    title: 'Discover',
    body: 'A free call to understand your business and what is costing you time or customers.'
  },
  {
    n: '02',
    title: 'Fixed quote',
    body: 'A written scope, timeline and fixed price. No hourly surprises.'
  },
  {
    n: '03',
    title: 'Build weekly',
    body: 'Working software demoed every week, so you shape the result as we go.'
  },
  {
    n: '04',
    title: 'Launch & maintain',
    body: 'We go live, train your team, then monitor, update and improve every month.'
  }
]

export default function HomePage () {
  const work = getAllWork().slice(0, 3)
  const booking = bookingHref()

  return (
    <>
      <JsonLd data={faqJsonLd(featuredFaqs)} />

      {/* ───────── Hero ───────── */}
      <section className='noise relative overflow-hidden'>
        <div
          className='bg-grid pointer-events-none absolute inset-0'
          aria-hidden
        />
        <div
          className='glow pointer-events-none absolute inset-x-0 top-0 h-[560px]'
          aria-hidden
        />
        <div className='container-x relative grid items-center gap-14 pb-20 pt-32 sm:pt-40 lg:grid-cols-[1.1fr_1fr] lg:gap-16 lg:pb-28'>
          <div>
            <Reveal>
              <p className='inline-flex items-center gap-2 rounded-full border border-line bg-surface/60 px-3 py-1 font-mono text-xs text-muted'>
                <span className='h-1.5 w-1.5 rounded-full bg-accent' />
                Software &amp; AI agency
              </p>
            </Reveal>
            <Reveal delay={0.05}>
              <h1 className='text-gradient mt-6 text-balance text-[2.6rem] font-semibold leading-[1.04] tracking-tight sm:text-6xl lg:text-[3.6rem]'>
                Software and AI that win customers and give you time back.
              </h1>
            </Reveal>
            <Reveal delay={0.1}>
              <p className='mt-6 max-w-xl text-pretty text-lg leading-relaxed text-muted'>
                We build websites, apps and AI agents for growing businesses.
                Then we launch them and keep them running, every month. Fixed
                quotes, you own the code, and we work your hours.
              </p>
            </Reveal>
            <Reveal
              delay={0.15}
              className='mt-9 flex flex-col gap-3 sm:flex-row'
            >
              <ButtonLink href={booking} size='lg' arrow>
                Book a free 20-minute call
              </ButtonLink>
              <ButtonLink href='/work' size='lg' variant='secondary'>
                See our work
              </ButtonLink>
            </Reveal>
            <Reveal delay={0.2}>
              <ul className='mt-10 flex flex-wrap gap-x-6 gap-y-2 text-sm text-muted'>
                {[
                  'Fixed written quotes',
                  'You own the code',
                  'Maintenance included'
                ].map(t => (
                  <li key={t} className='flex items-center gap-2'>
                    <Icon name='check' className='h-4 w-4 text-accent' /> {t}
                  </li>
                ))}
              </ul>
            </Reveal>
          </div>
          <Reveal delay={0.1} className='mx-auto w-full max-w-md lg:max-w-none'>
            <AgentFlow />
          </Reveal>
        </div>
      </section>

      <TechStrip />

      {/* ───────── What we build ───────── */}
      <Section id='services'>
        <div className='flex flex-col justify-between gap-6 md:flex-row md:items-end'>
          <SectionHeader
            eyebrow='What we build'
            title='Everything you need to win customers online, and run the business behind it.'
            intro='Six services, one team. Start with one and add the rest when you are ready.'
          />
          <Reveal>
            <Link
              href='/services'
              className='inline-flex items-center gap-1.5 text-sm font-medium text-accent hover:underline'
            >
              All services <Icon name='arrow' className='h-4 w-4' />
            </Link>
          </Reveal>
        </div>
        <div className='mt-12 grid gap-4 sm:grid-cols-2 lg:grid-cols-3'>
          {services.map((s, i) => (
            <Reveal key={s.slug} delay={(i % 3) * 0.05}>
              <ServiceCard service={s} featured={i === 0} />
            </Reveal>
          ))}
        </div>
      </Section>

      {/* ───────── Featured AI offer ───────── */}
      <section className='relative overflow-hidden border-y border-line bg-bg-elev py-20 sm:py-28'>
        <div
          className='glow pointer-events-none absolute inset-0 opacity-60'
          aria-hidden
        />
        <div className='container-x relative grid gap-14 lg:grid-cols-[1fr_1.1fr] lg:items-start'>
          <div className='lg:sticky lg:top-28'>
            <SectionHeader
              eyebrow='Featured · AI receptionist'
              title='Stop losing customers to voicemail.'
              intro='Many callers who reach voicemail simply call the next business on the list. Our AI receptionist and lead agent answers missed calls and messages, qualifies the enquiry and books the appointment, 24 hours a day.'
            />
            <Reveal delay={0.1}>
              <ul className='mt-8 grid gap-3 text-sm text-fg sm:grid-cols-2'>
                {[
                  'Answers calls, chat, SMS and WhatsApp',
                  'Books into your existing calendar',
                  'Hands urgent cases to a person',
                  'Monthly monitoring and tuning'
                ].map(t => (
                  <li key={t} className='flex gap-2.5'>
                    <Icon name='check' className='mt-0.5 h-4 w-4 text-accent' />{' '}
                    {t}
                  </li>
                ))}
              </ul>
              <div className='mt-9 flex flex-col gap-3 sm:flex-row'>
                <ButtonLink href='/services/ai-agents-automation' arrow>
                  How the AI receptionist works
                </ButtonLink>
                <ButtonLink
                  href='/work/ai-receptionist-dental-clinic'
                  variant='secondary'
                >
                  See the clinic demo
                </ButtonLink>
              </div>
            </Reveal>
          </div>
          <ol className='grid gap-4'>
            {receptionistSteps.map((s, i) => (
              <Reveal
                as='li'
                key={s.n}
                delay={i * 0.06}
                className='card flex gap-5 p-6'
              >
                <span className='flex h-10 w-10 shrink-0 items-center justify-center rounded-full border border-accent/40 bg-accent-soft font-mono text-sm text-accent'>
                  {s.n}
                </span>
                <div>
                  <h3 className='font-semibold text-fg'>{s.title}</h3>
                  <p className='mt-1.5 text-sm leading-relaxed text-muted'>
                    {s.body}
                  </p>
                </div>
              </Reveal>
            ))}
            <Reveal
              as='li'
              delay={0.25}
              className='rounded-2xl border border-dashed border-line-strong p-5 text-sm text-muted'
            >
              <span className='font-mono text-xs text-accent'>
                Built to be reliable ·{' '}
              </span>
              Before your agent talks to a single customer, we test it against
              hundreds of realistic conversations, including the awkward ones.
            </Reveal>
          </ol>
        </div>
      </section>

      {/* ───────── Why Northmile ───────── */}
      <Section>
        <SectionHeader
          eyebrow='Why Northmile'
          title='A small, careful team that stays after launch.'
          intro='You get the quality of a top agency and the attention of a founder who builds your project, at a price that makes sense for a growing business.'
        />
        <div className='mt-12 grid gap-px overflow-hidden rounded-2xl border border-line bg-line sm:grid-cols-2 lg:grid-cols-4'>
          {whyNorthmile.map((w, i) => (
            <Reveal
              key={w.title}
              delay={(i % 4) * 0.04}
              className='bg-surface p-6 sm:p-7'
            >
              <Icon name={w.icon as AnyIcon} className='h-5 w-5 text-accent' />
              <h3 className='mt-4 font-semibold text-fg'>{w.title}</h3>
              <p className='mt-2 text-sm leading-relaxed text-muted'>
                {w.body}
              </p>
            </Reveal>
          ))}
          <Reveal
            delay={0.12}
            className='flex flex-col justify-between bg-accent-soft p-6 sm:p-7'
          >
            <div>
              <p className='font-semibold text-fg'>Not sure where to start?</p>
              <p className='mt-2 text-sm leading-relaxed text-muted'>
                Tell us the problem. We'll suggest the smallest useful first
                step.
              </p>
            </div>
            <Link
              href='/contact'
              className='mt-4 inline-flex items-center gap-1.5 text-sm font-medium text-accent hover:underline'
            >
              Talk to us <Icon name='arrow' className='h-4 w-4' />
            </Link>
          </Reveal>
        </div>
      </Section>

      {/* ───────── Process preview ───────── */}
      <Section className='pt-0 sm:pt-0'>
        <div className='flex flex-col justify-between gap-6 md:flex-row md:items-end'>
          <SectionHeader
            eyebrow='How we work'
            title='Four steps from first call to a system that keeps running.'
          />
          <Reveal>
            <Link
              href='/process'
              className='inline-flex items-center gap-1.5 text-sm font-medium text-accent hover:underline'
            >
              Our full process <Icon name='arrow' className='h-4 w-4' />
            </Link>
          </Reveal>
        </div>
        <ol className='mt-12 grid gap-4 sm:grid-cols-2 lg:grid-cols-4'>
          {processPreview.map((s, i) => (
            <Reveal
              as='li'
              key={s.n}
              delay={i * 0.06}
              className='card relative p-6'
            >
              <span className='font-mono text-xs text-accent'>{s.n}</span>
              <h3 className='mt-3 text-lg font-semibold text-fg'>{s.title}</h3>
              <p className='mt-2 text-sm leading-relaxed text-muted'>
                {s.body}
              </p>
              {i < 3 && (
                <Icon
                  name='arrow'
                  className='absolute -right-3 top-1/2 z-10 hidden h-5 w-5 -translate-y-1/2 rounded-full bg-bg p-0.5 text-subtle lg:block'
                />
              )}
            </Reveal>
          ))}
        </ol>
      </Section>

      {/* ───────── Demo projects ───────── */}
      <section className='border-y border-line bg-bg-elev py-20 sm:py-28'>
        <div className='container-x'>
          <div className='flex flex-col justify-between gap-6 md:flex-row md:items-end'>
            <SectionHeader
              eyebrow='Projects'
              title='See the kind of systems we build.'
              intro="Example builds that show how we'd solve real problems, from the first screen to the architecture behind it."
            />
            <Reveal>
              <Link
                href='/work'
                className='inline-flex items-center gap-1.5 text-sm font-medium text-accent hover:underline'
              >
                All projects <Icon name='arrow' className='h-4 w-4' />
              </Link>
            </Reveal>
          </div>
          <div className='mt-12 grid gap-5 md:grid-cols-2 lg:grid-cols-3'>
            {work.map((w, i) => (
              <Reveal key={w.meta.slug} delay={i * 0.06}>
                <CaseStudyCard item={w.meta} />
              </Reveal>
            ))}
          </div>
        </div>
      </section>

      {/* ───────── Industries ───────── */}
      <Section>
        <SectionHeader
          eyebrow='Industries'
          title='Built for businesses that run on customer enquiries.'
          intro='We focus on industries where a faster reply or a smoother booking turns straight into revenue.'
        />
        <div className='mt-12 grid gap-4 sm:grid-cols-2 lg:grid-cols-3'>
          {industries.map((ind, i) => (
            <Reveal key={ind.slug} delay={(i % 3) * 0.05}>
              <Link
                href={`/industries/${ind.slug}`}
                className='card card-hover group flex h-full items-start gap-4 p-6'
              >
                <span className='flex h-10 w-10 shrink-0 items-center justify-center rounded-lg border border-line bg-surface-2 text-accent'>
                  <Icon name={ind.icon} className='h-[18px] w-[18px]' />
                </span>
                <span>
                  <span className='flex items-center gap-1.5 font-semibold text-fg'>
                    {ind.name}
                    <Icon
                      name='arrow'
                      className='h-4 w-4 text-subtle opacity-0 transition-all group-hover:translate-x-0.5 group-hover:opacity-100'
                    />
                  </span>
                  <span className='mt-1.5 block text-sm leading-relaxed text-muted'>
                    {ind.summary}
                  </span>
                </span>
              </Link>
            </Reveal>
          ))}
        </div>
      </Section>

      {/* ───────── Engagement models ───────── */}
      <section className='border-t border-line py-20 sm:py-28'>
        <div className='container-x'>
          <div className='flex flex-col justify-between gap-6 md:flex-row md:items-end'>
            <SectionHeader
              eyebrow='Engagement models'
              title='Three ways to work with us. Every one starts with a fixed quote.'
            />
            <Reveal>
              <Link
                href='/pricing'
                className='inline-flex items-center gap-1.5 text-sm font-medium text-accent hover:underline'
              >
                Compare plans <Icon name='arrow' className='h-4 w-4' />
              </Link>
            </Reveal>
          </div>
          <div className='mt-12'>
            <PricingCards compact />
          </div>
        </div>
      </section>

      {/* ───────── FAQ ───────── */}
      <Section className='pt-0 sm:pt-0'>
        <div className='grid gap-12 lg:grid-cols-[1fr_1.6fr]'>
          <div>
            <SectionHeader
              eyebrow='FAQ'
              title='Questions we hear most.'
              intro='Short, straight answers. More on the full FAQ page.'
            />
            <Reveal delay={0.1}>
              <Link
                href='/faq'
                className='mt-6 inline-flex items-center gap-1.5 text-sm font-medium text-accent hover:underline'
              >
                All questions <Icon name='arrow' className='h-4 w-4' />
              </Link>
            </Reveal>
          </div>
          <Reveal>
            <FaqAccordion items={featuredFaqs} />
          </Reveal>
        </div>
      </Section>

      <CtaBand />
    </>
  )
}
