import Link from "next/link";
import { LogoGarden } from "@/components/logo-garden";
import { ProductPreview } from "@/components/product-preview";
import { SiteFooter } from "@/components/site-footer";
import { SiteHeader } from "@/components/site-header";

export default function Home() {
  return (
    <div className="min-h-screen bg-white">
      <SiteHeader />

      <section className="relative overflow-hidden border-b border-stone-100 bg-gradient-to-b from-stone-50 to-white">
        <div className="mx-auto max-w-6xl px-4 pb-20 pt-12 sm:px-6 lg:flex lg:items-center lg:gap-12 lg:px-8 lg:pt-16">
          <div className="max-w-xl shrink-0 lg:max-w-[480px]">
            <p className="text-sm font-semibold uppercase tracking-wider text-meridian-700">
              Construction operations platform
            </p>
            <h1 className="mt-3 text-4xl font-bold tracking-tight text-stone-900 sm:text-5xl sm:leading-[1.1]">
              One system for jobsites, finances, and revenue.
            </h1>
            <p className="mt-5 text-lg leading-relaxed text-stone-600">
              Meridian helps commercial contractors run projects end to end — from bid to closeout —
              with cost controls, field collaboration, and billing that stays aligned to contract and
              change order reality.
            </p>
            <div className="mt-8 flex flex-wrap items-center gap-4">
              <a
                href="#"
                className="inline-flex items-center justify-center rounded-xl bg-meridian-600 px-6 py-3 text-sm font-semibold text-white shadow-lg shadow-meridian-900/15 transition hover:bg-meridian-700"
              >
                Start free trial
              </a>
              <Link
                href="/pricing"
                className="inline-flex items-center justify-center rounded-xl border border-stone-300 bg-white px-6 py-3 text-sm font-semibold text-stone-800 transition hover:bg-stone-50"
              >
                See pricing
              </Link>
            </div>
            <p className="mt-6 text-sm text-stone-500">
              Trusted by regional ENR 400 firms and specialty contractors across the US.
            </p>
          </div>
          <div className="mt-12 min-w-0 flex-1 lg:mt-0">
            <ProductPreview />
          </div>
        </div>
      </section>

      <section id="platform" className="border-b border-stone-100 py-20">
        <div className="mx-auto max-w-6xl px-4 sm:px-6 lg:px-8">
          <div className="mx-auto max-w-2xl text-center">
            <h2 className="text-3xl font-bold tracking-tight text-stone-900">
              Built for how construction actually works
            </h2>
            <p className="mt-4 text-lg text-stone-600">
              Disjointed spreadsheets and generic ERP bolt-ons slow teams down. Meridian connects
              the job, the field, and finance so executives see margin in near real time.
            </p>
          </div>
          <div className="mt-16 grid gap-8 sm:grid-cols-2 lg:grid-cols-3">
            {[
              {
                title: "Cost & change control",
                body: "Budget lines, commitments, and change orders roll up by cost code — with audit trails your surety and lenders expect.",
                icon: "◆",
              },
              {
                title: "Field to office in one flow",
                body: "Daily logs, safety, and production quantities sync to schedule and billing — fewer surprises at month end.",
                icon: "◇",
              },
              {
                title: "Revenue that matches delivery",
                body: "Progress billing, retainage, and revenue recognition hooks integrate with Stripe, Chargebee, and your ERP — demo stack included.",
                icon: "○",
              },
            ].map((f) => (
              <div
                key={f.title}
                className="rounded-2xl border border-stone-200 bg-stone-50/50 p-8 transition hover:border-meridian-200 hover:shadow-md"
              >
                <span className="text-2xl text-meridian-600">{f.icon}</span>
                <h3 className="mt-4 text-lg font-semibold text-stone-900">{f.title}</h3>
                <p className="mt-2 text-sm leading-relaxed text-stone-600">{f.body}</p>
              </div>
            ))}
          </div>
        </div>
      </section>

      <section id="customers" className="border-b border-stone-100 bg-stone-50/80 py-16">
        <div className="mx-auto max-w-6xl px-4 sm:px-6 lg:px-8">
          <LogoGarden />
        </div>
      </section>

      <section className="py-20">
        <div className="mx-auto max-w-6xl px-4 sm:px-6 lg:px-8">
          <div className="grid gap-12 rounded-3xl border border-stone-200 bg-gradient-to-br from-meridian-50 to-white p-10 sm:grid-cols-3 sm:p-12">
            {[
              { stat: "$12M+", label: "ARR represented in demo scenarios" },
              { stat: "4.8 / 5", label: "CSAT from pilot cohorts (internal)" },
              { stat: "6 mo", label: "Median time-to-value for mid-market" },
            ].map((s) => (
              <div key={s.label} className="text-center sm:text-left">
                <p className="text-3xl font-bold tabular-nums text-meridian-800">{s.stat}</p>
                <p className="mt-2 text-sm text-stone-600">{s.label}</p>
              </div>
            ))}
          </div>
        </div>
      </section>

      <section id="security" className="border-t border-stone-100 bg-white py-16">
        <div className="mx-auto max-w-3xl px-4 text-center sm:px-6 lg:px-8">
          <h2 className="text-2xl font-bold text-stone-900">Enterprise-ready security</h2>
          <p className="mt-4 text-stone-600">
            SSO, SCIM, granular roles, and immutable activity history — designed for GCs and owners
            who put projects through formal IT and risk review.
          </p>
        </div>
      </section>

      <section className="border-t border-stone-100 bg-meridian-900 py-16 text-white">
        <div className="mx-auto max-w-4xl px-4 text-center sm:px-6 lg:px-8">
          <h2 className="text-2xl font-bold sm:text-3xl">Ready to standardize on Meridian?</h2>
          <p className="mt-3 text-meridian-100">
            Compare plans for teams moving upmarket — or talk to us about enterprise procurement.
          </p>
          <div className="mt-8 flex flex-wrap justify-center gap-4">
            <Link
              href="/pricing"
              className="inline-flex rounded-xl bg-white px-8 py-3 text-sm font-semibold text-meridian-900 shadow-sm transition hover:bg-stone-100"
            >
              View pricing
            </Link>
            <a
              href="#"
              className="inline-flex rounded-xl border border-white/30 px-8 py-3 text-sm font-semibold text-white transition hover:bg-white/10"
            >
              Contact sales
            </a>
          </div>
        </div>
      </section>

      <SiteFooter />
    </div>
  );
}
