import axiosInstance from "./axiosInstance";

export const login = async (username, password) => {
  const formData = new URLSearchParams();
  formData.append("username", username);
  formData.append("password", password);

  const res = await axiosInstance.post("/auth/login", formData, {
    headers: { "Content-Type": "application/x-www-form-urlencoded" },
  });

  return res.data;
};

export const me = async () => {
  const res = await axiosInstance.get("/users/me");
  return res.data;
};

