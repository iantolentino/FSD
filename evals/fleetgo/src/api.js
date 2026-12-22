const BASE = "https://api.fleetgo.example";

export async function api(path, token, options = {}) {
  const response = await fetch(BASE + path, {
    ...options,
    headers: { authorization: `Bearer ${token}`, "content-type": "application/json" },
    signal: AbortSignal.timeout(10_000),
  });
  if (!response.ok) throw new Error(`Server answered ${response.status}`);
  return response.json();
}
