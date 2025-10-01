/**
 * Meridian brand mark: vertical meridian meets horizon — reads at favicon size,
 * distinct from a typeset “M”.
 */
export function MeridianMark({ className }: { className?: string }) {
  return (
    <svg
      viewBox="0 0 32 32"
      className={className}
      fill="none"
      xmlns="http://www.w3.org/2000/svg"
      aria-hidden
    >
      <rect width="32" height="32" rx="8" className="fill-meridian-700" />
      {/* Horizon arc — shallow curve suggesting line of site / earth */}
      <path
        d="M5.5 20.5Q16 12.5 26.5 20.5"
        className="stroke-white"
        strokeWidth="2"
        strokeLinecap="round"
      />
      {/* Meridian axis — crosses the arc at the apex */}
      <path d="M16 8v16" className="stroke-white" strokeWidth="2.5" strokeLinecap="round" />
    </svg>
  );
}
