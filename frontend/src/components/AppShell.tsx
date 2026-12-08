"use client";

import Link from "next/link";
import { usePathname, useRouter } from "next/navigation";

const nav = [
  { href: "/", label: "SOC" },
  { href: "/alerts", label: "Alerts" },
  { href: "/incidents", label: "Incidents" },
  { href: "/ciso", label: "CISO" },
  { href: "/risks", label: "Risks" },
  { href: "/governance", label: "Governance" },
  { href: "/topology", label: "Topology" },
  { href: "/assets", label: "Assets" },
];

export function AppShell({ children }: { children: React.ReactNode }) {
  const pathname = usePathname();
  const router = useRouter();
  const isLogin = pathname.startsWith("/login");

  async function logout() {
    await fetch("/api/auth/logout", { method: "POST" });
    router.push("/login");
    router.refresh();
  }

  if (isLogin) {
    return <main>{children}</main>;
  }

  return (
    <div className="min-h-screen">
      <header className="border-b border-surface-border/80 bg-navy-950/80 backdrop-blur-md">
        <div className="mx-auto flex max-w-7xl items-center justify-between gap-6 px-4 py-4 sm:px-6">
          <div className="min-w-0">
            <p className="font-display text-xl font-semibold tracking-tight text-white sm:text-2xl">
              CyberShield Europe
            </p>
            <p className="truncate text-sm text-[var(--muted)]">
              EuroTrans Group · defensive lab platform · metrics from records
            </p>
          </div>
          <div className="flex items-center gap-3">
            <nav aria-label="Primary" className="flex flex-wrap items-center gap-1 sm:gap-2">
              {nav.map((item) => {
                const active = pathname === item.href;
                return (
                  <Link
                    key={item.href}
                    href={item.href}
                    className={`rounded-md px-3 py-2 text-sm transition ${
                      active
                        ? "bg-accent/20 text-white"
                        : "text-[var(--muted)] hover:bg-white/5 hover:text-white"
                    }`}
                  >
                    {item.label}
                  </Link>
                );
              })}
            </nav>
            <button
              type="button"
              onClick={logout}
              className="rounded-md border border-surface-border px-3 py-2 text-sm text-[var(--muted)] hover:text-white"
            >
              Log out
            </button>
          </div>
        </div>
      </header>
      <main className="mx-auto max-w-7xl px-4 py-8 sm:px-6">{children}</main>
    </div>
  );
}
