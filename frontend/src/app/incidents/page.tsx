import { StatusPill } from "@/components/StatusPill";
import { fetchBackend } from "@/lib/server-api";
import type { Incident } from "@/lib/api";

export default async function IncidentsPage() {
  const incidents = await fetchBackend<Incident[]>("/api/v1/incidents");

  return (
    <div className="space-y-6">
      <div>
        <h1 className="font-display text-3xl font-semibold text-white">Incident lifecycle</h1>
        <p className="mt-2 max-w-2xl text-[var(--muted)]">
          Lifecycle: New → Investigating → Contained → Remediating → Resolved → Closed. All changes
          are audited. Reporting assessments are drafts requiring human review.
        </p>
      </div>
      {incidents.error ? (
        <p className="rounded-md border border-warning/40 bg-warning/10 px-4 py-3 text-sm text-warning">
          {incidents.error}
        </p>
      ) : null}
      <div className="space-y-4">
        {(incidents.data ?? []).map((incident) => (
          <article
            key={incident.incident_id}
            className="rounded-xl border border-surface-border bg-surface/80 p-5 shadow-panel"
          >
            <div className="flex flex-wrap items-start justify-between gap-3">
              <div>
                <h2 className="font-display text-xl text-white">{incident.title}</h2>
                <p className="mt-1 font-mono text-xs text-[var(--muted)]">{incident.incident_id}</p>
              </div>
              <div className="flex gap-2">
                <StatusPill value={incident.severity} />
                <StatusPill value={incident.status} />
              </div>
            </div>
            <p className="mt-3 text-sm text-[var(--muted)]">{incident.description}</p>
            <dl className="mt-4 grid gap-2 text-sm sm:grid-cols-2">
              <div>
                <dt className="text-[var(--muted)]">Owner</dt>
                <dd className="text-white">{incident.owner ?? "unassigned"}</dd>
              </div>
              <div>
                <dt className="text-[var(--muted)]">Awareness (UTC)</dt>
                <dd className="font-mono text-xs text-white">{incident.awareness_time}</dd>
              </div>
              <div className="sm:col-span-2">
                <dt className="text-[var(--muted)]">Affected assets</dt>
                <dd className="font-mono text-xs text-white">
                  {incident.affected_asset_ids.join(", ") || "—"}
                </dd>
              </div>
              <div className="sm:col-span-2">
                <dt className="text-[var(--muted)]">Impact</dt>
                <dd className="text-white">{incident.impact ?? "—"}</dd>
              </div>
            </dl>
            {incident.simulated ? (
              <p className="mt-3 text-xs text-warning">Simulated lab incident record</p>
            ) : null}
          </article>
        ))}
      </div>
    </div>
  );
}
