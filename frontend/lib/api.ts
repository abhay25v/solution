import axios from "axios";

import { Report } from "./types";

const API_BASE = (process.env.NEXT_PUBLIC_BACKEND_URL || "http://localhost:8000").replace(/\/$/, "");

const apiClient = axios.create({
  baseURL: `${API_BASE}/api`,
  timeout: 30000,
});

export async function uploadReport(imageFile: File): Promise<Report> {
  const formData = new FormData();
  formData.append("image", imageFile);

  const response = await apiClient.post<Report>("/upload-report/", formData, {
    headers: { "Content-Type": "multipart/form-data" },
  });

  return response.data;
}

export async function fetchReports(): Promise<Report[]> {
  const response = await apiClient.get<{ reports: Report[] }>("/reports/");
  return response.data.reports;
}
