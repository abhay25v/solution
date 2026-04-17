import type { Metadata } from "next";
import Link from "next/link";
import type { ReactNode } from "react";

import "./globals.css";

export const metadata: Metadata = {
  title: "ResQ AI",
  description: "AI-powered disaster and social need response dashboard",
};

export default function RootLayout({ children }: { children: ReactNode }) {
  return (
    <html lang="en">
      <body>
        <div className="mx-auto flex min-h-screen w-full max-w-6xl flex-col px-4 py-6 sm:px-6 lg:px-8">
          <header className="panel reveal mb-6 flex items-center justify-between px-5 py-4">
            <div>
              <h1 className="text-xl font-bold tracking-tight">ResQ AI</h1>
              <p className="text-sm text-slate-600">Disaster response intelligence for field teams</p>
            </div>
            <nav className="flex items-center gap-2 text-sm font-semibold">
              <Link className="rounded-lg px-3 py-2 text-slate-700 hover:bg-slate-100" href="/">
                Upload
              </Link>
              <Link className="rounded-lg px-3 py-2 text-slate-700 hover:bg-slate-100" href="/dashboard">
                Dashboard
              </Link>
            </nav>
          </header>
          <main className="pb-8">{children}</main>
        </div>
      </body>
    </html>
  );
}
