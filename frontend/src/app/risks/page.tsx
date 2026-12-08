import { StatusPill } from "@/components/StatusPill";
import { fetchWithAuth, type Risk } from "@/lib/api";

export default async function RisksPage() {
  const risks = await fetchWithAuth<Risk[]>("/api/v1/risks");

  return (
    <div className="space-y-6">
      <div>
        <h1 className="font-display text-3xl font-semibold text-white">Risk register</h1>
        <p className="mt-2 max-w-2xl text-[var(--muted)]">
          Configurable 5×5 scoring (likelihood × impact). Treatments: mitigate, avoid, transfer,
          accept. Scores support prioritization only — not compliance certification.
        </p>
      </div>
      <div className="overflow-x-auto rounded-xl border border-surface-border bg-surface/80 shadow-panel">
        <table className="min-w-full text-left text-sm">
          <thead className="text-[var(--muted)]">
            <tr>
              <th className="px-5 py-3">Risk</th>
              <th className="px-5 py-3">L×I</th>
              <th className="px-5 py-3">Inherent</th>
              <th className="px-5 py-3">Residual</th>
              <th className="px-5 py-3">Treatment</th>
              <th className="px-5 py-3">Status</th>
            </tr>
          </thead>
          <tbody>
            {(risks.data ?? []).map((risk) => (
              <tr key={risk.risk_id} className="border-t border-surface-border/80">
                <td className="px-5 py-3">
                  <p className="text-white">{risk.title}</p>
                  <p className="font-mono text-xs text-[var(--muted)]">{risk.risk_id}</p>
                </td>
                <td className="px-5 py-3 font-mono">
                  {risk.likelihood}×{risk.impact}
                </td>
                <td className="px-5 py-3">{risk.inherent_score}</td>
                <td className="px-5 py-3 text-warning">{risk.residual_score}</td>
                <td className="px-5 py-3 capitalize">{risk.treatment}</td>
                <td className="px-5 py-3">
                  <StatusPill value={risk.status} />
                </td>
              </tr>
            ))}
          </tbody>
        </table>
      </div>
    </div>
  );
}
