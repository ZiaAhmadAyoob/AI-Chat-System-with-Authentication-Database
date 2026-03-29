# 🤖 AI Chat System — FastAPI + JWT + LLM

> A production-grade AI chat backend with secure authentication, persistent chat history, and LLM integration.

---

## 📌 Table of Contents

- [Overview](#overview)
- [System Flow](#system-flow)
- [Project Structure](#project-structure)
- [Tech Stack](#tech-stack)
- [Getting Started](#getting-started)
- [Environment Variables](#environment-variables)
- [API Endpoints](#api-endpoints)
- [Database Schema](#database-schema)
- [Testing Guide](#testing-guide)
- [Security Practices](#security-practices)

---

## Overview

This project is a complete AI chat backend system built with **FastAPI**. Users can:

- Sign up and log in securely
- Send prompts to a Large Language Model (LLM)
- Receive AI-generated responses
- View their full conversation history

All interactions are stored in a real database, and every endpoint (except signup/login) is protected via **JWT authentication**.

---

## System Flow

```
User Signup → Login → Receive JWT Token
        ↓
User sends prompt via POST /chat
        ↓
Backend validates JWT token
        ↓
Prompt forwarded to LLM (OpenAI / Gemini / HuggingFace)
        ↓
AI response generated
        ↓
Prompt + Response saved to database (linked to user)
        ↓
Response returned to user
```

---

## Project Structure

```
chat_ai_project/
├── app/
│   ├── main.py                  # FastAPI app entry point
│   ├── database.py              # DB connection & session setup
│   ├── models.py                # SQLAlchemy ORM models
│   ├── schemas.py               # Pydantic request/response schemas
│   ├── auth.py                  # JWT creation & password hashing
│   ├── routes/
│   │   ├── auth_routes.py       # Signup & Login routes
│   │   └── chat_routes.py       # Chat & History routes
│   ├── services/
│   │   └── llm_service.py       # LLM API integration
│   └── core/
│       └── config.py            # App configuration from .env
├── .env                         # Environment variables (never commit)
├── requirements.txt             # Python dependencies
└── README.md
```

---

## Tech Stack

| Layer         | Technology                      |
|--------------|----------------------------------|
| Framework     | FastAPI                         |
| Auth          | JWT (python-jose) + bcrypt      |
| Database      | MYSQL (prod)                    |
| ORM           | SQLAlchemy                      |
| Validation    | Pydantic                        |
| LLM           | Gemini                          |
| Config        | python-dotenv                   |

---

## Getting Started

### 1. Clone the Repository

```bash
git clone https://github.com/ZiaAhmadAyoob/AI-Chat-System-with-Authentication-Database.git
cd AI-Chat-System-with-Authentication-Database
```

### 2. Create a Virtual Environment

```bash
python -m venv venv
source venv/bin/activate        # On Windows: venv\Scripts\activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Set Up Environment Variables

```bash
cp .env.example .env
# Then edit .env with your actual values
```

### 5. Run the Server

```bash
uvicorn app.main:app --reload
```

The API will be available at: `http://127.0.0.1:8000`

Interactive docs: `http://127.0.0.1:8000/docs`

---

## Environment Variables

Create a `.env` file in the project root:

```env
# Database
DATABASE_URL=sqlite:///./chat.db

# JWT
SECRET_KEY=your_super_secret_key_here
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30

# LLM API (choose one)
OPENAI_API_KEY=your_openai_api_key_here
# GEMINI_API_KEY=your_gemini_api_key_here
```

> ⚠️ **Never commit your `.env` file.** It is already listed in `.gitignore`.

---

## API Endpoints

### 🔐 Authentication

#### `POST /signup` — Register a new user

**Request Body:**
```json
{
  "name": "Ali Hassan",
  "email": "ali@example.com",
  "password": "securepassword123"
}
```

**Success Response (`201 Created`):**
```json
{
  "message": "User created successfully"
}
```

**Error — Duplicate Email (`400 Bad Request`):**
```json
{
  "detail": "Email already registered"
}
```

---

#### `POST /login` — Authenticate and receive JWT token

**Request Body:**
```json
{
  "email": "ali@example.com",
  "password": "securepassword123"
}
```

**Success Response (`200 OK`):**
```json
{
  "access_token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...",
  "token_type": "bearer"
}
```

**Error — Wrong Credentials (`401 Unauthorized`):**
```json
{
  "detail": "Invalid email or password"
}
```

---

### 💬 Chat

#### `POST /chat` — Send a prompt to the AI *(requires token)*

**Headers:**
```
Authorization: Bearer <your_jwt_token>
```

**Request Body:**
```json
{
  "prompt": "Explain machine learning in simple terms"
}
```

**Success Response (`200 OK`):**
```json
{
  "reply": "Machine learning is a method where computers learn patterns from data without being explicitly programmed."
}
```

**Error — No Token (`401 Unauthorized`):**
```json
{
  "detail": "Not authenticated"
}
```

**Error — Empty Prompt (`422 Unprocessable Entity`):**
```json
{
  "detail": "Prompt cannot be empty"
}
```

---

#### `GET /history` — View chat history *(requires token)*

**Headers:**
```
Authorization: Bearer <your_jwt_token>
```

**Success Response (`200 OK`):**
```json
[
  {
    "prompt": "What is AI?",
    "response": "AI stands for Artificial Intelligence, a branch of computer science.",
    "created_at": "2025-01-15T10:30:00"
  },
  {
    "prompt": "Explain neural networks",
    "response": "Neural networks are computational models inspired by the structure of the human brain.",
    "created_at": "2025-01-15T10:35:00"
  }
]
```

---

## Database Schema

### `users` Table

| Column       | Type     | Constraints              |
|-------------|----------|--------------------------|
| id          | Integer  | Primary Key, Auto        |
| name        | String   | Not Null                 |
| email       | String   | Unique, Not Null         |
| hashed_password | String | Not Null              |
| created_at  | DateTime | Default: now()           |

### `chat_messages` Table

| Column      | Type     | Constraints              |
|------------|----------|--------------------------|
| id         | Integer  | Primary Key, Auto        |
| user_id    | Integer  | Foreign Key → users.id   |
| prompt     | Text     | Not Null                 |
| response   | Text     | Not Null                 |
| created_at | DateTime | Default: now()           |

---

## Testing Guide

Test all edge cases using **Swagger UI** at `/docs` or a tool like **Postman** / **curl**.

### ✅ Test Cases

| # | Scenario | Expected Result |
|---|----------|----------------|
| 1 | Signup with a new email | `201` — User created |
| 2 | Signup with duplicate email | `400` — Email already registered |
| 3 | Login with correct credentials | `200` — JWT token returned |
| 4 | Login with wrong password | `401` — Invalid credentials |
| 5 | POST `/chat` without token | `401` — Not authenticated |
| 6 | POST `/chat` with empty prompt | `422` — Validation error |
| 7 | POST `/chat` with valid token | `200` — AI reply returned |
| 8 | GET `/history` with valid token | `200` — User's chat history |
| 9 | GET `/history` without token | `401` — Not authenticated |

### Example curl Commands

```bash
# Signup
curl -X POST http://127.0.0.1:8000/signup \
  -H "Content-Type: application/json" \
  -d '{"name": "Ali", "email": "ali@test.com", "password": "pass123"}'

# Login
curl -X POST http://127.0.0.1:8000/login \
  -H "Content-Type: application/json" \
  -d '{"email": "ali@test.com", "password": "pass123"}'

# Chat (replace TOKEN with actual JWT)
curl -X POST http://127.0.0.1:8000/chat \
  -H "Authorization: Bearer TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"prompt": "What is deep learning?"}'

# History
curl -X GET http://127.0.0.1:8000/history \
  -H "Authorization: Bearer TOKEN"
```

---

## Security Practices

| Practice | Implementation |
|---------|----------------|
| Password Hashing | `bcrypt` via `passlib` — passwords never stored as plain text |
| JWT Tokens | Signed with `HS256`, expire after configurable duration |
| Protected Routes | `Depends(get_current_user)` on all sensitive endpoints |
| Secret Management | All secrets loaded from `.env` via `python-dotenv` |
| Input Validation | Pydantic schemas enforce types and required fields |
| Error Handling | LLM and DB errors caught and returned as clean HTTP responses |

---

## requirements.txt

```
fastapi
uvicorn[standard]
sqlalchemy
python-jose[cryptography]
passlib[bcrypt]
python-dotenv
pydantic[email]
openai
httpx
```

Install with:
```bash
pip install -r requirements.txt
```

---

## License

This project was built as part of an AI Backend Systems course assignment.  
Feel free to use it as a reference or extend it for your own projects.

---

> Built with ❤️ using FastAPI · SQLAlchemy · JWT · OpenAI
