# DevOps CI/CD Pipeline Demo (Docker + GitHub Actions)

## Overview
A sample DevOps project demonstrating automated build, syntax validation, containerization, and health check testing using GitHub Actions and Docker.

## Tech Stack
- **Application:** Python (Flask)
- **Containerization:** Docker
- **CI/CD:** GitHub Actions

## How to Run Locally
```bash
docker build -t devops-cicd-demo .
docker run -p 5000:5000 devops-cicd-demo

