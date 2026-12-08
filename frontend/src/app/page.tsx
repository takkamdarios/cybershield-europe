import { StatusPill } from "@/components/StatusPill";
import { fetchWithAuth, type Asset, type CisoMetrics } from "@/lib/api";

export default async function SocDashboardPage() {
  const metrics = await fetchWithAuth<CisoMetrics>("/api/v1/metrics/ciso");
  const assets = await fetchWithAuth<Asset[]>("/api/v1/assets");

  return (
    <div className="space-y-8">
      <section className="space-y-3">
        <p className="text-sm uppercase tracking-[0.2em] text-accent">SOC operations</p>
        <h1 className="font-display text-3xl font-semibold text-white sm:text-4xl">
          Security operations overview
        </h1>
        <p className="max-w-2xl text-[var(--muted)]">
          Events, alerts and investigations will land here. Current figures are calculated from seeded
          lab records and are explicitly marked as simulations — not production detections.
        </p>
      </section>

      {metrics.error ? (
        <p className="rounded-md border border-warning/40 bg-warning/10 px-4 py-3 text-sm text-warning">
          {metrics.error}
        </p>
      ) : null}

      <section className="grid gap-4 sm:grid-cols-2 lg:grid-cols-4">
        {[
          { label: "Assets in inventory", value: metrics.data?.asset_count ?? "—" },
          { label: "Critical / high residual risks", value: metrics.data?.critical_risks ?? "—" },
          { label: "Overdue treatments", value: metrics.data?.overdue_treatments ?? "—" },
          { label: "Open investigations", value: metrics.data?.open_investigations ?? 0 },
        ].map((card) => (
          <div
            key={card.label}
            className="rounded-xl border border-surface-border bg-surface/80 p-5 shadow-panel"
          >
            <p className="text-sm text-[var(--muted)]">{card.label}</p>
            <p className="mt-2 font-display text-3xl font-semibold text-white">{card.value}</p>
          </div>
        ))}
      </section>

      <section className="rounded-xl border border-surface-border bg-surface/80 shadow-panel">
        <div className="border-b border-surface-border px-5 py-4">
          <h2 className="font-display text-lg text-white">Recent lab assets</h2>
          <p className="text-sm text-[var(--muted)]">Reference topology nodes — simulated inventory</p>
        </div>
        <div className="overflow-x-auto">
          <table className="min-w-full text-left text-sm">
            <thead className="text-[var(--muted)]">
              <tr>
                <th className="px-5 py-3 font-medium">Name</th>
                <th className="px-5 py-3 font-medium">Type</th>
                <th className="px-5 py-3 font-medium">Address</th>
                <th className="px-5 py-3 font-medium">Status</th>
                <th className="px-5 py-3 font-medium">Criticality</th>
              </tr>
            </thead>
            <tbody>
              {(assets.data ?? []).map((asset) => (
                <tr key={asset.asset_id} className="border-t border-surface-border/80">
                  <td className="px-5 py-3 text-white">{asset.name}</td>
                  <td className="px-5 py-3 capitalize">{asset.asset_type}</td>
                  <td className="px-5 py-3 font-mono text-xs">{asset.ip_or_service_id}</td>
                  <td className="px-5 py-3">
                    <StatusPill value={asset.status} />
                  </td>
                  <td className="px-5 py-3">
                    <StatusPill value={asset.criticality} />
                  </td>
                </tr>
              ))}
              {!assets.data?.length ? (
                <tr>
                  <td className="px-5 py-6 text-[var(--muted)]" colSpan={5}>
                    No asset data yet. Start the API with seed data enabled.
                  </td>
                </tr>
              ) : null}
            </tbody>
          </table>
        </div>
      </section>
    </div>
  );
}
