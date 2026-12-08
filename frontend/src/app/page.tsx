import { StatusPill } from "@/components/StatusPill";
import {
  fetchWithAuth,
  type CisoMetrics,
  type NetworkEvent,
  type SecurityAlert,
} from "@/lib/api";

export default async function SocDashboardPage() {
  const metrics = await fetchWithAuth<CisoMetrics>("/api/v1/metrics/ciso");
  const alerts = await fetchWithAuth<SecurityAlert[]>("/api/v1/alerts");
  const events = await fetchWithAuth<NetworkEvent[]>("/api/v1/events");

  const openAlerts = (alerts.data ?? []).filter((a) => a.status === "new" || a.status === "investigating");

  return (
    <div className="space-y-8">
      <section className="space-y-3">
        <p className="text-sm uppercase tracking-[0.2em] text-accent">SOC operations</p>
        <h1 className="font-display text-3xl font-semibold text-white sm:text-4xl">
          Security operations overview
        </h1>
        <p className="max-w-2xl text-[var(--muted)]">
          Metrics are calculated from seeded/lab records. Observation kinds distinguish replay,
          synthetic and live lab data — not production detections.
        </p>
      </section>

      {metrics.error ? (
        <p className="rounded-md border border-warning/40 bg-warning/10 px-4 py-3 text-sm text-warning">
          {metrics.error}
        </p>
      ) : null}

      <section className="grid gap-4 sm:grid-cols-2 lg:grid-cols-4">
        {[
          { label: "Open investigations", value: metrics.data?.open_investigations ?? "—" },
          { label: "Open incidents", value: metrics.data?.open_incidents ?? "—" },
          { label: "Assets in inventory", value: metrics.data?.asset_count ?? "—" },
          {
            label: "High/critical alerts",
            value:
              (metrics.data?.alerts_by_severity?.high ?? 0) +
              (metrics.data?.alerts_by_severity?.critical ?? 0),
          },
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

      <section className="grid gap-4 lg:grid-cols-2">
        <div className="rounded-xl border border-surface-border bg-surface/80 shadow-panel">
          <div className="border-b border-surface-border px-5 py-4">
            <h2 className="font-display text-lg text-white">Active alerts</h2>
            <p className="text-sm text-[var(--muted)]">Filterable investigation queue</p>
          </div>
          <ul className="divide-y divide-surface-border/80">
            {openAlerts.map((alert) => (
              <li key={alert.alert_id} className="px-5 py-4">
                <div className="flex flex-wrap items-center justify-between gap-2">
                  <p className="text-white">{alert.title}</p>
                  <StatusPill value={alert.severity} />
                </div>
                <p className="mt-1 text-xs text-[var(--muted)]">
                  {alert.alert_id} · {alert.status} · {alert.observation_kind}
                  {alert.simulated ? " · simulated" : ""}
                </p>
              </li>
            ))}
            {!openAlerts.length ? (
              <li className="px-5 py-6 text-sm text-[var(--muted)]">No open alerts loaded.</li>
            ) : null}
          </ul>
        </div>

        <div className="rounded-xl border border-surface-border bg-surface/80 shadow-panel">
          <div className="border-b border-surface-border px-5 py-4">
            <h2 className="font-display text-lg text-white">Recent network events</h2>
            <p className="text-sm text-[var(--muted)]">Normalized lab/replay/synthetic events</p>
          </div>
          <ul className="divide-y divide-surface-border/80">
            {(events.data ?? []).map((event) => (
              <li key={event.event_id} className="px-5 py-4 font-mono text-xs">
                <p className="text-white">
                  {event.source} → {event.destination} · {event.protocol}
                </p>
                <p className="mt-1 text-[var(--muted)]">
                  {event.event_type} · {event.observation_kind} · {event.utc_timestamp}
                </p>
              </li>
            ))}
            {!events.data?.length ? (
              <li className="px-5 py-6 font-sans text-sm text-[var(--muted)]">No events loaded.</li>
            ) : null}
          </ul>
        </div>
      </section>
    </div>
  );
}
