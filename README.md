# 📝 Task Manager

A **full-stack Task Management System** built with **FastAPI (Python)** for the backend and **React (PrimeReact + React Query)** for the frontend.  

This project demonstrates **RESTful APIs**, **JWT authentication**, **role-based access control**, **server-side pagination & search**, and a clean **React-based UI**.

---

## 🚀 Features

### 🔐 Authentication & Authorization
- JWT-based login system (`/auth/login`)
- Passwords hashed with `bcrypt` via Passlib
- Role-based access:
  - **Admin**: create users, view all users, assign tasks, delete tasks
  - **User**: manage own tasks, mark tasks complete/incomplete

### 👤 User Management
- Create new users (admin only)
- List users with **search & pagination**
- View current logged-in user (`/users/me`)
- Roles: `admin`, `user`

### ✅ Task Management
- Create, update, delete tasks
- Assign tasks to different users
- Mark tasks as completed/incomplete
- **Server-side pagination** (`skip`, `limit`)
- **Search tasks by title**
- Task includes creator and assignee usernames

### 🗄️ Database
- SQLite (default for local dev)
- Easy switch to PostgreSQL/MySQL via `DATABASE_URL`

### 🎨 Frontend (React + PrimeReact)
- Login form with JWT handling
- Navigation with **React Router**
- Tasks table with:
  - Pagination
  - Search
  - Add Task modal
  - Delete & toggle complete buttons
- Users table (admin only) with search and add user dialog

---

## 🛠️ Tech Stack

**Backend**
- [FastAPI](https://fastapi.tiangolo.com/)  
- [SQLAlchemy](https://www.sqlalchemy.org/)  
- [Pydantic v2](https://docs.pydantic.dev/)  
- [Passlib](https://passlib.readthedocs.io/)  
- [python-jose](https://python-jose.readthedocs.io/)  

**Frontend**
- [React](https://react.dev/)  
- [PrimeReact](https://primereact.org/)  
- [React Query](https://tanstack.com/query/latest)  
- [Axios](https://axios-http.com/)  
- [React Router](https://reactrouter.com/)  

---

## 📂 Project Structure



## 📸 Screenshots:

 ### Login page:
* [ <img width="941" height="390" alt="login Page" src="https://github.com/user-attachments/assets/589f7dbb-2643-4afe-bfb4-2d94c88f4eab" />
* [<img width="939" height="419" alt="task list" src="https://github.com/user-attachments/assets/6097e38d-df35-4cab-94ab-cdd76af93e4a" />
 ] Tasks table (with pagination)
* [ <img width="441" height="401" alt="task dialog" src="https://github.com/user-attachments/assets/4b3cece5-1973-41d5-8979-9be146dbc868" />
] Add Task dialog
* [ <img width="945" height="428" alt="users" src="https://github.com/user-attachments/assets/4184aa79-95b2-4239-9f59-0d89bdb5ded8" />
] Users table (admin view)

---

