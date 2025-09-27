// import { useState, useEffect } from "react";

// export default function useAuth() {
//   const [isAuth, setIsAuth] = useState(false);

//   // Check token on mount
//   useEffect(() => {
//     const token = localStorage.getItem("token");
//     setIsAuth(!!token);
//   }, []);

//   // Login → save token
//   const login = (token) => {
//     localStorage.setItem("token", token);
//     setIsAuth(true);
//   };

//   // Logout → clear token
//   const logout = () => {
//     localStorage.removeItem("token");
//     setIsAuth(false);
//   };

//   return { isAuth, login, logout };
// }


// import { useState, useEffect } from "react";

// export default function useAuth() {
//   const [isAuth, setIsAuth] = useState(false);

//   useEffect(() => {
//     const token = localStorage.getItem("token");
//     setIsAuth(!!token);
//   }, []);

//   const login = (token) => {
//     localStorage.setItem("token", token);
//     setIsAuth(true);
//   };

//   const logout = () => {
//     localStorage.removeItem("token");
//     setIsAuth(false);
//   };

//   return { isAuth, login, logout };
// }

import { useState, useEffect } from "react";
export default function useAuth() {
  const [isAuth, setIsAuth] = useState(!!localStorage.getItem("token"));

  const login = (token) => {
    if (token) localStorage.setItem("token", token);
    setIsAuth(true);
  };

  const logout = () => {
    localStorage.removeItem("token");
    setIsAuth(false);
  };

  return { isAuth, login, logout };
}
