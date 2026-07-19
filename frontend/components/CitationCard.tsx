// components/CitationCard.tsx
import { Citation } from "@/lib/api";

export default function CitationCard({ citations }: { citations: Citation[] }) {
  if (!citations || citations.length === 0) return null;

  return (
    <div className="mt-3 border-t pt-3">
      <p className="text-xs font-semibold text-gray-500 mb-2">SOURCES</p>
      <div className="flex flex-col gap-2">
        {citations.map((cite, i) => (
          <div
            key={i}
            className="flex items-center gap-2 bg-blue-50 border border-blue-100 rounded-lg px-3 py-2"
          >
            <span className="text-xs font-bold text-blue-700 bg-blue-100 rounded px-2 py-0.5">
              [{cite.chunk_number}]
            </span>
            <div className="text-xs text-blue-800">
              <span className="font-medium">{cite.source}</span>
              <span className="text-blue-500 ml-2">Page {cite.page}</span>
            </div>
          </div>
        ))}
      </div>
    </div>
  );
}