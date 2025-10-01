import Link from "next/link";
import { MeridianMark } from "@/components/meridian-mark";

export function SiteHeader() {
  return (
    <header className="sticky top-0 z-50 border-b border-stone-200/80 bg-white/90 backdrop-blur-md">
      <div className="mx-auto flex h-16 max-w-6xl items-center justify-between gap-4 px-4 sm:px-6 lg:px-8">
        <Link href="/" className="flex items-center gap-2">
          <MeridianMark className="h-9 w-9 shrink-0" />
          <span className="text-lg font-semibold tracking-tight text-stone-900">Meridian</span>
        </Link>

        <nav className="hidden items-center gap-8 text-sm font-medium text-stone-600 md:flex">
          <a href="#platform" className="transition hover:text-stone-900">
            Platform
          </a>
          <a href="#customers" className="transition hover:text-stone-900">
            Customers
          </a>
          <Link href="/pricing" className="transition hover:text-stone-900">
            Pricing
          </Link>
          <a href="#security" className="transition hover:text-stone-900">
            Security
          </a>
        </nav>

        <div className="flex items-center gap-3">
          <a
            href="#"
            className="hidden text-sm font-medium text-stone-600 transition hover:text-stone-900 sm:inline"
          >
            Sign in
          </a>
          <a
            href="#"
            className="rounded-lg border border-stone-300 px-4 py-2 text-sm font-semibold text-stone-800 transition hover:bg-stone-50"
          >
            Book a demo
          </a>
          <Link
            href="/pricing"
            className="rounded-lg bg-meridian-600 px-4 py-2 text-sm font-semibold text-white shadow-sm transition hover:bg-meridian-700"
          >
            View plans
          </Link>
        </div>
      </div>
    </header>
  );
}
