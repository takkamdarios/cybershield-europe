import { fetchBackend } from "@/lib/server-api";
import type { CisoMetrics, Risk } from "@/lib/api";
import { StatusPill } from "@/components/StatusPill";

export default async function CisoPage() {
  const metrics = await fetchBackend<CisoMetrics>("/api/v1/metrics/ciso");
  const risks = await fetchBackend<Risk[]>("/api/v1/risks");
  const critical = (risks.data ?? [])
    .filter((r) => r.residual_score >= 8)
    .sort((a, b) => b.residual_score - a.residual_score);
  return (
    <div className="space-y-8">
      <section className="space-y-3">
        <p className="text-sm uppercase tracking-[0.2em] text-accent">CISO governance</p>
        <h1 className="font-display text-3xl font-semibold text-white sm:text-4xl">Executive risk posture</h1>
        <p className="max-w-2xl text-[var(--muted)]">Figures derived from risk and asset records.</p>
      </section>
      <section className="grid gap-4 md:grid-cols-3">
        <div className="rounded-xl border border-surface-border bg-surface/80 p-5 shadow-panel">
          <p className="text-sm text-[var(--muted)]">Critical residual risks</p>
          <p className="mt-2 font-display text-3xl text-critical">{metrics.data?.critical_risks ?? "—"}</p>
        </div>
        <div className="rounded-xl border border-surface-border bg-surface/80 p-5 shadow-panel">
          <p className="text-sm text-[var(--muted)]">Overdue treatments</p>
          <p className="mt-2 font-display text-3xl text-warning">{metrics.data?.overdue_treatments ?? "—"}</p>
        </div>
        <div className="rounded-xl border border-surface-border bg-surface/80 p-5 shadow-panel">
          <p className="text-sm text-[var(--muted)]">Open investigations</p>
          <p className="mt-2 font-display text-3xl text-white">{metrics.data?.open_investigations ?? 0}</p>
        </div>
      </section>
      <section className="rounded-xl border border-surface-border bg-surface/80 shadow-panel">
        <div className="border-b border-surface-border px-5 py-4">
          <h2 className="font-display text-lg text-white">Priority risks</h2>
        </div>
        <ul className="divide-y divide-surface-border/80">
          {critical.map((risk) => (
            <li key={risk.risk_id} className="flex flex-col gap-2 px-5 py-4 sm:flex-row sm:items-center sm:justify-between">
              <div>
                <p className="text-white">{risk.title}</p>
                <p className="text-sm text-[var(--muted)]">{risk.risk_id} · owner {risk.owner}</p>
              </div>
              <div className="flex items-center gap-3">
                <span className="font-mono text-sm text-warning">R={risk.residual_score}</span>
                <StatusPill value={risk.status} />
              </div>
            </li>
          ))}
        </ul>
      </section>
    </div>
  );
}
