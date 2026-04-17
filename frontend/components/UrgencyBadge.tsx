import { UrgencyLevel } from "@/lib/types";

const STYLE_BY_URGENCY: Record<UrgencyLevel, string> = {
  Low: "bg-low/15 text-low border-low/40",
  Medium: "bg-medium/15 text-yellow-700 border-medium/40",
  High: "bg-high/15 text-orange-700 border-high/40",
  Critical: "bg-critical/15 text-critical border-critical/40",
};

export function UrgencyBadge({ urgency }: { urgency: UrgencyLevel }) {
  return <span className={`rounded-full border px-3 py-1 text-xs font-semibold ${STYLE_BY_URGENCY[urgency]}`}>{urgency}</span>;
}
