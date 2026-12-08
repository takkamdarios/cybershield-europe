import { AlertWorkbench } from "@/components/AlertWorkbench";
import { fetchBackend } from "@/lib/server-api";
import type { SecurityAlert } from "@/lib/api";

export default async function AlertsPage() {
  const alerts = await fetchBackend<SecurityAlert[]>("/api/v1/alerts");
  return (
    <div className="space-y-6">
      <div>
        <h1 className="font-display text-3xl font-semibold text-white">Alert investigation</h1>
        <p className="mt-2 max-w-2xl text-[var(--muted)]">
          Investigate, annotate, mark false positives, or escalate into an incident. Actions call the API and write audit entries.
        </p>
      </div>
      {alerts.error ? (
        <p className="rounded-md border border-warning/40 bg-warning/10 px-4 py-3 text-sm text-warning">{alerts.error}</p>
      ) : (
        <AlertWorkbench alerts={alerts.data ?? []} />
      )}
    </div>
  );
}
