// components/FileUploader.tsx
"use client";
import { useState, useCallback, useEffect } from "react";
import { uploadFile, getIngestStatus, getToken } from "@/lib/api";
import { useRouter } from "next/navigation";

export default function FileUploader() {
  const [status, setStatus]     = useState<"idle"|"uploading"|"processing"|"done"|"failed">("idle");
  const [filename, setFilename] = useState("");
  const [jobId, setJobId]       = useState("");
  const [dragging, setDragging] = useState(false);
  
  const router = useRouter();

  useEffect(() => {
    if(!getToken()){
      router.push("/loginpage");
    }
  }, []);

  async function handleUpload(file: File) {
    if (!file.name.endsWith(".pdf") && !file.name.endsWith(".txt")) {
      alert("Only PDF and TXT files allowed");
      return;
    }

    setFilename(file.name);
    setStatus("uploading");

    try {
      const result = await uploadFile(file);
      setJobId(result.job_id);
      setStatus("processing");

      // poll status every 3 seconds
      const interval = setInterval(async () => {
        const statusResult = await getIngestStatus(result.job_id);
        if (statusResult.status === "done") {
          setStatus("done");
          clearInterval(interval);
        } else if (statusResult.status?.startsWith("failed")) {
          setStatus("failed");
          clearInterval(interval);
        }
      }, 3000);

    } catch (error) {
      setStatus("failed");
    }
  }

  const onDrop = useCallback((e: React.DragEvent) => {
    e.preventDefault();
    setDragging(false);
    const file = e.dataTransfer.files[0];
    if (file) handleUpload(file);
  }, []);

  return (
    <div className="max-w-xl mx-auto p-6">
      <h2 className="text-lg font-semibold text-gray-800 mb-4">Upload Document</h2>

      {/* Drop zone */}
      <div
        onDrop={onDrop}
        onDragOver={(e) => { e.preventDefault(); setDragging(true); }}
        onDragLeave={() => setDragging(false)}
        className={`border-2 border-dashed rounded-2xl p-10 text-center transition cursor-pointer ${
          dragging ? "border-blue-500 bg-blue-50" : "border-gray-300 hover:border-blue-400"
        }`}
        onClick={() => document.getElementById("file-input")?.click()}
      >
        <p className="text-3xl mb-2">📄</p>
        <p className="text-sm font-medium text-gray-600">
          Drag and drop your PDF or TXT file here
        </p>
        <p className="text-xs text-gray-400 mt-1">or click to browse</p>
        <input
          id="file-input"
          type="file"
          accept=".pdf,.txt"
          className="hidden"
          onChange={(e) => e.target.files?.[0] && handleUpload(e.target.files[0])}
        />
      </div>

      {/* Status */}
      {status !== "idle" && (
        <div className={`mt-4 rounded-xl px-4 py-3 text-sm font-medium ${
          status === "done"       ? "bg-green-50 text-green-700 border border-green-200" :
          status === "failed"     ? "bg-red-50 text-red-700 border border-red-200" :
          status === "processing" ? "bg-yellow-50 text-yellow-700 border border-yellow-200" :
                                    "bg-blue-50 text-blue-700 border border-blue-200"
        }`}>
          {status === "uploading"  && `⬆️ Uploading ${filename}...`}
          {status === "processing" && `⚙️ Processing ${filename}... (this may take a minute)`}
          {status === "done"       && `✅ ${filename} ingested successfully! You can now ask questions.`}
          {status === "failed"     && `❌ Failed to process ${filename}. Please try again.`}
        </div>
      )}
    </div>
  );
}