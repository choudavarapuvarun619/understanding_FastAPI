# Understanding FastAPI

This project is part of my **"Understanding Series"**, where I learn one backend concept at a time by building small, focused projects instead of jumping directly into large applications.

The goal of this project is to understand **FastAPI** from the ground up by creating a simple Student Management API while learning how APIs work internally.

---

## 📌 Project Objective

To understand:

* What FastAPI is
* How REST APIs work
* API routes (`GET`, `POST`)
* Path parameters
* Query parameters
* Request and response cycle
* FastAPI automatic API documentation (Swagger UI)
* Connecting FastAPI with SQLite
* Basic CRUD operations

---

## 🛠️ Technologies Used

* Python 3
* FastAPI
* SQLite
* Uvicorn

---

## 📂 Project Structure

```text
understanding-fastapi/
│
├── main.py
├── .gitignore
├── students.db
└── README.md
```

> **Note:** `students.db` is generated automatically when the application runs and may not be committed to GitHub.

---

## 🚀 Features

* Home endpoint
* Add new students
* View all students
* Store student records using SQLite
* Interactive API documentation using Swagger UI
* Basic database connectivity with SQLite

---

## 📖 Concepts Learned

### FastAPI

* Creating a FastAPI application
* API endpoints
* GET requests
* POST requests
* Path parameters
* Query parameters
* Running FastAPI with Uvicorn

### SQLite

* Creating a database
* Creating tables
* Connecting to SQLite
* Executing SQL queries
* Reading data
* Inserting data
* Saving changes using `commit()`

### Backend Fundamentals

* Request lifecycle
* Client-Server architecture
* REST API basics
* CRUD operations
* JSON responses

---

## ▶️ How to Run

### Install dependencies

```bash
pip install fastapi uvicorn
```

### Start the server

```bash
uvicorn main:app --reload
```

---

## 🌐 API Documentation

After starting the server, open:

```text
http://127.0.0.1:8000/docs
```

Swagger UI allows you to test all endpoints directly from the browser without writing any frontend code.

---

## 📌 Example Endpoints

### Home

```http
GET /
```

---

### Add Student

```http
POST /students/{name}?age=21
```

Example:

```text
POST /students/Rahul?age=21
```

---

### View Students

```http
GET /students
```

---

## 💡 Key Learnings

Through this project I understood:

* How FastAPI receives HTTP requests.
* How endpoints map URLs to Python functions.
* The role of Uvicorn as an ASGI server.
* How SQLite stores data permanently.
* The difference between temporary memory (Python lists) and persistent storage (SQLite).
* Why `sqlite3.connect()` creates a connection to the database.
* Why a cursor is required to execute SQL statements.
* Why `conn.commit()` is necessary to permanently save database changes.
* The difference between reading data (`SELECT`) and modifying data (`INSERT`, `UPDATE`, `DELETE`).

---

## 🎯 Future Improvements

* Implement Update Student API
* Implement Delete Student API
* Add Pydantic models for request validation
* Improve error handling
* Use SQLAlchemy ORM
* Add authentication using JWT
* Deploy the API using Docker

---

## 📚 Learning Series

This repository is part of my backend and AI engineering learning journey, where each repository focuses on understanding one concept thoroughly before combining them into larger real-world projects.

Planned repositories include:

* Understanding Pydantic
* Understanding SQLite
* Understanding PostgreSQL
* Understanding MongoDB
* Understanding REST APIs
* Understanding Authentication (JWT)
* Understanding Docker
* Understanding LangChain
* Understanding RAG
* Understanding MCP
* Understanding LangGraph

---

## 👨‍💻 Author

**Choudavarapu Naga Varun**

Learning backend development by building one concept at a time with a focus on understanding how things work internally rather than only making them work.
