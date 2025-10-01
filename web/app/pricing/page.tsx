import type { Metadata } from "next";
import { PricingPlans } from "@/components/pricing-plans";
import { SiteFooter } from "@/components/site-footer";
import { SiteHeader } from "@/components/site-header";

export const metadata: Metadata = {
  title: "Plans & pricing",
  description:
    "Meridian platform editions for self-serve teams, mid-market contractors, and enterprise GCs. Monthly or annual billing.",
};

export default function PricingPage() {
  return (
    <div className="min-h-screen bg-gradient-to-b from-stone-100 to-stone-50">
      <SiteHeader />
      <PricingPlans />
      <SiteFooter />
    </div>
  );
}
