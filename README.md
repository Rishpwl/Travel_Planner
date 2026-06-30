AI Travel Planner
AI-Powered Travel Itinerary Generator

AI Travel Planner is a REST API built using Django REST Framework that generates personalized travel itineraries using Google Gemini AI.

The application supports secure user authentication, trip management, AI-generated itineraries, Redis caching, asynchronous task processing with Celery, PostgreSQL database storage, and Dockerized deployment.

Features
User Registration & Login (JWT Authentication)
Create and Manage Trips
AI-Powered Itinerary Generation
Google Gemini AI Integration
PostgreSQL Database
Redis Caching
Celery Background Tasks
Dockerized Deployment
RESTful APIs
Secure User-Specific Data Access


Tech Stack
Technology	Purpose
Python	Programming Language
Django	Backend Framework
Django REST Framework	REST APIs
PostgreSQL	Database
Redis	Cache & Message Broker
Celery	Background Task Processing
Docker	Containerization
Google Gemini AI	AI Itinerary Generation
JWT	Authentication



Overall System Architecture
                    User

                      │

                HTTP Request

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

              Store in PostgreSQL

                      │

             Save in Redis Cache

                      │

             Return to Frontend

Authentication Flow
Register

↓

Hash Password

↓

Store User

↓

Login

↓

Generate JWT

↓

Protected APIs

↓

Validate JWT

↓

Allow Access


               Redis Caching

               User

                 ↓

              Redis

                 ↓

              Found

                ↓

      Return in milliseconds

Celery Background Processing
User

↓

Request

↓

Celery Queue

↓

Immediate Response

↓

Background Worker

↓

Gemini

↓

Database

Docker Architecture
Docker Compose

│

├── Django Container

├── PostgreSQL Container

├── Redis Container

└── Celery Worker Container
