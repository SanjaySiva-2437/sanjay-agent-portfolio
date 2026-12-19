"use client";

import { useEffect, useState } from "react";

import { apiBaseUrl, checkHealth } from "@/lib/api";

type Status = "checking" | "online" | "offline";

const STATUS: Record<Status, { label: string; dot: string }> = {
  checking: { label: "Waking the agents' server", dot: "bg-amber-500 motion-safe:animate-pulse" },
  online: { label: "Agents' server is online", dot: "bg-emerald-600" },
  offline: { label: "Agents' server is offline", dot: "bg-neutral-400" },
};

export function ApiStatus() {
  const [status, setStatus] = useState<Status>("checking");

  useEffect(() => {
    let active = true;
    void checkHealth(apiBaseUrl()).then((ok) => {
      if (active) setStatus(ok ? "online" : "offline");
    });
    return () => {
      active = false;
    };
  }, []);

  const { label, dot } = STATUS[status];
  return (
    <p role="status" className="mt-16 flex items-center gap-2 text-sm text-muted">
      <span aria-hidden className={`size-2 rounded-full ${dot}`} />
      {label}
    </p>
  );
}
