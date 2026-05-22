// src/lib/api.ts
import axios from "axios";

const API_BASE_URL = import.meta.env.VITE_BACKEND_URL || "http://127.0.0.1:8000";

export const api = axios.create({
  baseURL: API_BASE_URL,
  headers: {
    "Content-Type": "application/json",
  },
});

// ---- API Endpoints ----

// 1️⃣ Health Check
export const checkHealth = async () => {
  const res = await api.get("/api/screening/health");
  return res.data;
};

// 2️⃣ Upload Audio File
export const uploadAudioFile = async (file: File, userId: string) => {
  const formData = new FormData();
  formData.append("file", file);
  formData.append("user_id", userId);

  const res = await api.post("/api/screening/upload", formData, {
    headers: { "Content-Type": "multipart/form-data" },
  });
  return res.data;
};

// 3️⃣ Analyze Uploaded File
export const analyzeAudio = async (fileId: string, userId: string) => {
  const res = await api.post(`/api/screening/analyze/${fileId}`, { user_id: userId });
  return res.data;
};

// 4️⃣ Fetch Uploaded Files
export const getUploadedFiles = async (userId?: string) => {
  const res = await api.get("/api/screening/files", {
    params: { user_id: userId },
  });
  return res.data;
};

// 5️⃣ Delete File
export const deleteFile = async (fileId: string, userId?: string) => {
  const res = await api.delete(`/api/screening/files/${fileId}`, {
    params: { user_id: userId },
  });
  return res.data;
};
