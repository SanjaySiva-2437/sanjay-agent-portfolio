import { afterEach, describe, expect, it, vi } from "vitest";

import { apiBaseUrl, checkHealth } from "../lib/api";

afterEach(() => vi.unstubAllGlobals());

describe("apiBaseUrl", () => {
  it("removes trailing slashes", () => {
    expect(apiBaseUrl("https://api.example/", "production")).toBe("https://api.example");
  });

  it("falls back to localhost in development only", () => {
    expect(apiBaseUrl("", "development")).toBe("http://localhost:8000");
    expect(apiBaseUrl("", "production")).toBeNull();
  });
});

describe("checkHealth", () => {
  const respondWith = (response: Response) =>
    vi.stubGlobal("fetch", vi.fn().mockResolvedValue(response));

  it("is true when the API says ok", async () => {
    respondWith(Response.json({ status: "ok" }));
    expect(await checkHealth("https://api.example")).toBe(true);
    expect(fetch).toHaveBeenCalledWith("https://api.example/health", expect.anything());
  });

  it("is false for errors and unexpected replies", async () => {
    respondWith(Response.json({ status: "ok" }, { status: 503 }));
    expect(await checkHealth("https://api.example")).toBe(false);
    respondWith(new Response("<html>"));
    expect(await checkHealth("https://api.example")).toBe(false);
    respondWith(Response.json(null));
    expect(await checkHealth("https://api.example")).toBe(false);
  });

  it("is false when the API cannot be reached or has no address", async () => {
    vi.stubGlobal("fetch", vi.fn().mockRejectedValue(new TypeError("failed")));
    expect(await checkHealth("https://api.example")).toBe(false);
    expect(await checkHealth(null)).toBe(false);
  });
});
