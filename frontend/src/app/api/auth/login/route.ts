import { NextResponse } from "next/server";
import { AUTH_COOKIE, API_BASE } from "@/lib/server-api";

export async function POST(request: Request) {
  const body = await request.json();
  const response = await fetch(`${API_BASE}/api/v1/auth/login`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(body),
  });
  const payload = await response.json().catch(() => ({}));
  if (!response.ok) {
    return NextResponse.json({ detail: payload.detail ?? "Login failed" }, { status: response.status });
  }

  const out = NextResponse.json({
    role: payload.role,
    organization_id: payload.organization_id,
    email: body.email,
  });
  out.cookies.set(AUTH_COOKIE, payload.access_token, {
    httpOnly: true,
    sameSite: "lax",
    secure: process.env.NODE_ENV === "production",
    path: "/",
    maxAge: 60 * 60,
  });
  return out;
}
