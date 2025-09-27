import axiosInstance from "./axiosInstance";

export const fetchUsers = async ({ page = 0, size = 10, search = "" } = {}) => {
  const skip = page * size;
  const q = search ? `&q=${encodeURIComponent(search)}` : "";
  const res = await axiosInstance.get(`/users?skip=${skip}&limit=${size}${q}`);
  return res.data; 
};

export const createUser = async (user) => {
  const res = await axiosInstance.post("/users", user);
  return res.data;
};
