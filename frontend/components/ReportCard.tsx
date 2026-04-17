import { Report } from "@/lib/types";

import { UrgencyBadge } from "./UrgencyBadge";

export function ReportCard({ report }: { report: Report }) {
  return (
    <article className="panel reveal space-y-3 p-4">
      <div className="flex items-start justify-between gap-3">
        <div>
          <p className="text-xs uppercase tracking-wide text-slate-500">{new Date(report.created_at).toLocaleString()}</p>
          <h3 className="text-base font-semibold text-slate-800">{report.category}</h3>
        </div>
        <UrgencyBadge urgency={report.urgency_level} />
      </div>
      <p className="text-sm text-slate-700">{report.extracted_text}</p>
      <p className="text-xs text-slate-500">
        Lat: {report.latitude}, Lng: {report.longitude}
      </p>
    </article>
  );
}
