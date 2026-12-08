import { StatusPill } from "@/components/StatusPill";
import { fetchWithAuth, type Asset } from "@/lib/api";

export default async function AssetsPage() {
  const assets = await fetchWithAuth<Asset[]>("/api/v1/assets");

  return (
    <div className="space-y-6">
      <div>
        <h1 className="font-display text-3xl font-semibold text-white">Asset inventory</h1>
        <p className="mt-2 text-[var(--muted)]">
          Lab and simulated assets only. Do not treat fictional nodes as monitored production
          infrastructure.
        </p>
      </div>
      {assets.error ? (
        <p className="rounded-md border border-warning/40 bg-warning/10 px-4 py-3 text-sm text-warning">
          {assets.error}
        </p>
      ) : null}
      <div className="overflow-x-auto rounded-xl border border-surface-border bg-surface/80 shadow-panel">
        <table className="min-w-full text-left text-sm">
          <thead className="text-[var(--muted)]">
            <tr>
              <th className="px-5 py-3">ID</th>
              <th className="px-5 py-3">Name</th>
              <th className="px-5 py-3">Owner</th>
              <th className="px-5 py-3">Env</th>
              <th className="px-5 py-3">Status</th>
            </tr>
          </thead>
          <tbody>
            {(assets.data ?? []).map((asset) => (
              <tr key={asset.asset_id} className="border-t border-surface-border/80">
                <td className="px-5 py-3 font-mono text-xs">{asset.asset_id}</td>
                <td className="px-5 py-3 text-white">{asset.name}</td>
                <td className="px-5 py-3">{asset.owner}</td>
                <td className="px-5 py-3">{asset.environment}</td>
                <td className="px-5 py-3">
                  <StatusPill value={asset.status} />
                </td>
              </tr>
            ))}
          </tbody>
        </table>
      </div>
    </div>
  );
}
