"use client";

import { useEffect, useState } from "react";

import { MapView } from "@/components/MapView";
import { ReportCard } from "@/components/ReportCard";
import { fetchReports } from "@/lib/api";
import { Report } from "@/lib/types";

export default function DashboardPage() {
  const [reports, setReports] = useState<Report[]>([]);
  const [isLoading, setIsLoading] = useState(true);
  const [error, setError] = useState("");

  useEffect(() => {
    const load = async () => {
      try {
        setIsLoading(true);
        setError("");
        const data = await fetchReports();
        setReports(data);
      } catch (err: any) {
        const message = err?.response?.data?.error || "Failed to load reports.";
        setError(message);
      } finally {
        setIsLoading(false);
      }
    };

    load();
  }, []);

  return (
    <section className="space-y-6">
      <div>
        <h2 className="text-2xl font-bold tracking-tight text-slate-800">Incident Dashboard</h2>
        <p className="text-sm text-slate-600">Live summary of extracted relief needs and urgency across reports.</p>
      </div>

      {isLoading ? <div className="panel p-4 text-sm text-slate-600">Loading reports...</div> : null}
      {error ? <div className="panel p-4 text-sm font-medium text-red-700">{error}</div> : null}

      {!isLoading && !error ? (
        <>
          <MapView reports={reports} />

          <div className="grid gap-4 md:grid-cols-2 lg:grid-cols-3">
            {reports.length ? (
              reports.map((report) => <ReportCard key={report.id} report={report} />)
            ) : (
              <div className="panel p-4 text-sm text-slate-600">No reports found.</div>
            )}
          </div>
        </>
      ) : null}
    </section>
  );
}
