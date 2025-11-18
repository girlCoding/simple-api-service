# Simple API Service (Docker + FastAPI)

This project is a simple Python web service running in Docker that exposes 5 APIs, including one that randomly generates 500 errors.

## Build
docker build -t simple-api-service .

## Run
docker run -d -p 8000:8000 simple-api-service

## Test APIs
curl http://localhost:8000/api/hello
curl http://localhost:8000/api/unstable
