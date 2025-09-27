import React from "react";
import { useNavigate } from "react-router-dom";
import "../styles/Navbar.css";
import { useAuthContext } from "../context/Authontext";

function Navbar() {
  const { isAuth, logout } = useAuthContext();
  const navigate = useNavigate();

  const handleLogout = () => {
    logout();
    navigate("/login");
  };

  return (
    <nav className="navbar">
      <h1>Task Manager</h1>
      {isAuth && (
        <div>
           <button onClick={() => navigate("/tasks")}>Tasks</button>
           <button onClick={() => navigate("/users")}>Users</button>
          <button onClick={handleLogout}>Logout</button>
        </div>
      )}
    </nav>
  );
}

export default Navbar;
