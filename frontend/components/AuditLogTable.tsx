// components/AuditLogTable.tsx
"use client";
import { useState, useEffect } from "react";
import { getAuditLogs, getToken } from "@/lib/api";
import { useRouter } from "next/navigation";

export default function AuditLogTable() {
  const [logs, setLogs]       = useState<any[]>([]);
  const [page, setPage]       = useState(1);
  const [total, setTotal]     = useState(0);
  const [loading, setLoading] = useState(true);

  const router = useRouter();

  useEffect(() => {
    if(!getToken){
      router.push("/loginpage");
    }
  }, []);



  useEffect(() => {
    loadLogs();
  }, [page]);

  async function loadLogs() {
    setLoading(true);
    const result = await getAuditLogs(page);
    setLogs(result.logs);
    setTotal(result.total_pages);
    setLoading(false);
  }

  return (
    <div className="p-6">
      <h2 className="text-lg font-semibold text-gray-800 mb-4">
        Audit Logs
        <span className="ml-2 text-sm font-normal text-gray-400">
          (total queries logged)
        </span>
      </h2>

      {loading ? (
        <p className="text-sm text-gray-400">Loading...</p>
      ) : logs.length === 0 ? (
        <p className="text-sm text-gray-400">No logs yet.</p>
      ) : (
        <div className="overflow-x-auto rounded-xl border border-gray-200">
          <table className="w-full text-sm">
            <thead className="bg-gray-50 text-gray-500 text-xs uppercase">
              <tr>
                <th className="px-4 py-3 text-left">Question</th>
                <th className="px-4 py-3 text-left">Answer Preview</th>
                <th className="px-4 py-3 text-left">User</th>
                <th className="px-4 py-3 text-left">Time</th>
              </tr>
            </thead>
            <tbody className="divide-y divide-gray-100">
              {logs.map((log, i) => (
                <tr key={i} className="hover:bg-gray-50 transition">
                  <td className="px-4 py-3 max-w-xs truncate font-medium text-gray-700">
                    {log.question}
                  </td>
                  <td className="px-4 py-3 max-w-sm truncate text-gray-500">
                    {log.answer}
                  </td>
                  <td className="px-4 py-3 text-gray-500">
                    {log.user || "anonymous"}
                  </td>
                  <td className="px-4 py-3 text-gray-400 whitespace-nowrap">
                    {new Date(log.timestamp).toLocaleString()}
                  </td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      )}

      {/* Pagination */}
      <div className="flex gap-2 mt-4 justify-end">
        <button
          onClick={() => setPage((p) => Math.max(1, p - 1))}
          disabled={page === 1}
          className="px-3 py-1 text-sm border rounded-lg disabled:opacity-40 hover:bg-gray-50"
        >
          Previous
        </button>
        <span className="px-3 py-1 text-sm text-gray-500">
          Page {page} of {total}
        </span>
        <button
          onClick={() => setPage((p) => Math.min(total, p + 1))}
          disabled={page === total}
          className="px-3 py-1 text-sm border rounded-lg disabled:opacity-40 hover:bg-gray-50"
        >
          Next
        </button>
      </div>
    </div>
  );
}
