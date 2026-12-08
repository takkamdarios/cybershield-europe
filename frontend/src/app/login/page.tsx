"use client";

import { FormEvent, useState } from "react";
import { useRouter } from "next/navigation";

export default function LoginPage() {
  const router = useRouter();
  const [email, setEmail] = useState("soc@eurotrans.example");
  const [password, setPassword] = useState("");
  const [error, setError] = useState<string | null>(null);
  const [loading, setLoading] = useState(false);

  async function onSubmit(event: FormEvent) {
    event.preventDefault();
    setLoading(true);
    setError(null);
    const response = await fetch("/api/auth/login", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ email, password }),
    });
    setLoading(false);
    if (!response.ok) {
      const body = await response.json().catch(() => ({}));
      setError(typeof body.detail === "string" ? body.detail : "Login failed");
      return;
    }
    router.push("/");
    router.refresh();
  }

  return (
    <div className="mx-auto flex min-h-[70vh] max-w-md flex-col justify-center px-4">
      <h1 className="font-display text-3xl font-semibold text-white">Sign in</h1>
      <p className="mt-2 text-sm text-[var(--muted)]">
        Server-side authentication. Demo password is configured only on the API host — never via{" "}
        <code className="text-xs">NEXT_PUBLIC_*</code> variables.
      </p>
      <form onSubmit={onSubmit} className="mt-8 space-y-4 rounded-xl border border-surface-border bg-surface/80 p-6 shadow-panel">
        <label className="block text-sm">
          <span className="text-[var(--muted)]">Email</span>
          <input
            className="mt-1 w-full rounded-md border border-surface-border bg-navy-900 px-3 py-2 text-white"
            value={email}
            onChange={(e) => setEmail(e.target.value)}
            autoComplete="username"
            required
          />
        </label>
        <label className="block text-sm">
          <span className="text-[var(--muted)]">Password</span>
          <input
            type="password"
            className="mt-1 w-full rounded-md border border-surface-border bg-navy-900 px-3 py-2 text-white"
            value={password}
            onChange={(e) => setPassword(e.target.value)}
            autoComplete="current-password"
            required
          />
        </label>
        {error ? <p className="text-sm text-critical">{error}</p> : null}
        <button
          type="submit"
          disabled={loading}
          className="w-full rounded-md bg-accent px-4 py-2 font-medium text-white hover:bg-accent/90 disabled:opacity-60"
        >
          {loading ? "Signing in…" : "Sign in"}
        </button>
      </form>
      <p className="mt-4 text-xs text-[var(--muted)]">
        Lab personas: ciso@ / soc@ / risk@ / compliance@ eurotrans.example — password from server{" "}
        <code>DEMO_ADMIN_PASSWORD</code>.
      </p>
    </div>
  );
}
