/** Abstract product UI — reads like a real construction ops dashboard (CSS-only). */

export function ProductPreview() {
  return (
    <div className="relative">
      <div className="absolute -inset-4 rounded-3xl bg-gradient-to-br from-meridian-200/40 via-stone-100 to-amber-100/30 blur-2xl" />
      <div className="relative overflow-hidden rounded-2xl border border-stone-200/80 bg-white shadow-2xl shadow-stone-900/10">
        <div className="flex h-10 items-center gap-2 border-b border-stone-100 bg-stone-50/80 px-4">
          <div className="flex gap-1.5">
            <span className="h-2.5 w-2.5 rounded-full bg-red-400/80" />
            <span className="h-2.5 w-2.5 rounded-full bg-amber-400/80" />
            <span className="h-2.5 w-2.5 rounded-full bg-emerald-400/80" />
          </div>
          <span className="ml-2 font-mono text-[10px] text-stone-400">app.meridian-hq.io / Austin Medical Tower</span>
        </div>
        <div className="flex min-h-[320px]">
          <aside className="hidden w-44 shrink-0 border-r border-stone-100 bg-stone-50/50 p-3 sm:block">
            <p className="px-2 text-[10px] font-semibold uppercase tracking-wider text-stone-400">
              Projects
            </p>
            <ul className="mt-2 space-y-1 text-xs">
              {["Austin Medical Tower", "Denver HQ Fit-out", "Phoenix Solar Farm"].map((name, i) => (
                <li
                  key={name}
                  className={`rounded-md px-2 py-1.5 ${i === 0 ? "bg-white font-medium text-stone-900 shadow-sm" : "text-stone-500"}`}
                >
                  {name}
                </li>
              ))}
            </ul>
          </aside>
          <div className="min-w-0 flex-1 p-4">
            <div className="flex flex-wrap items-center justify-between gap-2">
              <div>
                <h3 className="text-sm font-semibold text-stone-900">Austin Medical Tower</h3>
                <p className="text-xs text-stone-500">GC · Turner Austin JV · Phase 2</p>
              </div>
              <span className="rounded-full bg-emerald-50 px-2.5 py-0.5 text-xs font-medium text-emerald-800">
                On schedule
              </span>
            </div>
            <div className="mt-4 grid grid-cols-3 gap-2">
              {[
                { label: "Committed cost", val: "$48.2M", delta: "+2.1%" },
                { label: "Open RFIs", val: "12", delta: "3 overdue" },
                { label: "Labor hours (MTD)", val: "18.4k", delta: "vs forecast" },
              ].map((k) => (
                <div key={k.label} className="rounded-lg border border-stone-100 bg-stone-50/80 p-3">
                  <p className="text-[10px] font-medium uppercase tracking-wide text-stone-400">
                    {k.label}
                  </p>
                  <p className="mt-1 text-lg font-semibold tabular-nums text-stone-900">{k.val}</p>
                  <p className="text-[10px] text-stone-500">{k.delta}</p>
                </div>
              ))}
            </div>
            <div className="mt-4 rounded-lg border border-stone-100">
              <div className="grid grid-cols-12 gap-2 border-b border-stone-100 bg-stone-50/50 px-3 py-2 text-[10px] font-semibold uppercase tracking-wider text-stone-400">
                <span className="col-span-4">Vendor / trade</span>
                <span className="col-span-3">Contract</span>
                <span className="col-span-2">Billed</span>
                <span className="col-span-3 text-right">Status</span>
              </div>
              {[
                ["Steelcraft Structures", "$2.4M", "$2.1M", "In progress"],
                ["Lakeside Electrical", "$890K", "$890K", "Paid"],
                ["Summit Concrete", "$1.2M", "$600K", "Retainage"],
              ].map(([a, b, c, d]) => (
                <div
                  key={a}
                  className="grid grid-cols-12 gap-2 border-b border-stone-50 px-3 py-2.5 text-xs last:border-0"
                >
                  <span className="col-span-4 font-medium text-stone-800">{a}</span>
                  <span className="col-span-3 tabular-nums text-stone-600">{b}</span>
                  <span className="col-span-2 tabular-nums text-stone-600">{c}</span>
                  <span className="col-span-3 text-right text-stone-500">{d}</span>
                </div>
              ))}
            </div>
          </div>
        </div>
      </div>
    </div>
  );
}
