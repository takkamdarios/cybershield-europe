const API_BASE = process.env.NEXT_PUBLIC_API_BASE_URL ?? "http://127.0.0.1:8000";

export type Asset = {
  asset_id: string;
  name: string;
  asset_type: string;
  environment: string;
  owner: string;
  ip_or_service_id?: string | null;
  status: string;
  criticality: string;
  simulated: boolean;
};

export type Risk = {
  risk_id: string;
  asset_id: string;
  title: string;
  likelihood: number;
  impact: number;
  inherent_score: number;
  residual_score: number;
  owner: string;
  treatment: string;
  status: string;
  due_date?: string | null;
  simulated: boolean;
};

export type SecurityAlert = {
  alert_id: string;
  title: string;
  severity: string;
  status: string;
  asset_id?: string | null;
  assignee?: string | null;
  observation_kind: string;
  false_positive: boolean;
  simulated: boolean;
};

export type Incident = {
  incident_id: string;
  title: string;
  description: string;
  status: string;
  severity: string;
  owner?: string | null;
  affected_asset_ids: string[];
  impact?: string | null;
  awareness_time: string;
  simulated: boolean;
};

export type GovernanceAssessment = {
  assessment_id: string;
  framework: string;
  title: string;
  status: string;
  human_review_required: boolean;
  transmitted: boolean;
  deadlines: {
    early_warning_deadline?: string | null;
    notification_deadline?: string | null;
    final_report_deadline?: string | null;
    notes: string;
  };
  simulated: boolean;
};

export type NetworkEvent = {
  event_id: string;
  utc_timestamp: string;
  source: string;
  destination: string;
  protocol: string;
  event_type: string;
  severity: string;
  observation_kind: string;
  simulated: boolean;
};

export type CisoMetrics = {
  organization_id: string;
  asset_count: number;
  critical_risks: number;
  overdue_treatments: number;
  open_investigations: number;
  open_incidents: number;
  alerts_by_severity: Record<string, number>;
  source: string;
  simulated: boolean;
};

async function loginDemo(): Promise<string | null> {
  try {
    const response = await fetch(`${API_BASE}/api/v1/auth/login`, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({
        email: "ciso@eurotrans.example",
        password: process.env.NEXT_PUBLIC_DEMO_PASSWORD ?? "change-me-local-only",
      }),
      cache: "no-store",
    });
    if (!response.ok) return null;
    const body = (await response.json()) as { access_token: string };
    return body.access_token;
  } catch {
    return null;
  }
}

export async function fetchWithAuth<T>(path: string): Promise<{ data: T | null; error: string | null }> {
  const token = await loginDemo();
  if (!token) {
    return { data: null, error: "API unavailable or demo login failed. Start the backend." };
  }
  try {
    const response = await fetch(`${API_BASE}${path}`, {
      headers: { Authorization: `Bearer ${token}` },
      cache: "no-store",
    });
    if (!response.ok) {
      return { data: null, error: `API error ${response.status}` };
    }
    return { data: (await response.json()) as T, error: null };
  } catch {
    return { data: null, error: "Network error reaching API" };
  }
}
