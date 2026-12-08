"use client";

import { useRouter } from "next/navigation";
import { useState } from "react";
import { StatusPill } from "@/components/StatusPill";
import type { SecurityAlert } from "@/lib/api";

export function AlertWorkbench({ alerts }: { alerts: SecurityAlert[] }) {
  const router = useRouter();
  const [selected, setSelected] = useState(alerts[0]?.alert_id ?? "");
  const [note, setNote] = useState("");
  const [message, setMessage] = useState<string | null>(null);
  const [busy, setBusy] = useState(false);
  const current = alerts.find((a) => a.alert_id === selected) ?? alerts[0];

  async function call(path: string, method: string, body?: unknown) {
    setBusy(true);
    setMessage(null);
    const response = await fetch(`/api/backend/${path}`, {
      method,
      body: body ? JSON.stringify(body) : undefined,
    });
    setBusy(false);
    if (!response.ok) {
      setMessage(await response.text());
      return null;
    }
    router.refresh();
    return response.json();
  }

  if (!current) {
    return <p className="text-sm text-[var(--muted)]">No alerts available.</p>;
  }

  return (
    <div className="grid gap-4 lg:grid-cols-[1fr_1.2fr]">
      <ul className="rounded-xl border border-surface-border bg-surface/80 shadow-panel divide-y divide-surface-border/80">
        {alerts.map((alert) => (
          <li key={alert.alert_id}>
            <button
              type="button"
              className={`w-full px-4 py-3 text-left ${selected === alert.alert_id ? "bg-accent/10" : ""}`}
              onClick={() => setSelected(alert.alert_id)}
            >
              <div className="flex items-center justify-between gap-2">
                <span className="text-sm text-white">{alert.title}</span>
                <StatusPill value={alert.severity} />
              </div>
              <p className="mt-1 font-mono text-xs text-[var(--muted)]">
                {alert.alert_id} · {alert.status}
              </p>
            </button>
          </li>
        ))}
      </ul>

      <div className="space-y-4 rounded-xl border border-surface-border bg-surface/80 p-5 shadow-panel">
        <h2 className="font-display text-xl text-white">{current.title}</h2>
        <p className="text-sm text-[var(--muted)]">
          Asset {current.asset_id ?? "n/a"} · {current.observation_kind} · events{" "}
          {(current.event_ids ?? []).join(", ") || "none"}
        </p>
        <div className="flex flex-wrap gap-2">
          <StatusPill value={current.status} />
          <StatusPill value={current.severity} />
        </div>
        <div>
          <p className="text-sm text-[var(--muted)]">Notes</p>
          <ul className="mt-1 list-disc space-y-1 pl-5 text-sm text-white">
            {(current.notes ?? []).map((item) => (
              <li key={item}>{item}</li>
            ))}
          </ul>
        </div>
        <label className="block text-sm">
          <span className="text-[var(--muted)]">Investigation note</span>
          <textarea
            className="mt-1 w-full rounded-md border border-surface-border bg-navy-900 px-3 py-2 text-white"
            rows={3}
            value={note}
            onChange={(e) => setNote(e.target.value)}
          />
        </label>
        <div className="flex flex-wrap gap-2">
          <button
            type="button"
            disabled={busy}
            className="rounded-md bg-accent px-3 py-2 text-sm text-white disabled:opacity-50"
            onClick={() =>
              call(`alerts/${current.alert_id}`, "PATCH", {
                status: "investigating",
                assignee: "soc@eurotrans.example",
                note,
              })
            }
          >
            Investigate
          </button>
          <button
            type="button"
            disabled={busy}
            className="rounded-md border border-warning/40 px-3 py-2 text-sm text-warning disabled:opacity-50"
            onClick={() =>
              call(`alerts/${current.alert_id}`, "PATCH", {
                false_positive: true,
                note: note || "Marked false positive",
              })
            }
          >
            False positive
          </button>
          <button
            type="button"
            disabled={busy}
            className="rounded-md bg-critical/80 px-3 py-2 text-sm text-white disabled:opacity-50"
            onClick={async () => {
              const result = await call(`alerts/${current.alert_id}/escalate`, "POST", {
                impact: "Under investigation — lab escalation",
                note: note || "Escalated from alert workbench",
                affected_asset_ids: current.asset_id ? [current.asset_id] : [],
              });
              if (result?.incident_id) {
                setMessage(`Created incident ${result.incident_id}`);
                router.push("/incidents");
              }
            }}
          >
            Escalate to incident
          </button>
        </div>
        {message ? <p className="text-sm text-warning">{message}</p> : null}
      </div>
    </div>
  );
}
