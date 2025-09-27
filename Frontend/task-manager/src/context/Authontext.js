import React, { createContext, useContext, useState, useEffect } from "react";

const AuthContext = createContext(null);

export function AuthProvider({ children }) {
  const [token, setToken] = useState(() => localStorage.getItem("token"));
  const [isAuth, setIsAuth] = useState(!!token);

  useEffect(() => {
    setIsAuth(!!token);
  }, [token]);

  const login = (t) => {
    if (t) {
      localStorage.setItem("token", t);
      setToken(t);
      setIsAuth(true);
    }
  };

  const logout = () => {
    localStorage.removeItem("token");
    setToken(null);
    setIsAuth(false);
  };

  return (
    <AuthContext.Provider value={{ token, isAuth, login, logout }}>
      {children}
    </AuthContext.Provider>
  );
}

export function useAuthContext() {
  return useContext(AuthContext);
}
