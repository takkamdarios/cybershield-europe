const toneMap: Record<string, string> = {
  healthy: "bg-healthy/15 text-healthy",
  info: "bg-accent/15 text-accent",
  low: "bg-accent/15 text-accent",
  medium: "bg-warning/15 text-warning",
  high: "bg-warning/20 text-warning",
  critical: "bg-critical/15 text-critical",
  degraded: "bg-warning/15 text-warning",
  unknown: "bg-white/10 text-[var(--muted)]",
};

export function StatusPill({ value }: { value: string }) {
  const tone = toneMap[value.toLowerCase()] ?? "bg-white/10 text-[var(--muted)]";
  return (
    <span className={`inline-flex rounded px-2 py-0.5 text-xs font-medium capitalize ${tone}`}>
      {value}
    </span>
  );
}
