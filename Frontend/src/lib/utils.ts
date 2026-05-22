import { type ClassValue, clsx } from "clsx"
import { twMerge } from "tailwind-merge"
import axios from "axios"

/* ---------------------------------------------------
   🔹 Tailwind Utility Function (Keep Existing)
--------------------------------------------------- */
export function cn(...inputs: ClassValue[]) {
  return twMerge(clsx(inputs))
}

/* ---------------------------------------------------
   🔹 Backend API Integration (New)
--------------------------------------------------- */
const API_BASE_URL = import.meta.env.VITE_API_URL || "http://127.0.0.1:8000"

const api = axios.create({
  baseURL: API_BASE_URL,
  headers: {
    "Content-Type": "application/json",
  },
})

export const uploadAudio = async (file: File, userId: string) => {
  const formData = new FormData()
  formData.append("file", file)
  formData.append("user_id", userId)
  return await api.post("/api/screening/upload", formData, {
    headers: { "Content-Type": "multipart/form-data" },
  })
}

export const analyzeAudio = async (fileId: string, userId: string) => {
  return await api.post(`/api/screening/analyze/${fileId}`, { user_id: userId })
}

export const getFiles = async () => {
  return await api.get("/api/screening/files")
}

export const deleteFile = async (fileId: string) => {
  return await api.delete(`/api/screening/files/${fileId}`)
}

export default api
