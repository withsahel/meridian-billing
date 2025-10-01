/** Scrolling “logo garden” with generated SVG marks for fictional customers. */

import type { ComponentType } from "react";

function SummitMark() {
  return (
    <svg viewBox="0 0 40 40" className="h-10 w-10 shrink-0" aria-hidden>
      <rect width="40" height="40" rx="10" fill="#1e3a5f" />
      <path
        d="M8 28 L14 14 L20 20 L26 10 L32 28 Z"
        fill="none"
        stroke="#7cb9c8"
        strokeWidth="2"
        strokeLinejoin="round"
      />
      <path d="M8 28 L32 28" stroke="#94a3b8" strokeWidth="1.5" opacity="0.6" />
    </svg>
  );
}

function LakesideMark() {
  return (
    <svg viewBox="0 0 40 40" className="h-10 w-10 shrink-0" aria-hidden>
      <rect width="40" height="40" rx="10" fill="#0f766e" />
      <path
        d="M6 22 Q12 18 18 22 T30 20 L30 28 L6 28 Z"
        fill="#5eead4"
        opacity="0.85"
      />
      <path
        d="M6 26 Q14 22 22 26 T34 24"
        fill="none"
        stroke="#ccfbf1"
        strokeWidth="1.5"
        strokeLinecap="round"
      />
    </svg>
  );
}

function IronwoodMark() {
  return (
    <svg viewBox="0 0 40 40" className="h-10 w-10 shrink-0" aria-hidden>
      <rect width="40" height="40" rx="10" fill="#422006" />
      <circle cx="20" cy="20" r="11" fill="none" stroke="#d4a574" strokeWidth="2" />
      <path
        d="M20 9 L20 31 M14 14 Q20 11 26 14 M14 26 Q20 29 26 26"
        stroke="#d4a574"
        strokeWidth="1.5"
        strokeLinecap="round"
      />
    </svg>
  );
}

function MetroMark() {
  return (
    <svg viewBox="0 0 40 40" className="h-10 w-10 shrink-0" aria-hidden>
      <rect width="40" height="40" rx="10" fill="#44403c" />
      <rect x="10" y="22" width="20" height="8" rx="1" fill="#a8a29e" />
      <rect x="12" y="14" width="7" height="7" rx="1" fill="#d6d3d1" />
      <rect x="21" y="14" width="7" height="7" rx="1" fill="#d6d3d1" />
      <rect x="12" y="10" width="16" height="3" rx="0.5" fill="#78716c" />
    </svg>
  );
}

function HighlineMark() {
  return (
    <svg viewBox="0 0 40 40" className="h-10 w-10 shrink-0" aria-hidden>
      <rect width="40" height="40" rx="10" fill="#1c1917" />
      <path
        d="M8 24 L14 16 L20 22 L26 12 L32 18"
        fill="none"
        stroke="#fbbf24"
        strokeWidth="2"
        strokeLinecap="round"
        strokeLinejoin="round"
      />
      <circle cx="14" cy="16" r="2" fill="#fbbf24" />
      <circle cx="26" cy="12" r="2" fill="#fbbf24" />
      <path d="M18 28 L24 28" stroke="#78716c" strokeWidth="2" strokeLinecap="round" />
    </svg>
  );
}

const CUSTOMERS: {
  id: string;
  name: string;
  Mark: ComponentType;
}[] = [
  { id: "summit", name: "Summit Civil", Mark: SummitMark },
  { id: "lakeside", name: "Lakeside Builders", Mark: LakesideMark },
  { id: "ironwood", name: "Ironwood GC", Mark: IronwoodMark },
  { id: "metro", name: "Metro Concrete", Mark: MetroMark },
  { id: "highline", name: "Highline Electric", Mark: HighlineMark },
];

function LogoCard({ name, Mark }: { name: string; Mark: ComponentType }) {
  return (
    <div
      className="flex shrink-0 items-center gap-3 rounded-xl border border-stone-200/90 bg-white px-5 py-3 shadow-sm"
      role="img"
      aria-label={name}
    >
      <Mark />
      <span className="whitespace-nowrap text-sm font-semibold tracking-tight text-stone-700">
        {name}
      </span>
    </div>
  );
}

export function LogoGarden() {
  return (
    <div className="w-full">
      <p className="text-center text-xs font-semibold uppercase tracking-widest text-stone-400">
        Teams running Meridian
      </p>

      {/* Full-bleed marquee: two identical tracks + gap-8; animates by one full set for an infinite loop */}
      <div className="relative left-1/2 mt-10 w-screen max-w-[100vw] -translate-x-1/2 overflow-hidden">
        <div className="pointer-events-none absolute inset-y-0 left-0 z-10 w-20 bg-gradient-to-r from-[rgb(250_250_249/0.95)] to-transparent" />
        <div className="pointer-events-none absolute inset-y-0 right-0 z-10 w-20 bg-gradient-to-l from-[rgb(250_250_249/0.95)] to-transparent" />

        <div
          className="flex w-max gap-8 py-1 will-change-transform animate-logo-marquee motion-reduce:animate-none motion-reduce:transform-none hover:[animation-play-state:paused]"
          role="list"
          aria-label="Customer logos"
        >
          <div className="flex shrink-0 gap-8" role="presentation">
            {CUSTOMERS.map((c) => (
              <LogoCard key={c.id} name={c.name} Mark={c.Mark} />
            ))}
          </div>
          <div className="flex shrink-0 gap-8" aria-hidden role="presentation">
            {CUSTOMERS.map((c) => (
              <LogoCard key={`${c.id}-dup`} name={c.name} Mark={c.Mark} />
            ))}
          </div>
        </div>
      </div>
    </div>
  );
}
