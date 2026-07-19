// lib/api.ts
import axios from "axios";

const BASE_URL = "http://localhost:8000/";

export const api = axios.create({
  baseURL: BASE_URL,
  headers: { "Content-Type": "application/json" },
});



api.interceptors.request.use((config =>{
  const token = getToken();
  if (token){
    config.headers.Authorization = `Bearer ${token}`;
  }
  return config;

}
));

// ─────────────────────────────────────────
// Query API — streaming
// ─────────────────────────────────────────
export async function askQuestion(
  question: string,
  top_k: number = 6,
  onToken: (token: string) => void,
  onCitations: (citations: Citation[]) => void
) {
  const token = getToken();
  const response = await fetch(`${BASE_URL}ask_question`, {
    method: "POST",
    headers: { "Content-Type": "application/json",
                "Authorization" : `Bearer ${token}`
    },
    body: JSON.stringify({ question, top_k }),
  });

  const reader = response.body?.getReader();
  const decoder = new TextDecoder();

  if (!reader) return;

  while (true) {
    const { done, value } = await reader.read();
    if (done) break;

    const chunk = decoder.decode(value);
    const lines = chunk.split("\n").filter((l) => l.startsWith("data:"));

    for (const line of lines) {
      try {
        const json = JSON.parse(line.replace("data:", "").trim());
        if (json.token) onToken(json.token);
        if (json.done)  onCitations(json.citations);
      } catch {}
    }
  }
}

// ─────────────────────────────────────────
// Upload API
// ─────────────────────────────────────────
export async function uploadFile(file: File) {
  const formData = new FormData();
  formData.append("file", file);
  const response = await api.post("/upload", formData, {
    headers: { "Content-Type": "multipart/form-data" },
  });
  return response.data;
}

export async function getIngestStatus(jobId: string) {
  const response = await api.get(`/job-status/${jobId}`);
  return response.data;
}

// ─────────────────────────────────────────
// Documents API
// ─────────────────────────────────────────
export async function getDocuments(page: number = 1, pageSize: number = 10) {
  const response = await api.get(`/documents?page=${page}&page_size=${pageSize}`);
  return response.data;
}

// ─────────────────────────────────────────
// Feedback API
// ─────────────────────────────────────────
export async function submitFeedback(
  queryId: string,
  question: string,
  answer: string,
  rating: number,
  comment: string
) {
  const response = await api.patch("/feed-back", {
    query_id: queryId, question, answer, rating, comment,
  });
  return response.data;
}

// ─────────────────────────────────────────
// Audit Logs API
// ─────────────────────────────────────────
export async function getAuditLogs(page: number = 1, pageSize: number = 10) {
  const response = await api.get(`/audit-logs?page=${page}&page_size=${pageSize}`);
  return response.data;
}

// ─────────────────────────────────────────
//  getting Documents from DB API
// ─────────────────────────────────────────

export async function getDocumentsList() {

  const response = await api.get("/documentlist");

  return response.data
  
}


// ─────────────────────────────────────────
// Auth API
// ─────────────────────────────────────────
export interface LoginRequest {
  emailId: string;
  password: string;
}

export interface LoginResponse {
  access_token: string;
  token_type: string;
}

export async function loginUser(credentials: LoginRequest): Promise<LoginResponse> {
  const response = await api.post("/login", credentials);
  return response.data;
}

//________________________________________________
// role based access
//________________________________________________

export function getUserRole() : string | null {

  const token = getToken();
  if(!token) return null;
  const payload = JSON.parse(atob(token.split(".")[1]));
  return payload.role;

}



// Helper functions — store and retrieve token
export function saveToken(token: string): void{
  localStorage.setItem("access_token",token);
  document.cookie = `access_token=${token}; path=/; max-age=3600`;
}

export function getToken(): String | null{
  if (typeof window === "undefined") return null; 
  return localStorage.getItem("access_token");
}

export function removeToken(): void{
  localStorage.removeItem("access_token");
  document.cookie = "access_token; path/; max-age=0";
}

export async function registerpage(data : {name : string, emailId: string, password : string, role : string}) {

  const response = await api.post("/register", data);
  return response.data
  
}







// ─────────────────────────────────────────
// Types
// ─────────────────────────────────────────
export interface Citation {
  chunk_number: number;
  source: string;
  page: number | string;
}

export interface Message {
  id: string;
  role: "user" | "assistant";
  content: string;
  citations?: Citation[];
}

