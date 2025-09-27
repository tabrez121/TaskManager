import React from "react";
import { useNavigate } from "react-router-dom";
import LoginForm from "../components/LoginForm";
import useAuth from "../hooks/useAuth";
import { useAuthContext } from "../context/Authontext";

function LoginPage() {
  const { login: setLogin } = useAuthContext();
  const navigate = useNavigate();
  const onLogin = (token) => {
    if (typeof setLogin === "function") {
      setLogin(token);
    } else {
      // fallback: ensure token saved
      localStorage.setItem("token", token);
    }
    // navigate to tasks immediately
    navigate("/tasks");
  };

  return (
    <div>
      <LoginForm onLogin={onLogin} />
    </div>
  );
}

export default LoginPage;
