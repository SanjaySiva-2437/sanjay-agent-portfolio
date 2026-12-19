const DEV_API_URL = "http://localhost:8000";

// Render's free tier can take about a minute to wake up, so wait longer than that.
const HEALTH_TIMEOUT_MS = 90_000;

/** The API's address without a trailing slash, or null if production has none set. */
export function apiBaseUrl(
  url = process.env.NEXT_PUBLIC_API_URL,
  nodeEnv = process.env.NODE_ENV,
): string | null {
  const value = url?.trim().replace(/\/+$/, "");
  if (value) return value;
  return nodeEnv === "production" ? null : DEV_API_URL;
}

/** True only if the API answers properly. Never throws. */
export async function checkHealth(
  baseUrl: string | null,
  signal: AbortSignal = AbortSignal.timeout(HEALTH_TIMEOUT_MS),
): Promise<boolean> {
  if (!baseUrl) return false;
  try {
    const response = await fetch(`${baseUrl}/health`, { signal, cache: "no-store" });
    if (!response.ok) return false;
    const body = (await response.json()) as { status?: unknown } | null;
    return body?.status === "ok";
  } catch {
    return false;
  }
}
