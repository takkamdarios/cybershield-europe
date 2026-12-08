from pathlib import Path

root = Path(__file__).resolve().parents[1]
frontend = root / "frontend" / "src" / "app"

(frontend / "page.tsx").write_text(
    """import { StatusPill } from \"@/components/StatusPill\";
import { fetchBackend } from \"@/lib/server-api\";
import type { CisoMetrics, NetworkEvent, SecurityAlert } from \"@/lib/api\";

export default async function SocDashboardPage() {
  const metrics = await fetchBackend<CisoMetrics>(\"/api/v1/metrics/ciso\");
  const alerts = await fetchBackend<SecurityAlert[]>(\"/api/v1/alerts\");
  const events = await fetchBackend<NetworkEvent[]>(\"/api/v1/events\");
  const openAlerts = (alerts.data ?? []).filter((a) => a.status === \"new\" || a.status === \"investigating\");

  return (
    <div className=\"space-y-8\">
      <section className=\"space-y-3\">
        <p className=\"text-sm uppercase tracking-[0.2em] text-accent\">SOC operations</p>
        <h1 className=\"font-display text-3xl font-semibold text-white sm:text-4xl\">Security operations overview</h1>
        <p className=\"max-w-2xl text-[var(--muted)]\">
          Metrics are calculated from underlying alert, incident, asset and risk records.
        </p>
      </section>
      {metrics.error ? (
        <p className=\"rounded-md border border-warning/40 bg-warning/10 px-4 py-3 text-sm text-warning\">{metrics.error}</p>
      ) : null}
      <section className=\"grid gap-4 sm:grid-cols-2 lg:grid-cols-4\">
        {[
          { label: \"Open investigations\", value: metrics.data?.open_investigations ?? \"—\" },
          { label: \"Open incidents\", value: metrics.data?.open_incidents ?? \"—\" },
          { label: \"Assets in inventory\", value: metrics.data?.asset_count ?? \"—\" },
          {
            label: \"High/critical alerts\",
            value: (metrics.data?.alerts_by_severity?.high ?? 0) + (metrics.data?.alerts_by_severity?.critical ?? 0),
          },
        ].map((card) => (
          <div key={card.label} className=\"rounded-xl border border-surface-border bg-surface/80 p-5 shadow-panel\">
            <p className=\"text-sm text-[var(--muted)]\">{card.label}</p>
            <p className=\"mt-2 font-display text-3xl font-semibold text-white\">{card.value}</p>
          </div>
        ))}
      </section>
      <section className=\"grid gap-4 lg:grid-cols-2\">
        <div className=\"rounded-xl border border-surface-border bg-surface/80 shadow-panel\">
          <div className=\"border-b border-surface-border px-5 py-4\">
            <h2 className=\"font-display text-lg text-white\">Active alerts</h2>
          </div>
          <ul className=\"divide-y divide-surface-border/80\">
            {openAlerts.map((alert) => (
              <li key={alert.alert_id} className=\"px-5 py-4\">
                <div className=\"flex flex-wrap items-center justify-between gap-2\">
                  <p className=\"text-white\">{alert.title}</p>
                  <StatusPill value={alert.severity} />
                </div>
                <p className=\"mt-1 text-xs text-[var(--muted)]\">
                  {alert.alert_id} · {alert.status} · {alert.observation_kind}
                </p>
              </li>
            ))}
            {!openAlerts.length ? <li className=\"px-5 py-6 text-sm text-[var(--muted)]\">No open alerts.</li> : null}
          </ul>
        </div>
        <div className=\"rounded-xl border border-surface-border bg-surface/80 shadow-panel\">
          <div className=\"border-b border-surface-border px-5 py-4\">
            <h2 className=\"font-display text-lg text-white\">Recent network events</h2>
          </div>
          <ul className=\"divide-y divide-surface-border/80\">
            {(events.data ?? []).map((event) => (
              <li key={event.event_id} className=\"px-5 py-4 font-mono text-xs\">
                <p className=\"text-white\">
                  {event.source} → {event.destination} · {event.protocol}
                </p>
                <p className=\"mt-1 text-[var(--muted)]\">
                  {event.event_type} · {event.observation_kind}
                </p>
              </li>
            ))}
          </ul>
        </div>
      </section>
    </div>
  );
}
""",
    encoding="utf-8",
)

(frontend / "risks" / "page.tsx").write_text(
    """import { RiskWorkbench } from \"@/components/RiskWorkbench\";
import { fetchBackend } from \"@/lib/server-api\";
import type { Asset, Risk } from \"@/lib/api\";

export default async function RisksPage() {
  const risks = await fetchBackend<Risk[]>(\"/api/v1/risks\");
  const assets = await fetchBackend<Asset[]>(\"/api/v1/assets\");
  return (
    <div className=\"space-y-6\">
      <div>
        <h1 className=\"font-display text-3xl font-semibold text-white\">Risk register</h1>
        <p className=\"mt-2 max-w-2xl text-[var(--muted)]\">
          Create risks, view the 5×5 matrix, and apply treatments. Acceptance requires justification.
        </p>
      </div>
      {risks.error || assets.error ? (
        <p className=\"rounded-md border border-warning/40 bg-warning/10 px-4 py-3 text-sm text-warning\">
          {risks.error || assets.error}
        </p>
      ) : (
        <RiskWorkbench risks={risks.data ?? []} assets={assets.data ?? []} />
      )}
    </div>
  );
}
""",
    encoding="utf-8",
)

(frontend / "assets" / "page.tsx").write_text(
    """import { StatusPill } from \"@/components/StatusPill\";
import { fetchBackend } from \"@/lib/server-api\";
import type { Asset } from \"@/lib/api\";

export default async function AssetsPage() {
  const assets = await fetchBackend<Asset[]>(\"/api/v1/assets\");
  return (
    <div className=\"space-y-6\">
      <div>
        <h1 className=\"font-display text-3xl font-semibold text-white\">Asset inventory</h1>
        <p className=\"mt-2 text-[var(--muted)]\">Lab and simulated assets only.</p>
      </div>
      {assets.error ? (
        <p className=\"rounded-md border border-warning/40 bg-warning/10 px-4 py-3 text-sm text-warning\">{assets.error}</p>
      ) : null}
      <div className=\"overflow-x-auto rounded-xl border border-surface-border bg-surface/80 shadow-panel\">
        <table className=\"min-w-full text-left text-sm\">
          <thead className=\"text-[var(--muted)]\">
            <tr>
              <th className=\"px-5 py-3\">ID</th>
              <th className=\"px-5 py-3\">Name</th>
              <th className=\"px-5 py-3\">Owner</th>
              <th className=\"px-5 py-3\">Env</th>
              <th className=\"px-5 py-3\">Status</th>
            </tr>
          </thead>
          <tbody>
            {(assets.data ?? []).map((asset) => (
              <tr key={asset.asset_id} className=\"border-t border-surface-border/80\">
                <td className=\"px-5 py-3 font-mono text-xs\">{asset.asset_id}</td>
                <td className=\"px-5 py-3 text-white\">{asset.name}</td>
                <td className=\"px-5 py-3\">{asset.owner}</td>
                <td className=\"px-5 py-3\">{asset.environment}</td>
                <td className=\"px-5 py-3\"><StatusPill value={asset.status} /></td>
              </tr>
            ))}
          </tbody>
        </table>
      </div>
    </div>
  );
}
""",
    encoding="utf-8",
)

(frontend / "ciso" / "page.tsx").write_text(
    """import { fetchBackend } from \"@/lib/server-api\";
import type { CisoMetrics, Risk } from \"@/lib/api\";
import { StatusPill } from \"@/components/StatusPill\";

export default async function CisoPage() {
  const metrics = await fetchBackend<CisoMetrics>(\"/api/v1/metrics/ciso\");
  const risks = await fetchBackend<Risk[]>(\"/api/v1/risks\");
  const critical = (risks.data ?? [])
    .filter((r) => r.residual_score >= 8)
    .sort((a, b) => b.residual_score - a.residual_score);
  return (
    <div className=\"space-y-8\">
      <section className=\"space-y-3\">
        <p className=\"text-sm uppercase tracking-[0.2em] text-accent\">CISO governance</p>
        <h1 className=\"font-display text-3xl font-semibold text-white sm:text-4xl\">Executive risk posture</h1>
        <p className=\"max-w-2xl text-[var(--muted)]\">Figures derived from risk and asset records.</p>
      </section>
      <section className=\"grid gap-4 md:grid-cols-3\">
        <div className=\"rounded-xl border border-surface-border bg-surface/80 p-5 shadow-panel\">
          <p className=\"text-sm text-[var(--muted)]\">Critical residual risks</p>
          <p className=\"mt-2 font-display text-3xl text-critical\">{metrics.data?.critical_risks ?? \"—\"}</p>
        </div>
        <div className=\"rounded-xl border border-surface-border bg-surface/80 p-5 shadow-panel\">
          <p className=\"text-sm text-[var(--muted)]\">Overdue treatments</p>
          <p className=\"mt-2 font-display text-3xl text-warning\">{metrics.data?.overdue_treatments ?? \"—\"}</p>
        </div>
        <div className=\"rounded-xl border border-surface-border bg-surface/80 p-5 shadow-panel\">
          <p className=\"text-sm text-[var(--muted)]\">Open investigations</p>
          <p className=\"mt-2 font-display text-3xl text-white\">{metrics.data?.open_investigations ?? 0}</p>
        </div>
      </section>
      <section className=\"rounded-xl border border-surface-border bg-surface/80 shadow-panel\">
        <div className=\"border-b border-surface-border px-5 py-4\">
          <h2 className=\"font-display text-lg text-white\">Priority risks</h2>
        </div>
        <ul className=\"divide-y divide-surface-border/80\">
          {critical.map((risk) => (
            <li key={risk.risk_id} className=\"flex flex-col gap-2 px-5 py-4 sm:flex-row sm:items-center sm:justify-between\">
              <div>
                <p className=\"text-white\">{risk.title}</p>
                <p className=\"text-sm text-[var(--muted)]\">{risk.risk_id} · owner {risk.owner}</p>
              </div>
              <div className=\"flex items-center gap-3\">
                <span className=\"font-mono text-sm text-warning\">R={risk.residual_score}</span>
                <StatusPill value={risk.status} />
              </div>
            </li>
          ))}
        </ul>
      </section>
    </div>
  );
}
""",
    encoding="utf-8",
)

for rel in ["incidents/page.tsx", "governance/page.tsx"]:
    path = frontend / rel
    text = path.read_text(encoding="utf-8")
    text = text.replace("fetchWithAuth", "fetchBackend")
    if "server-api" not in text:
        text = text.replace(
            'from "@/lib/api";',
            'from "@/lib/api";\nimport { fetchBackend } from "@/lib/server-api";',
        )
    path.write_text(text, encoding="utf-8")

print("pages written")
