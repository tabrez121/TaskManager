import React, { useState } from "react";
import { login as apiLogin } from "../api/authApi";
import "../styles/Form.css"; 

function LoginForm({ onLogin }) {
  const [username, setUsername] = useState("");
  const [password, setPassword] = useState("");
  const [loading, setLoading] = useState(false);

  const handleSubmit = async (e) => {
    e.preventDefault();
    setLoading(true);
    try {
      const data = await apiLogin(username, password);
      const token = data?.access_token;
      if (!token) throw new Error("No token received");
      localStorage.setItem("token", token);

      if (typeof onLogin === "function") {
        onLogin(token);
      } else {
        // fallback: hard redirect
        window.location.href = "/tasks";
      }
    } catch (err) {
      console.error("Login failed:", err);
      alert("Invalid credentials or server error.");
    } finally {
      setLoading(false);
    }
  };

  return (
    <form className="form" onSubmit={handleSubmit}>
      <h2>Login</h2>
      <input
        type="text"
        placeholder="Username"
        value={username}
        onChange={(e) => setUsername(e.target.value)}
        required
      />
      <input
        type="password"
        placeholder="Password"
        value={password}
        onChange={(e) => setPassword(e.target.value)}
        required
      />
      <button type="submit" disabled={loading}>
        {loading ? "Logging in..." : "Login"}
      </button>
    </form>
  );
}

export default LoginForm;
