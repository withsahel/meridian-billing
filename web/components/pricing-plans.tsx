"use client";

import clsx from "clsx";
import { Fragment, useState } from "react";

type Period = "monthly" | "yearly";

const YEARLY_DISCOUNT = 0.15;

const PLANS = [
  {
    id: "starter",
    name: "Starter",
    tagline: "Essentials for small crews",
    description:
      "Run job costing, schedules, and billing for a handful of active projects. Add seats anytime as your workload grows.",
    seats: "Up to 5 seats",
    monthly: 49,
    cta: "Start free trial",
    href: "#",
    features: [
      "Core job costing & schedules",
      "Email support",
      "API access (standard rate limits)",
      "Self-serve upgrades when you need more capacity",
    ],
    footnote: "A fit for one division or a pilot program before you roll out company-wide.",
    highlighted: false,
  },
  {
    id: "pro",
    name: "Professional",
    tagline: "Multiple jobs & regional teams",
    description:
      "More seats and richer reporting so project and finance leads can align across offices — with SSO when you’re ready to centralize access.",
    seats: "Up to 25 seats",
    monthly: 149,
    cta: "Subscribe",
    href: "#",
    features: [
      "Everything in Starter",
      "SSO (SAML) — ask us for timing in your region",
      "Advanced reporting & exports",
      "Priority email support",
    ],
    highlighted: false,
  },
  {
    id: "business",
    name: "Business",
    tagline: "Complex portfolios & finance alignment",
    description:
      "For organizations juggling many concurrent jobs: consolidated financial views, CRM-aligned contracting, and a named success partner to drive adoption.",
    seats: "Up to 100 seats",
    monthly: 449,
    cta: "Talk to sales",
    href: "#",
    highlighted: true,
    features: [
      "Everything in Professional",
      "Multi-entity & consolidated billing hooks",
      "Salesforce CPQ–friendly contract flows",
      "Dedicated success manager (annual)",
      "Volume pricing for seats & API",
    ],
  },
  {
    id: "enterprise",
    name: "Enterprise",
    tagline: "National programs & owner requirements",
    description:
      "Private terms, procurement-ready paperwork, and deep integrations — NetSuite, DocuSign, and the security controls large buyers expect.",
    seats: "500+ seats",
    monthly: null,
    cta: "Contact sales",
    href: "#",
    features: [
      "Custom MSA & security reviews",
      "Private Slack / Teams channel",
      "SCIM, audit logs, region options",
      "Co-built rollout with solutions engineering",
    ],
    highlighted: false,
  },
] as const;

/** Rows: first column = feature name; values are short labels or ✓ / — */
const COMPARISON_ROWS: {
  category: string;
  rows: { name: string; starter: string; pro: string; business: string; enterprise: string }[];
}[] = [
  {
    category: "Seats & projects",
    rows: [
      {
        name: "Included seats",
        starter: "5",
        pro: "25",
        business: "100",
        enterprise: "500+",
      },
      {
        name: "Active projects",
        starter: "3",
        pro: "15",
        business: "Unlimited",
        enterprise: "Unlimited",
      },
      {
        name: "Child jobs / phases",
        starter: "—",
        pro: "✓",
        business: "✓",
        enterprise: "✓",
      },
    ],
  },
  {
    category: "Platform",
    rows: [
      {
        name: "Job costing & commitments",
        starter: "✓",
        pro: "✓",
        business: "✓",
        enterprise: "✓",
      },
      {
        name: "Field mobile (iOS / Android)",
        starter: "✓",
        pro: "✓",
        business: "✓",
        enterprise: "✓",
      },
      {
        name: "Advanced reporting & BI export",
        starter: "—",
        pro: "✓",
        business: "✓",
        enterprise: "✓",
      },
      {
        name: "Multi-entity rollups",
        starter: "—",
        pro: "—",
        business: "✓",
        enterprise: "✓",
      },
      {
        name: "Custom objects & workflows",
        starter: "—",
        pro: "Add-on",
        business: "✓",
        enterprise: "✓",
      },
    ],
  },
  {
    category: "Identity & security",
    rows: [
      {
        name: "SSO (SAML)",
        starter: "—",
        pro: "✓",
        business: "✓",
        enterprise: "✓",
      },
      {
        name: "SCIM provisioning",
        starter: "—",
        pro: "—",
        business: "Add-on",
        enterprise: "✓",
      },
      {
        name: "Audit log retention",
        starter: "90 days",
        pro: "1 year",
        business: "3 years",
        enterprise: "Custom",
      },
      {
        name: "Data region (US / EU)",
        starter: "US",
        pro: "US",
        business: "US / EU",
        enterprise: "US / EU / dedicated",
      },
    ],
  },
  {
    category: "Integrations & billing",
    rows: [
      {
        name: "REST API rate limit (req/min)",
        starter: "60",
        pro: "300",
        business: "3,000",
        enterprise: "Custom",
      },
      {
        name: "Stripe & Chargebee connectors",
        starter: "✓",
        pro: "✓",
        business: "✓",
        enterprise: "✓",
      },
      {
        name: "Salesforce CPQ / CRM sync",
        starter: "—",
        pro: "Add-on",
        business: "✓",
        enterprise: "✓",
      },
      {
        name: "NetSuite / ERP handoff",
        starter: "—",
        pro: "—",
        business: "✓",
        enterprise: "✓",
      },
      {
        name: "DocuSign contract sync",
        starter: "—",
        pro: "✓",
        business: "✓",
        enterprise: "✓",
      },
    ],
  },
  {
    category: "Support & success",
    rows: [
      {
        name: "Support channel",
        starter: "Email",
        pro: "Email + chat",
        business: "Priority + phone",
        enterprise: "Named team",
      },
      {
        name: "Onboarding",
        starter: "Self-serve",
        pro: "Guided setup",
        business: "Quarterly business reviews",
        enterprise: "Dedicated solutions engineer",
      },
      {
        name: "Uptime SLA",
        starter: "—",
        pro: "99.5%",
        business: "99.9%",
        enterprise: "99.95% + credits",
      },
    ],
  },
];

/** Full USD display (e.g. $499.80) — rounds to cents, then formats (no $499.8 artifacts). */
function formatUsd(amount: number) {
  const rounded = Math.round(amount * 100) / 100;
  return new Intl.NumberFormat("en-US", {
    style: "currency",
    currency: "USD",
    minimumFractionDigits: 2,
    maximumFractionDigits: 2,
  }).format(rounded);
}

function priceLabel(monthly: number | null, period: Period) {
  if (monthly === null) {
    return "Custom";
  }
  const yearly = Math.round(monthly * 12 * (1 - YEARLY_DISCOUNT));
  if (period === "yearly") {
    return `$${Math.round(yearly / 12)}`;
  }
  return `$${monthly}`;
}

function periodSuffix(monthly: number | null, period: Period) {
  if (monthly === null) return "";
  return period === "yearly" ? "/seat/mo billed annually" : "/seat/mo";
}

function Cell({ children, highlight }: { children: string; highlight?: boolean }) {
  const isCheck = children === "✓";
  const isDash = children === "—";
  return (
    <td
      className={clsx(
        "px-3 py-3 text-center text-sm tabular-nums",
        highlight && "bg-meridian-50/80",
        isCheck && "text-meridian-700",
        isDash && "text-stone-300"
      )}
    >
      <span className={isCheck ? "text-base font-semibold" : ""}>{children}</span>
    </td>
  );
}

export function PricingPlans() {
  const [period, setPeriod] = useState<Period>("monthly");

  return (
    <div className="mx-auto max-w-6xl px-4 pb-16 pt-8 sm:px-6 lg:px-8">
      <div className="text-center">
        <p className="text-sm font-semibold uppercase tracking-wider text-meridian-600">
          Plans &amp; packaging
        </p>
        <h1 className="mt-2 text-balance text-4xl font-bold tracking-tight text-stone-900 sm:text-5xl">
          Editions built for every stage of growth
        </h1>
        <p className="mx-auto mt-4 max-w-2xl text-pretty text-lg text-stone-600">
          Pick the edition that matches your{" "}
          <strong className="font-semibold text-stone-800">team size</strong>,{" "}
          <strong className="font-semibold text-stone-800">project load</strong>, and{" "}
          <strong className="font-semibold text-stone-800">IT and finance requirements</strong>. All
          tiers share one platform; higher tiers add SSO, enterprise integrations, and support so
          you only pay for what your organization needs.
        </p>

        <div className="mt-10 flex flex-col items-center gap-3">
          <span className="text-sm text-stone-500">Billing period</span>
          <div
            className="inline-flex rounded-full border border-stone-200 bg-white p-1 shadow-sm"
            role="tablist"
            aria-label="Billing period"
          >
            <button
              type="button"
              role="tab"
              aria-selected={period === "monthly"}
              className={clsx(
                "rounded-full px-5 py-2 text-sm font-medium transition",
                period === "monthly"
                  ? "bg-meridian-600 text-white shadow"
                  : "text-stone-600 hover:text-stone-900"
              )}
              onClick={() => setPeriod("monthly")}
            >
              Monthly
            </button>
            <button
              type="button"
              role="tab"
              aria-selected={period === "yearly"}
              className={clsx(
                "rounded-full px-5 py-2 text-sm font-medium transition",
                period === "yearly"
                  ? "bg-meridian-600 text-white shadow"
                  : "text-stone-600 hover:text-stone-900"
              )}
              onClick={() => setPeriod("yearly")}
            >
              Yearly{" "}
              <span className="text-emerald-200">
                (save {Math.round(YEARLY_DISCOUNT * 100)}%)
              </span>
            </button>
          </div>
        </div>
      </div>

      <div className="mt-16 grid gap-8 lg:grid-cols-2 xl:grid-cols-4">
        {PLANS.map((plan) => (
          <article
            key={plan.id}
            className={clsx(
              "flex flex-col rounded-2xl border p-8 shadow-sm transition",
              plan.highlighted
                ? "border-meridian-400 bg-white ring-2 ring-meridian-500/20"
                : "border-stone-200 bg-white/80"
            )}
          >
            {plan.highlighted && (
              <p className="mb-3 text-xs font-bold uppercase tracking-wide text-meridian-600">
                Most popular
              </p>
            )}
            <h2 className="text-xl font-bold text-stone-900">{plan.name}</h2>
            <p className="mt-1 text-sm font-medium text-meridian-700">{plan.tagline}</p>
            <p className="mt-3 flex-1 text-sm leading-relaxed text-stone-600">{plan.description}</p>

            <div className="mt-6 border-t border-stone-100 pt-6">
              <p className="font-mono text-xs uppercase text-stone-400">{plan.seats}</p>
              <div className="mt-2 flex items-baseline gap-1">
                <span className="text-4xl font-bold tracking-tight text-stone-900">
                  {priceLabel(plan.monthly, period)}
                </span>
                {plan.monthly !== null && (
                  <span className="text-sm text-stone-500">{periodSuffix(plan.monthly, period)}</span>
                )}
              </div>
              {period === "yearly" && plan.monthly !== null && (
                <p className="mt-1 text-xs text-stone-500">
                  ~{formatUsd(plan.monthly * 12 * (1 - YEARLY_DISCOUNT))} / seat / year before taxes
                </p>
              )}
            </div>

            <a
              href={plan.href}
              className={clsx(
                "mt-8 block rounded-xl py-3 text-center text-sm font-semibold transition",
                plan.highlighted
                  ? "bg-meridian-600 text-white hover:bg-meridian-700"
                  : "border border-stone-300 bg-white text-stone-900 hover:bg-stone-50"
              )}
            >
              {plan.cta}
            </a>

            <ul className="mt-8 space-y-3 text-sm text-stone-600">
              {plan.features.map((f) => (
                <li key={f} className="flex gap-2">
                  <span className="mt-1.5 h-1.5 w-1.5 shrink-0 rounded-full bg-meridian-500" />
                  <span>{f}</span>
                </li>
              ))}
            </ul>
            {"footnote" in plan && plan.footnote && (
              <p className="mt-6 text-xs italic text-stone-500">{plan.footnote}</p>
            )}
          </article>
        ))}
      </div>

      <section className="mt-24" aria-labelledby="compare-heading">
        <div className="text-center">
          <h2
            id="compare-heading"
            className="text-2xl font-bold tracking-tight text-stone-900 sm:text-3xl"
          >
            Compare all features
          </h2>
          <p className="mx-auto mt-2 max-w-xl text-sm text-stone-600">
            Full tier-by-tier capability matrix. Annual plans include the same features with
            discounted seat rates.
          </p>
        </div>

        <div className="mt-10 overflow-x-auto rounded-2xl border border-stone-200 bg-white shadow-sm">
          <table className="w-full min-w-[720px] border-collapse text-left">
            <thead>
              <tr className="border-b border-stone-200 bg-stone-50">
                <th
                  scope="col"
                  className="sticky left-0 z-10 bg-stone-50 px-4 py-4 text-xs font-semibold uppercase tracking-wider text-stone-500"
                >
                  Capability
                </th>
                <th
                  scope="col"
                  className="px-3 py-4 text-center text-sm font-semibold text-stone-900"
                >
                  Starter
                </th>
                <th
                  scope="col"
                  className="px-3 py-4 text-center text-sm font-semibold text-stone-900"
                >
                  Professional
                </th>
                <th
                  scope="col"
                  className="bg-meridian-50/90 px-3 py-4 text-center text-sm font-semibold text-meridian-900"
                >
                  Business
                </th>
                <th
                  scope="col"
                  className="px-3 py-4 text-center text-sm font-semibold text-stone-900"
                >
                  Enterprise
                </th>
              </tr>
            </thead>
            <tbody>
              {COMPARISON_ROWS.map((section) => (
                <Fragment key={section.category}>
                  <tr className="bg-stone-100/80">
                    <td
                      colSpan={5}
                      className="sticky left-0 px-4 py-2 text-xs font-bold uppercase tracking-wider text-stone-600"
                    >
                      {section.category}
                    </td>
                  </tr>
                  {section.rows.map((row) => (
                    <tr
                      key={row.name}
                      className="border-b border-stone-100 last:border-0 hover:bg-stone-50/50"
                    >
                      <th
                        scope="row"
                        className="sticky left-0 z-10 bg-white px-4 py-3 text-sm font-medium text-stone-800 shadow-[2px_0_8px_-2px_rgba(0,0,0,0.06)]"
                      >
                        {row.name}
                      </th>
                      <Cell>{row.starter}</Cell>
                      <Cell>{row.pro}</Cell>
                      <Cell highlight>{row.business}</Cell>
                      <Cell>{row.enterprise}</Cell>
                    </tr>
                  ))}
                </Fragment>
              ))}
            </tbody>
          </table>
        </div>
      </section>
    </div>
  );
}
