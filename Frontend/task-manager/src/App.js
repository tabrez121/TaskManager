

import React from "react";
import { BrowserRouter, Routes, Route, Navigate } from "react-router-dom";
import { QueryClient, QueryClientProvider } from "react-query";
import LoginPage from "./pages/LoginPage";
import TasksPage from "./pages/TasksPage";
import UsersPage from "./pages/UsersPage";
import useAuth from "./hooks/useAuth";
import { useAuthContext } from "./context/Authontext";

const queryClient = new QueryClient();

function App() {
  const { isAuth } = useAuthContext();

  return (
    <QueryClientProvider client={queryClient}>
      <BrowserRouter>
        <Routes>
          <Route path="/login" element={<LoginPage />} />
          <Route
            path="/tasks"
            element={isAuth ? <TasksPage /> : <Navigate to="/login" />}
          />
          <Route
            path="/users"
            element={isAuth ? <UsersPage /> : <Navigate to="/login" />}
          />
          <Route path="/" element={<Navigate to="/tasks" />} />
        </Routes>
      </BrowserRouter>
    </QueryClientProvider>
  );
}

export default App;
