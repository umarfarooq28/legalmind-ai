
"use client";
import Link from "next/link";

import {getUserRole} from "@/lib/api"
export default function Home() {

  const role = getUserRole();
  return (
    <div className="min-h-screen bg-gray-50 flex flex-col items-center justify-center gap-6">
      <h1 className="text-3xl font-bold text-gray-800">⚖️ LegalMind AI</h1>
      <p className="text-gray-500">AI-powered legal document intelligence platform</p>
      <div className="flex gap-4">
        <Link href="/chat"
          className="bg-blue-600 text-white px-6 py-3 rounded-xl text-sm font-medium hover:bg-blue-700 transition">
          Start Chat
        </Link>
        <Link href="/upload"
          className="border border-gray-200 bg-white text-gray-700 px-6 py-3 rounded-xl text-sm font-medium hover:bg-gray-50 transition">
          Upload Documents
        </Link>
        { role === "admin" && (<Link href="/admin"
          className="border border-gray-200 bg-white text-gray-700 px-6 py-3 rounded-xl text-sm font-medium hover:bg-gray-50 transition">
          Admin Panel
        </Link>)}
        <Link href="/documents"
           className="border border-gray-200 bg-white text-gray-700 px-6 py-3 rounded-xl text-sm font-medium hover:bg-gray-50 transition">
            List Documents
        </Link>
      </div>
    </div>
  );
}