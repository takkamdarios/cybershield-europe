"use client";

import { useMemo, useState } from "react";
import { useRouter } from "next/navigation";
import { StatusPill } from "@/components/StatusPill";
import type { Asset, Risk } from "@/lib/api";

export function RiskWorkbench({ risks, assets }: { risks: Risk[]; assets: Asset[] }) {
  const router = useRouter();
  const [message, setMessage] = useState<string | null>(null);
  const [title, setTitle] = useState("");
  const [assetId, setAssetId] = useState(assets[0]?.asset_id ?? "");
  const [threat, setThreat] = useState("");
  const [vulnerability, setVulnerability] = useState("");
  const [likelihood, setLikelihood] = useState(3);
  const [impact, setImpact] = useState(3);
  const [residual, setResidual] = useState(6);
  const [owner, setOwner] = useState("risk_manager");

  const matrix = useMemo(() => {
    const cells: Record<string, Risk[]> = {};
    for (const risk of risks) {
      const key = `${risk.likelihood}-${risk.impact}`;
      cells[key] = [...(cells[key] ?? []), risk];
    }
    return cells;
  }, [risks]);

  async function createRisk() {
    setMessage(null);
    const response = await fetch("/api/backend/risks", {
      method: "POST",
      body: JSON.stringify({
        asset_id: assetId,
        title,
        threat,
        vulnerability,
        likelihood,
        impact,
        residual_score: residual,
        owner,
        treatment: "mitigate",
        status: "identified",
      }),
    });
    if (!response.ok) {
      setMessage(await response.text());
      return;
    }
    setTitle("");
    setThreat("");
    setVulnerability("");
    router.refresh();
  }

  async function treat(riskId: string, treatment: string, acceptance?: string) {
    setMessage(null);
    const response = await fetch(`/api/backend/risks/${riskId}`, {
      method: "PATCH",
      body: JSON.stringify(
        treatment === "accept"
          ? { treatment, acceptance_justification: acceptance || "Accepted by authorized owner" }
          : { treatment, status: "treating" },
      ),
    });
    if (!response.ok) {
      setMessage(await response.text());
      return;
    }
    router.refresh();
  }

  return (
    <div className="space-y-8">
      <section>
        <h2 className="font-display text-xl text-white">5×5 risk matrix</h2>
        <p className="mt-1 text-sm text-[var(--muted)]">Cells show risks by likelihood (rows) × impact (columns).</p>
        <div className="mt-4 overflow-x-auto">
          <table className="min-w-full border-collapse text-center text-xs">
            <thead>
              <tr>
                <th className="p-2 text-[var(--muted)]">L\\I</th>
                {[1, 2, 3, 4, 5].map((i) => (
                  <th key={i} className="p-2 text-[var(--muted)]">
                    {i}
                  </th>
                ))}
              </tr>
            </thead>
            <tbody>
              {[5, 4, 3, 2, 1].map((l) => (
                <tr key={l}>
                  <th className="p-2 text-[var(--muted)]">{l}</th>
                  {[1, 2, 3, 4, 5].map((i) => {
                    const score = l * i;
                    const tone =
                      score >= 15 ? "bg-critical/20" : score >= 8 ? "bg-warning/15" : "bg-healthy/10";
                    const cell = matrix[`${l}-${i}`] ?? [];
                    return (
                      <td key={`${l}-${i}`} className={`border border-surface-border p-2 ${tone}`}>
                        <div className="font-mono text-[10px] text-[var(--muted)]">{score}</div>
                        {cell.map((r) => (
                          <div key={r.risk_id} className="mt-1 truncate text-[10px] text-white" title={r.title}>
                            {r.risk_id}
                          </div>
                        ))}
                      </td>
                    );
                  })}
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      </section>

      <section className="rounded-xl border border-surface-border bg-surface/80 p-5 shadow-panel">
        <h2 className="font-display text-xl text-white">Create risk</h2>
        <div className="mt-4 grid gap-3 md:grid-cols-2">
          <input className="rounded-md border border-surface-border bg-navy-900 px-3 py-2 text-white" placeholder="Title" value={title} onChange={(e) => setTitle(e.target.value)} />
          <select className="rounded-md border border-surface-border bg-navy-900 px-3 py-2 text-white" value={assetId} onChange={(e) => setAssetId(e.target.value)}>
            {assets.map((a) => (
              <option key={a.asset_id} value={a.asset_id}>
                {a.name}
              </option>
            ))}
          </select>
          <input className="rounded-md border border-surface-border bg-navy-900 px-3 py-2 text-white" placeholder="Threat" value={threat} onChange={(e) => setThreat(e.target.value)} />
          <input className="rounded-md border border-surface-border bg-navy-900 px-3 py-2 text-white" placeholder="Vulnerability" value={vulnerability} onChange={(e) => setVulnerability(e.target.value)} />
          <label className="text-sm text-[var(--muted)]">
            Likelihood {likelihood}
            <input type="range" min={1} max={5} value={likelihood} onChange={(e) => setLikelihood(Number(e.target.value))} className="mt-1 w-full" />
          </label>
          <label className="text-sm text-[var(--muted)]">
            Impact {impact}
            <input type="range" min={1} max={5} value={impact} onChange={(e) => setImpact(Number(e.target.value))} className="mt-1 w-full" />
          </label>
          <label className="text-sm text-[var(--muted)]">
            Residual score {residual}
            <input type="range" min={1} max={25} value={residual} onChange={(e) => setResidual(Number(e.target.value))} className="mt-1 w-full" />
          </label>
          <input className="rounded-md border border-surface-border bg-navy-900 px-3 py-2 text-white" placeholder="Owner" value={owner} onChange={(e) => setOwner(e.target.value)} />
        </div>
        <p className="mt-2 text-sm text-[var(--muted)]">Inherent score preview: {likelihood * impact}</p>
        <button type="button" onClick={createRisk} className="mt-4 rounded-md bg-accent px-4 py-2 text-sm text-white">
          Create risk
        </button>
      </section>

      <section className="overflow-x-auto rounded-xl border border-surface-border bg-surface/80 shadow-panel">
        <table className="min-w-full text-left text-sm">
          <thead className="text-[var(--muted)]">
            <tr>
              <th className="px-4 py-3">Risk</th>
              <th className="px-4 py-3">L×I</th>
              <th className="px-4 py-3">Residual</th>
              <th className="px-4 py-3">Status</th>
              <th className="px-4 py-3">Actions</th>
            </tr>
          </thead>
          <tbody>
            {risks.map((risk) => (
              <tr key={risk.risk_id} className="border-t border-surface-border/80">
                <td className="px-4 py-3 text-white">{risk.title}</td>
                <td className="px-4 py-3 font-mono">
                  {risk.likelihood}×{risk.impact}={risk.inherent_score}
                </td>
                <td className="px-4 py-3 text-warning">{risk.residual_score}</td>
                <td className="px-4 py-3">
                  <StatusPill value={risk.status} />
                </td>
                <td className="px-4 py-3">
                  <div className="flex flex-wrap gap-2">
                    <button type="button" className="text-xs text-accent" onClick={() => treat(risk.risk_id, "mitigate")}>
                      Mitigate
                    </button>
                    <button type="button" className="text-xs text-warning" onClick={() => treat(risk.risk_id, "accept")}>
                      Accept
                    </button>
                  </div>
                </td>
              </tr>
            ))}
          </tbody>
        </table>
      </section>
      {message ? <p className="text-sm text-warning">{message}</p> : null}
    </div>
  );
}
