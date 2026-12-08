import { fetchBackend } from "@/lib/server-api";
import type { GovernanceAssessment } from "@/lib/api";

export default async function GovernancePage() {
  const assessments = await fetchBackend<GovernanceAssessment[]>("/api/v1/governance/assessments");

  return (
    <div className="space-y-6">
      <div>
        <h1 className="font-display text-3xl font-semibold text-white">European governance drafts</h1>
        <p className="mt-2 max-w-2xl text-[var(--muted)]">
          NIS2 / CyFun / GDPR assessment drafts with configurable deadline previews. This tool does
          not certify compliance and never transmits regulatory notices. Human review is mandatory.
        </p>
      </div>
      {assessments.error ? (
        <p className="rounded-md border border-warning/40 bg-warning/10 px-4 py-3 text-sm text-warning">
          {assessments.error}
        </p>
      ) : null}
      <div className="space-y-4">
        {(assessments.data ?? []).map((item) => (
          <article
            key={item.assessment_id}
            className="rounded-xl border border-surface-border bg-surface/80 p-5 shadow-panel"
          >
            <div className="flex flex-wrap items-center justify-between gap-2">
              <h2 className="font-display text-xl text-white">{item.title}</h2>
              <span className="rounded bg-accent/15 px-2 py-0.5 text-xs uppercase text-accent">
                {item.framework}
              </span>
            </div>
            <p className="mt-2 font-mono text-xs text-[var(--muted)]">{item.assessment_id}</p>
            <p className="mt-3 text-sm text-[var(--muted)]">{item.deadlines.notes}</p>
            <ul className="mt-4 space-y-1 font-mono text-xs text-white">
              <li>Early warning: {item.deadlines.early_warning_deadline ?? "n/a"}</li>
              <li>Notification: {item.deadlines.notification_deadline ?? "n/a"}</li>
              <li>Final report: {item.deadlines.final_report_deadline ?? "n/a"}</li>
            </ul>
            <p className="mt-4 text-sm">
              Status: {item.status} · transmitted: {String(item.transmitted)} · human review:{" "}
              {String(item.human_review_required)}
            </p>
          </article>
        ))}
      </div>
    </div>
  );
}
