const zones = [
  { name: "Gateway", cidr: "10.50.1.0/24", nodes: ["lab-gateway 10.50.1.10"] },
  { name: "Application", cidr: "10.50.2.0/24", nodes: ["freight-booking-api 10.50.2.20"] },
  { name: "Monitoring", cidr: "10.50.3.0/24", nodes: ["prometheus 10.50.3.30"] },
  { name: "Data", cidr: "10.50.4.0/24", nodes: ["core-postgres 10.50.4.40"] },
];

export default function TopologyPage() {
  return (
    <div className="space-y-6">
      <div>
        <h1 className="font-display text-3xl font-semibold text-white">Reference topology</h1>
        <p className="mt-2 max-w-2xl text-[var(--muted)]">
          Parent range <span className="font-mono text-white">10.50.0.0/16</span>. These are
          documentation/reference addresses for the isolated lab — not a claim that the local
          cluster currently routes them. Interactive React Flow/Cytoscape views follow once the lab
          is running.
        </p>
      </div>
      <div className="grid gap-4 md:grid-cols-2">
        {zones.map((zone) => (
          <article
            key={zone.name}
            className="rounded-xl border border-surface-border bg-surface/80 p-5 shadow-panel"
          >
            <h2 className="font-display text-xl text-white">{zone.name}</h2>
            <p className="mt-1 font-mono text-sm text-accent">{zone.cidr}</p>
            <ul className="mt-4 space-y-2 text-sm text-[var(--muted)]">
              {zone.nodes.map((node) => (
                <li key={node} className="rounded-md bg-navy-900/70 px-3 py-2 font-mono text-xs text-white">
                  {node}
                </li>
              ))}
            </ul>
            <p className="mt-4 text-xs text-[var(--muted)]">Simulated lab node · default-deny intended</p>
          </article>
        ))}
      </div>
    </div>
  );
}
