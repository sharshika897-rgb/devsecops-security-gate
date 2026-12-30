# DevSecOps CI/CD Security Gate

An end-to-end DevSecOps project that integrates automated security checks into a CI/CD pipeline to identify vulnerabilities, exposed secrets, insecure code, and infrastructure misconfigurations.

## Project Objectives

- Build a secure CI/CD pipeline using GitHub Actions.
- Integrate automated security scanning.
- Detect exposed secrets and insecure code.
- Scan Docker images and dependencies for vulnerabilities.
- Identify infrastructure misconfigurations.
- Enforce security checks before code can be merged.

## Technology Stack

- Python 3.12
- FastAPI
- Docker
- Git and GitHub
- GitHub Actions
- Gitleaks
- Semgrep
- Trivy
- Checkov
- Terraform
- AWS (planned)

## Current Features

- FastAPI application with a health-check endpoint.
- Automated testing using Pytest.
- Local development environment using Python virtual environments.

## Project Structure

    devsecops-security-gate/
    ├── app/
    │   └── main.py
    ├── tests/
    │   └── test_health.py
    ├── docker/
    ├── security/
    ├── terraform/
    ├── docs/
    │   └── evidence/
    ├── .github/
    │   └── workflows/
    ├── .env.example
    ├── .gitattributes
    ├── .gitignore
    ├── pytest.ini
    ├── requirements.txt
    ├── requirements-dev.txt
    └── README.md

## Local Setup

### 1. Clone the repository

    git clone https://github.com/sharshika897-rgb/devsecops-security-gate.git
    cd devsecops-security-gate

### 2. Create a virtual environment

    py -3.12 -m venv .venv

### 3. Install dependencies

    .venv\Scripts\python.exe -m pip install -r requirements-dev.txt

### 4. Run automated tests

    .venv\Scripts\python.exe -m pytest -v

### 5. Start the application

    .venv\Scripts\python.exe -m uvicorn app.main:app --reload --port 8000

### 6. Access the application

- Health check: http://127.0.0.1:8000/health
- API documentation: http://127.0.0.1:8000/docs

## Project Status

**Phase 0:** Initial project setup and local application verification completed.

Further security integrations and CI/CD automation are planned.
