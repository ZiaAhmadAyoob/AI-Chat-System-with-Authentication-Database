# Task 7 :Build an AI Chat System with Authentication & Database

# Objective

Build a **complete AI chat backend system using FastAPI** where users can **sign up, log in, send prompts to an LLM, and store the conversation in a real database**.

The system must securely authenticate users and persist chat history so that every prompt and AI response is stored and associated with the correct user.

This task simulates a **real production AI backend system**.

---

# Core System Flow

The system must follow this workflow:

```
User Signup → Login → Receive JWT Token
        ↓
User sends prompt
        ↓
Backend validates token
        ↓
Prompt sent to LLM
        ↓
AI response generated
        ↓
Prompt + Response stored in database
        ↓
Response returned to user
```

---

# Required Features

Students must implement the following components.

---

# 1️⃣ User Authentication System

Implement authentication using **JWT tokens**.

Required endpoints:

### Signup

```
POST /signup
```

Users provide:

* name
* email
* password

Requirements:

* email must be unique
* password must be hashed using **bcrypt**
* password must never be stored in plain text

---

### Login

```
POST /login
```

Users provide:

* email
* password

If credentials are valid:

* generate JWT access token
* return token to user

Example response:

```
{
 "access_token": "...",
 "token_type": "bearer"
}
```

---

# 2️⃣ Chat Endpoint

Create a protected endpoint:

```
POST /chat
```

Request:

```
{
 "prompt": "Explain machine learning"
}
```

Flow:

1. Validate JWT token
2. Receive prompt
3. Send prompt to LLM
4. Receive AI response
5. Store prompt + response in database
6. Return response to user

Example response:

```
{
 "reply": "Machine learning is a method where computers learn patterns from data."
}
```

---

# 3️⃣ Chat History Storage

All interactions must be stored in a **real database**.

Create a table:

### ChatMessages

Fields:

* id
* user_id
* prompt
* response
* created_at

Each record must contain:

```
User Prompt
AI Response
Timestamp
```

This allows the system to track **conversation history**.

---

# 4️⃣ View Chat History

Create endpoint:

```
GET /history
```

Requirements:

* must be authenticated
* return only the **current user's chat history**

Example response:

```
[
 {
  "prompt": "What is AI?",
  "response": "AI stands for Artificial Intelligence"
 },
 {
  "prompt": "Explain neural networks",
  "response": "Neural networks are models inspired by the human brain"
 }
]
```

---

# LLM Integration

Students may use any AI model such as:

* OpenAI
* Google Gemini
* Hugging Face models

Requirements:

* API keys must be stored in `.env`
* API keys must **never be hardcoded**
* handle API errors properly

---

# Security Requirements

Students must implement:

* password hashing
* JWT authentication
* protected endpoints
* environment variable usage

---

# Expected Project Structure

```
chat_ai_project/
 ├── app/
 │    ├── main.py
 │    ├── database.py
 │    ├── models.py
 │    ├── schemas.py
 │    ├── auth.py
 │    ├── routes/
 │    │     ├── auth_routes.py
 │    │     ├── chat_routes.py
 │    ├── services/
 │    │     ├── llm_service.py
 │    ├── core/
 │          ├── config.py
 ├── .env
 ├── requirements.txt
 └── README.md
```

---

# Testing Requirements

Students must test:

* duplicate signup email
* wrong login password
* accessing chat without token
* sending empty prompt
* viewing chat history