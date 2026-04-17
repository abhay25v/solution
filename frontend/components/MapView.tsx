"use client";

import { GoogleMap, Marker, useJsApiLoader } from "@react-google-maps/api";

import { Report, UrgencyLevel } from "@/lib/types";

const mapContainerStyle = {
  width: "100%",
  height: "420px",
};

const center = {
  lat: 14.5995,
  lng: 120.9842,
};

const markerColor: Record<UrgencyLevel, string> = {
  Low: "https://maps.google.com/mapfiles/ms/icons/green-dot.png",
  Medium: "https://maps.google.com/mapfiles/ms/icons/yellow-dot.png",
  High: "https://maps.google.com/mapfiles/ms/icons/orange-dot.png",
  Critical: "https://maps.google.com/mapfiles/ms/icons/red-dot.png",
};

export function MapView({ reports }: { reports: Report[] }) {
  const apiKey = process.env.NEXT_PUBLIC_GOOGLE_MAPS_API_KEY || "";
  const { isLoaded, loadError } = useJsApiLoader({
    id: "resq-ai-map",
    googleMapsApiKey: apiKey,
  });

  if (!apiKey) {
    return <div className="panel p-4 text-sm text-red-700">Missing NEXT_PUBLIC_GOOGLE_MAPS_API_KEY in frontend environment.</div>;
  }

  if (loadError) {
    return <div className="panel p-4 text-sm text-red-700">Failed to load Google Maps API.</div>;
  }

  if (!isLoaded) {
    return <div className="panel p-4 text-sm text-slate-600">Loading map...</div>;
  }

  return (
    <div className="panel overflow-hidden p-2 reveal">
      <GoogleMap mapContainerStyle={mapContainerStyle} center={center} zoom={9}>
        {reports.map((report) => (
          <Marker
            key={report.id}
            position={{ lat: report.latitude, lng: report.longitude }}
            title={`${report.category} - ${report.urgency_level}`}
            icon={{
              url: markerColor[report.urgency_level],
            }}
          />
        ))}
      </GoogleMap>
    </div>
  );
}
