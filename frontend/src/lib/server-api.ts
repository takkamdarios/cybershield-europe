import { cookies } from "next/headers";

const API_BASE = process.env.API_BASE_URL ?? process.env.NEXT_PUBLIC_API_BASE_URL ?? "http://127.0.0.1:8000";
export const AUTH_COOKIE = "cs_access_token";

export async function getAccessToken(): Promise<string | null> {
  const jar = await cookies();
  return jar.get(AUTH_COOKIE)?.value ?? null;
}

export async function fetchBackend<T>(path: string, init?: RequestInit): Promise<{ data: T | null; error: string | null; status: number }> {
  const token = await getAccessToken();
  if (!token) {
    return { data: null, error: "Not authenticated", status: 401 };
  }
  try {
    const response = await fetch(`${API_BASE}${path}`, {
      ...init,
      headers: {
        "Content-Type": "application/json",
        Authorization: `Bearer ${token}`,
        ...(init?.headers ?? {}),
      },
      cache: "no-store",
    });
    if (!response.ok) {
      const text = await response.text();
      return { data: null, error: text || `API error ${response.status}`, status: response.status };
    }
    if (response.status === 204) {
      return { data: null, error: null, status: 204 };
    }
    return { data: (await response.json()) as T, error: null, status: response.status };
  } catch {
    return { data: null, error: "Network error reaching API", status: 0 };
  }
}

export { API_BASE };
