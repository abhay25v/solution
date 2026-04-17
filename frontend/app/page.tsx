"use client";

import Image from "next/image";
import { useMemo, useState } from "react";
import type { ChangeEvent, FormEvent } from "react";

import { uploadReport } from "@/lib/api";
import { Report } from "@/lib/types";

import { UrgencyBadge } from "@/components/UrgencyBadge";

export default function UploadPage() {
  const [file, setFile] = useState<File | null>(null);
  const [previewUrl, setPreviewUrl] = useState<string>("");
  const [isSubmitting, setIsSubmitting] = useState(false);
  const [error, setError] = useState<string>("");
  const [result, setResult] = useState<Report | null>(null);

  const acceptedTypes = useMemo(() => ["image/jpeg", "image/png", "image/webp"], []);

  const onFileChange = (selected: File | null) => {
    setError("");
    setResult(null);

    if (!selected) {
      setFile(null);
      setPreviewUrl("");
      return;
    }

    if (!acceptedTypes.includes(selected.type)) {
      setError("Please upload a JPG, PNG, or WEBP image.");
      setFile(null);
      setPreviewUrl("");
      return;
    }

    setFile(selected);
    setPreviewUrl(URL.createObjectURL(selected));
  };

  const onSubmit = async (event: FormEvent<HTMLFormElement>) => {
    event.preventDefault();
    if (!file) {
      setError("Select an image before submitting.");
      return;
    }

    setError("");
    setIsSubmitting(true);
    setResult(null);

    try {
      const uploaded = await uploadReport(file);
      setResult(uploaded);
    } catch (err: any) {
      const message = err?.response?.data?.error || "Upload failed. Please try again.";
      setError(message);
    } finally {
      setIsSubmitting(false);
    }
  };

  return (
    <section className="grid gap-6 md:grid-cols-2">
      <form onSubmit={onSubmit} className="panel reveal space-y-4 p-5">
        <h2 className="text-lg font-semibold">Upload Field Report</h2>
        <label
          htmlFor="image-upload"
          className="flex min-h-52 cursor-pointer flex-col items-center justify-center rounded-xl border-2 border-dashed border-slate-300 bg-slate-50/70 p-4 text-center text-sm text-slate-600 transition hover:border-sky-400 hover:bg-sky-50"
        >
          <span className="font-semibold text-slate-700">Drag and drop or click to upload</span>
          <span>Supports JPG, PNG, WEBP</span>
          <input
            id="image-upload"
            type="file"
            accept="image/jpeg,image/png,image/webp"
            className="hidden"
            onChange={(e: ChangeEvent<HTMLInputElement>) => onFileChange(e.target.files?.[0] ?? null)}
          />
        </label>

        <button
          type="submit"
          disabled={isSubmitting || !file}
          className="w-full rounded-xl bg-sky-600 px-4 py-3 text-sm font-semibold text-white transition hover:bg-sky-700 disabled:cursor-not-allowed disabled:bg-slate-400"
        >
          {isSubmitting ? "Analyzing with Gemini..." : "Submit Report"}
        </button>

        {error ? <p className="text-sm font-medium text-red-600">{error}</p> : null}
      </form>

      <div className="space-y-4">
        <div className="panel reveal p-4">
          <h3 className="mb-3 text-base font-semibold">Image Preview</h3>
          {previewUrl ? (
            <Image src={previewUrl} alt="Upload preview" width={560} height={360} className="h-auto w-full rounded-lg object-contain" unoptimized />
          ) : (
            <div className="flex h-52 items-center justify-center rounded-lg bg-slate-100 text-sm text-slate-500">No image selected yet.</div>
          )}
        </div>

        <div className="panel reveal p-4">
          <h3 className="mb-3 text-base font-semibold">Extracted Result</h3>
          {result ? (
            <div className="space-y-2 text-sm text-slate-700">
              <p>
                <span className="font-semibold">Text:</span> {result.extracted_text}
              </p>
              <p>
                <span className="font-semibold">Category:</span> {result.category}
              </p>
              <div className="flex items-center gap-2">
                <span className="font-semibold">Urgency:</span>
                <UrgencyBadge urgency={result.urgency_level} />
              </div>
            </div>
          ) : (
            <p className="text-sm text-slate-500">Submit a report to see extracted data.</p>
          )}
        </div>
      </div>
    </section>
  );
}
