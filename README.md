# Docker Compose Four-Service Application

This is a beginner-friendly Docker Compose project.

## Technologies Used

- Docker
- Docker Compose
- Nginx
- Python Flask
- Redis

## Architecture

The application contains four services:

1. Frontend - Nginx
2. Backend - Python Flask
3. Database - Redis
4. Worker - Python

## How to Run

Clone the repository and navigate to the project directory.

Start the application:

docker compose up -d --build

Access the application:

http://localhost:8080

Stop the application:

docker compose down

## Project Features

- Four Docker Compose services
- Container networking
- Custom Docker image
- Redis persistent storage
- Background worker
- Nginx reverse proxy
