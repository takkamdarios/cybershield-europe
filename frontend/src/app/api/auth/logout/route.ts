import { NextResponse } from "next/server";
import { AUTH_COOKIE } from "@/lib/server-api";

export async function POST() {
  const out = NextResponse.json({ ok: true });
  out.cookies.set(AUTH_COOKIE, "", { httpOnly: true, path: "/", maxAge: 0 });
  return out;
}
