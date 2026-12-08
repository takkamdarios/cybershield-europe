import { RiskWorkbench } from "@/components/RiskWorkbench";
import { fetchBackend } from "@/lib/server-api";
import type { Asset, Risk } from "@/lib/api";

export default async function RisksPage() {
  const risks = await fetchBackend<Risk[]>("/api/v1/risks");
  const assets = await fetchBackend<Asset[]>("/api/v1/assets");
  return (
    <div className="space-y-6">
      <div>
        <h1 className="font-display text-3xl font-semibold text-white">Risk register</h1>
        <p className="mt-2 max-w-2xl text-[var(--muted)]">
          Create risks, view the 5×5 matrix, and apply treatments. Acceptance requires justification.
        </p>
      </div>
      {risks.error || assets.error ? (
        <p className="rounded-md border border-warning/40 bg-warning/10 px-4 py-3 text-sm text-warning">
          {risks.error || assets.error}
        </p>
      ) : (
        <RiskWorkbench risks={risks.data ?? []} assets={assets.data ?? []} />
      )}
    </div>
  );
}
