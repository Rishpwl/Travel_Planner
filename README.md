<div align="center">

# ✈️ AI Travel Planner

### 🚀 AI-Powered Personalized Travel Itinerary Generator

Generate personalized travel itineraries using **Google Gemini AI**, powered by **Django REST Framework**, **PostgreSQL**, **Redis**, **Celery**, and **Docker**.

![Python](https://img.shields.io/badge/Python-3.12-blue)
![Django](https://img.shields.io/badge/Django-REST%20Framework-green)
![PostgreSQL](https://img.shields.io/badge/Database-PostgreSQL-blue)
![Redis](https://img.shields.io/badge/Cache-Redis-red)
![Celery](https://img.shields.io/badge/Task%20Queue-Celery-brightgreen)
![Docker](https://img.shields.io/badge/Container-Docker-blue)
![Gemini AI](https://img.shields.io/badge/AI-Google%20Gemini-orange)

</div>

---

# 📖 Overview

AI Travel Planner is a **REST API** built using **Django REST Framework** that generates personalized travel itineraries using **Google Gemini AI**.

The application allows users to create trips, generate AI-powered itineraries asynchronously using **Celery**, optimize repeated requests with **Redis caching**, securely manage data using **JWT Authentication**, and run the complete application inside **Docker containers**.

---

# ✨ Features

- 🔐 JWT Authentication
- 👤 User Registration & Login
- 🧳 Trip Creation & Management
- 🤖 AI-Powered Travel Itinerary Generation
- ⚡ Asynchronous Processing using Celery
- 🚀 Redis Caching for Faster Responses
- 🗄 PostgreSQL Database
- 🐳 Docker & Docker Compose Support
- 📡 RESTful APIs
- 🔒 User-Specific Data Protection

---

# 🛠 Tech Stack

| Technology | Purpose |
|------------|---------|
| Python | Programming Language |
| Django | Backend Framework |
| Django REST Framework | REST API Development |
| PostgreSQL | Relational Database |
| Redis | Cache & Message Broker |
| Celery | Background Task Queue |
| Docker | Containerization |
| Google Gemini AI | AI Itinerary Generation |
| JWT | Authentication |

---

# 🏗 System Architecture

```text
                           User
                             │
                             ▼
                    Django REST API
                             │
                  JWT Authentication
                             │
                   Validate User & Trip
                             │
                    Send Celery Task
                             │
                     Redis Message Broker
                             │
                      Celery Worker
                             │
                   Google Gemini AI
                             │
                  Generate Itinerary
                             │
         ┌───────────────────┴──────────────────┐
         │                                      │
         ▼                                      ▼
 PostgreSQL Database                   Redis Cache
         │                                      │
         └───────────────────┬──────────────────┘
                             ▼
                    Return API Response
```

---

# 🔐 Authentication Flow

```text
User
 │
 ▼
Register
 │
 ▼
Password Hashing
 │
 ▼
Store User in PostgreSQL
 │
 ▼
Login
 │
 ▼
Generate JWT Token
 │
 ▼
Protected APIs
 │
 ▼
Validate JWT
 │
 ▼
Authorized Access
```

---

# ⚡ Redis Caching Flow

```text
Generate Request
        │
        ▼
Generate Cache Key
        │
        ▼
      Redis
   ┌────┴────┐
   │         │
Cache Hit  Cache Miss
   │         │
   ▼         ▼
Return     Call Gemini AI
Result        │
              ▼
      Save Result in Redis
              │
              ▼
        Return Response
```

### Benefits

- Faster API Response
- Reduced Gemini API Calls
- Lower API Cost
- Better Scalability

---

# ⚙️ Celery Background Processing

```text
User Request
      │
      ▼
 Django API
      │
      ▼
 Celery Queue
      │
      ▼
Immediate Response (Task ID)
      │
      ▼
 Celery Worker
      │
      ▼
 Google Gemini AI
      │
      ▼
 Save in PostgreSQL
      │
      ▼
 Save in Redis Cache
```

### Advantages

- Non-blocking API
- Improved User Experience
- Scalable Architecture
- Background AI Processing

---

# 🐳 Docker Architecture

```text
                 Docker Compose
                        │
      ┌─────────────────┼──────────────────┐
      │                 │                  │
      ▼                 ▼                  ▼
 Django Container   PostgreSQL        Redis
      │             Container       Container
      │
      ▼
 Celery Worker
      │
      ▼
 Google Gemini AI
```

---

# 🗄 Database Schema

## User

```text
id
username
email
password
```

---

## Trip

```text
id
destination
number_of_days
budget
travel_type
interests
user
```

---

## AIItinerary

```text
id
trip
itinerary (JSON)
created_at
updated_at
```

---

# 📡 API Endpoints

| Method | Endpoint | Description |
|---------|----------|-------------|
| POST | `/api/register/` | Register User |
| POST | `/api/login/` | User Login |
| POST | `/api/trips/` | Create Trip |
| GET | `/api/trips/` | List Trips |
| GET | `/api/trips/<id>/` | Trip Details |
| PUT | `/api/trips/<id>/` | Update Trip |
| DELETE | `/api/trips/<id>/` | Delete Trip |
| POST | `/api/ai/generate-itinerary/` | Generate AI Itinerary |
| GET | `/api/ai/task-status/<task_id>/` | Check Task Status |
| GET | `/api/ai/get-itinerary/<trip_id>/` | Retrieve Generated Itinerary |

---

# 📂 Project Structure

```text
AI_Travel_Planner
│
├── accounts/
├── ai/
├── config/
├── trips/
├── Dockerfile
├── docker-compose.yml
├── requirements.txt
├── manage.py
├── .env.example
└── README.md
```

---

# 🚀 Getting Started

## Clone Repository

```bash
git clone https://github.com/your-username/AI_Travel_Planner.git

cd AI_Travel_Planner
```

---

## Create Environment File

```bash
cp .env.example .env
```

Update your `.env` with:

- Gemini API Key
- Secret Key
- Database Credentials

---

## Run with Docker

```bash
docker compose up --build
```

---

## Apply Migrations

```bash
docker compose exec web python manage.py migrate
```

---

## Create Superuser

```bash
docker compose exec web python manage.py createsuperuser
```

---

## Run Application

```
http://localhost:8000
```

---

# 🎯 Future Improvements

- 🌍 Google Maps Integration
- ✈ Flight Recommendations
- 🏨 Hotel Suggestions
- 🌦 Weather Forecast API
- 📄 PDF Itinerary Export
- 📧 Email Itinerary
- 💰 Expense Calculator
- 🌐 Multi-language Support
- ⭐ Trip Rating & Reviews

---

# 💼 Resume Highlights

- Designed and developed scalable REST APIs using Django REST Framework.
- Integrated Google Gemini AI for dynamic itinerary generation.
- Implemented asynchronous task processing using Celery and Redis.
- Optimized AI requests using Redis caching to reduce response time and API usage.
- Containerized the complete application using Docker and Docker Compose.
- Secured APIs with JWT Authentication.
- Designed relational database models using PostgreSQL.
- Built a modular and production-ready backend architecture.

---

<div align="center">

### ⭐ If you found this project useful, consider giving it a Star!

</div>
