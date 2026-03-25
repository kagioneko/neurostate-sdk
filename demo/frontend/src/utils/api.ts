import type { ApiResponse, AnalyzeData } from "../types/neurostate";

const BASE_URL = "http://localhost:8000";

export async function analyzeText(
  text: string,
  sessionId: string | null,
  signal?: AbortSignal,
): Promise<ApiResponse<AnalyzeData>> {
  const res = await fetch(`${BASE_URL}/api/analyze`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ text, session_id: sessionId }),
    signal,
  });

  if (!res.ok) {
    const body = await res.json().catch(() => ({}));
    return { success: false, error: body.error ?? `HTTP ${res.status}` };
  }

  return res.json();
}

export async function resetState(
  sessionId: string,
): Promise<ApiResponse<{ session_id: string; neuro_state: AnalyzeData["neuro_state"] }>> {
  const res = await fetch(`${BASE_URL}/api/reset`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ session_id: sessionId }),
  });

  if (!res.ok) {
    const body = await res.json().catch(() => ({}));
    return { success: false, error: body.error ?? `HTTP ${res.status}` };
  }

  return res.json();
}
