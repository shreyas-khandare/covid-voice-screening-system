import axios from "axios";

// ✅ Base URL automatically reads from your .env file
const BASE_URL = import.meta.env.VITE_BACKEND_URL || "http://127.0.0.1:8000";

// ✅ Create a pre-configured axios instance
const api = axios.create({
  baseURL: BASE_URL,
  timeout: 20000, // 20 seconds timeout
  headers: {
    "Content-Type": "application/json",
    Accept: "application/json",
  },
});

// ================================
// 🔹 Request Interceptor
// ================================
api.interceptors.request.use(
  (config) => {
    // 🧠 Optionally attach auth token (for future login)
    const token = localStorage.getItem("auth_token");
    if (token) {
      config.headers.Authorization = `Bearer ${token}`;
    }

    console.log(`[API REQUEST] ${config.method?.toUpperCase()} → ${config.url}`);
    return config;
  },
  (error) => {
    console.error("[API REQUEST ERROR]", error);
    return Promise.reject(error);
  }
);

// ================================
// 🔹 Response Interceptor
// ================================
api.interceptors.response.use(
  (response) => {
    console.log(`[API RESPONSE] ✅ ${response.status} → ${response.config.url}`);
    return response;
  },
  (error) => {
    // 🚨 Handle common backend errors globally
    if (error.response) {
      const status = error.response.status;

      switch (status) {
        case 400:
          console.warn("⚠️ Bad Request:", error.response.data.detail || error.message);
          break;
        case 401:
          console.warn("🔒 Unauthorized! Redirecting to login (future auth).");
          // e.g. redirect("/login") in future
          break;
        case 404:
          console.warn("❌ Resource not found:", error.config.url);
          break;
        case 500:
          console.error("💥 Server error:", error.response.data.detail || error.message);
          break;
        default:
          console.error("Unexpected API error:", error.message);
      }
    } else {
      console.error("🌐 Network error or no response from server:", error.message);
    }

    return Promise.reject(error);
  }
);

export default api;
