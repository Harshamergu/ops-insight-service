# Ops Insight Service

Ops Insight Service is a lightweight internal DevOps service that exposes
system health and operational metrics through REST APIs.

The goal of this project is to provide simple, reusable endpoints that can be
used by DevOps engineers, CI/CD pipelines, monitoring tools, or automation
scripts to understand the health of a running system.

---

## Why this project?

In real-world DevOps environments, teams often need quick visibility into:
- System resource usage
- Service health
- Runtime behavior of applications

Instead of logging into servers manually, these metrics can be exposed as APIs
and consumed programmatically. This project demonstrates that approach.

---

## Features

- Health check endpoint for service monitoring
- CPU usage metrics
- Memory usage metrics
- Clean router and service separation
- Dockerized for consistent deployment

---

## API Endpoints

- `GET /`  
  Returns a basic message indicating the service is running.

- `GET /health`  
  Health check endpoint used by CI/CD tools, Docker, or orchestration systems.

- `GET /metrics/cpu`  
  Returns current CPU usage percentage.

- `GET /metrics/memory`  
  Returns memory usage details.

---

## Running locally

```bash
uvicorn main:app --reload
