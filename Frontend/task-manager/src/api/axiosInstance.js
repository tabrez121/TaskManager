import axios from "axios";

const API_BASE_URL = process.env.REACT_APP_API_URL || "http://localhost:8000";

const axiosInstance = axios.create({
  baseURL: API_BASE_URL,
  // timeout: 15000, // optional
});

axiosInstance.interceptors.request.use((config) => {
  const token = localStorage.getItem("token");
  if (token && config.headers) {
    config.headers.Authorization = `Bearer ${token}`;
  }
  return config;
});

// Response interceptor to handle 401 globally
axiosInstance.interceptors.response.use(
  (response) => response,
  (error) => {
    // If no response or not 401, just reject
    if (!error.response) return Promise.reject(error);

    const status = error.response.status;

    if (status === 401) {
      // Remove token and redirect to login
      try {
        localStorage.removeItem("token");
      } catch (e) {
        // ignore
      }

      // Optional: show a message (can't show React UI here easily)
      // Redirect to login page — include current path as `next` if you want to return after login
      const next = window.location.pathname + window.location.search;
      // Avoid infinite redirect loop if already on /login
      if (window.location.pathname !== "/login") {
        window.location.href = `/login?next=${encodeURIComponent(next)}`;
      }
    }

    return Promise.reject(error);
  }
);

export default axiosInstance;
