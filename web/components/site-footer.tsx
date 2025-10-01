import Link from "next/link";
import { MeridianMark } from "@/components/meridian-mark";

const footerCols = [
  {
    title: "Product",
    links: ["Platform overview", "Job costing", "Field mobile", "Integrations", "Roadmap"],
  },
  {
    title: "Company",
    links: ["About", "Careers", "Press", "Contact"],
  },
  {
    title: "Resources",
    links: ["Documentation", "API status", "Trust center", "Partners"],
  },
  {
    title: "Legal",
    links: ["Privacy", "Terms", "DPA"],
  },
] as const;

export function SiteFooter() {
  return (
    <footer className="border-t border-stone-200 bg-stone-50">
      <div className="mx-auto max-w-6xl px-4 py-16 sm:px-6 lg:px-8">
        <div className="grid gap-10 md:grid-cols-2 lg:grid-cols-6">
          <div className="lg:col-span-2">
            <div className="flex items-center gap-2">
              <MeridianMark className="h-9 w-9 shrink-0" />
              <span className="text-lg font-semibold text-stone-900">Meridian</span>
            </div>
            <p className="mt-4 max-w-xs text-sm leading-relaxed text-stone-600">
              Project controls, field operations, and revenue intelligence for commercial
              construction — from self-serve teams to enterprise GCs.
            </p>
            <p className="mt-6 text-xs text-stone-500">SOC 2 Type II · GDPR-ready · US &amp; EU data regions</p>
          </div>
          {footerCols.map((col) => (
            <div key={col.title}>
              <h3 className="text-xs font-semibold uppercase tracking-wider text-stone-400">
                {col.title}
              </h3>
              <ul className="mt-4 space-y-3">
                {col.links.map((label) => (
                  <li key={label}>
                    <a
                      href="#"
                      className="text-sm text-stone-600 transition hover:text-meridian-700"
                    >
                      {label}
                    </a>
                  </li>
                ))}
              </ul>
            </div>
          ))}
        </div>

        <div className="mt-14 flex flex-col items-start justify-between gap-4 border-t border-stone-200 pt-8 sm:flex-row sm:items-center">
          <p className="text-xs text-stone-500">
            © {new Date().getFullYear()} Meridian HQ, Inc. All rights reserved.
          </p>
          <div className="flex flex-wrap gap-6 text-xs font-medium text-stone-500">
            <Link href="/pricing" className="hover:text-meridian-700">
              Pricing
            </Link>
            <a href="#" className="hover:text-meridian-700">
              Status
            </a>
            <a href="#" className="hover:text-meridian-700">
              Cookie settings
            </a>
          </div>
        </div>
      </div>
    </footer>
  );
}
