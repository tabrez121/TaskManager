import axiosInstance from "./axiosInstance";

export const fetchTasks = async ({ page = 0, size = 10, search = "" } = {}) => {
  const skip = page * size;
  const q = search ? `&q=${encodeURIComponent(search)}` : "";
  const res = await axiosInstance.get(`/tasks?skip=${skip}&limit=${size}${q}`);
  return res.data;
};

export const createTask = async (task) => {
  const res = await axiosInstance.post("/tasks", task);
  return res.data;
};

export const updateTask = async (id, task) => {
  const res = await axiosInstance.put(`/tasks/${id}`, task);
  return res.data;
};

export const deleteTask = async (id) => {
  const res = await axiosInstance.delete(`/tasks/${id}`);
  return res.data;
};
