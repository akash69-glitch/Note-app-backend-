# 📝 Notes App Backend (FastAPI)

A simple backend API for a notes application built using **FastAPI**, featuring:

- JWT-based authentication
- Role-based access control (Admin / User)
- Secure password hashing
- CRUD operations for notes
- PostgreSQL with SQLAlchemy (Async)

This project is intended as a learning-focused but production-structured backend.

---

## 🚀 Features

- 🔐 JWT Authentication (Login / Register)
- 👤 Role-based access
  - Admin: can fetch all users
  - User: can manage their own notes
- 🗒️ Notes CRUD (Create, Read, Update, Delete)
- 🧩 Async SQLAlchemy + PostgreSQL
- 📦 Environment-based configuration using `.env`

---

## 🛠️ Tech Stack

- **Python 3.10+**
- **FastAPI**
- **SQLAlchemy (Async)**
- **PostgreSQL**
- **JWT (python-jose)**
- **Passlib (bcrypt)**
- **Uvicorn**

---

## 📂 Project Structure
# 📝 Notes App Backend (FastAPI)

A simple backend API for a notes application built using **FastAPI**, featuring:

- JWT-based authentication
- Role-based access control (Admin / User)
- Secure password hashing
- CRUD operations for notes
- PostgreSQL with SQLAlchemy (Async)

This project is intended as a learning-focused but production-structured backend.

---

## 🚀 Features

- 🔐 JWT Authentication (Login / Register)
- 👤 Role-based access
  - Admin: can fetch all users
  - User: can manage their own notes
- 🗒️ Notes CRUD (Create, Read, Update, Delete)
- 🧩 Async SQLAlchemy + PostgreSQL
- 📦 Environment-based configuration using `.env`

---

## 🛠️ Tech Stack

- **Python 3.10+**
- **FastAPI**
- **SQLAlchemy (Async)**
- **PostgreSQL**
- **JWT (python-jose)**
- **Passlib (bcrypt)**
- **Uvicorn**

---

## 📂 Project Structure
notes_app/
├── app/
│ ├── auth/
│ ├── CRUD/
│ ├── models/
│ ├── routers/
│ ├── schemas/
│ ├── config.py
│ ├── database.py
│ ├── main.py
│ └── init.py
│
├── .env.example
├── requirements.txt
├── .gitignore
└── README.md

---

## ⚙️ Environment Variables

Create a `.env` file in the project root:

```env
DATABASE_URL=postgresql+asyncpg://user:password@localhost:5432/dbname
SECRET_KEY=your-secret-key
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30