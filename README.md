# API Integration Automation

Professional Python automation service for consuming external REST APIs, transforming data, validating results, and exposing automated workflows through a FastAPI backend.

This project demonstrates a production-style API integration workflow using clean architecture principles, automated testing, Docker deployment, and REST API design.

---

## Overview

API Integration Automation is a Python-based service that retrieves customer data from an external API, transforms the information into a normalized structure, validates the output, and stores the processed data.

The project exposes REST endpoints through FastAPI to trigger synchronization processes and retrieve stored customer information.

---

## Features

* External REST API integration
* Automated data synchronization workflow
* Data transformation and normalization
* Pydantic data models
* JSON-based persistence layer
* FastAPI REST API
* Health check endpoint
* Docker containerization
* Automated tests with pytest
* Code formatting and linting configuration

---

## Architecture

The application follows a modular architecture:

```
External API
     |
     v
API Client
     |
     v
Transformer
     |
     v
Validator
     |
     v
Storage Layer
     |
     v
JSON Output
```

FastAPI exposes the automation workflow through REST endpoints.

---

## Technology Stack

* Python 3.12
* FastAPI
* Uvicorn
* Pydantic
* Requests
* Docker
* Pytest
* Black
* isort
* Flake8

---

## Project Structure

```
api-integration-automation/
│
├── src/
│   ├── api.py              # FastAPI application
│   ├── api_client.py       # External API communication
│   ├── config.py           # Application configuration
│   ├── main.py             # Local application entry point
│   ├── models.py           # Data models
│   ├── storage.py          # Data persistence
│   ├── transformer.py      # Data transformation logic
│   ├── validator.py        # Data validation
│   └── utils.py            # Shared utilities
│
├── tests/
│   ├── test_api.py
│   ├── test_api_client.py
│   ├── test_storage.py
│   └── test_transformer.py
│
├── data/
│   └── output/
│       └── customers.json
│
├── logs/
│
├── screenshots/
│
├── Dockerfile
├── docker-compose.yml
├── requirements.txt
├── requirements-dev.txt
└── pyproject.toml
```

---

## Installation

### Clone repository

```bash
git clone <repository-url>

cd api-integration-automation
```

### Create virtual environment

```bash
python3.12 -m venv .venv

source .venv/bin/activate
```

### Install dependencies

```bash
pip install -r requirements-dev.txt
```

---

## Running Locally

Start the API:

```bash
python -m src.main
```

The service will be available at:

```
http://localhost:8000
```

Swagger documentation:

```
http://localhost:8000/docs
```

---

## Running with Docker

Build and start the application:

```bash
docker compose up --build
```

The API will be available at:

```
http://localhost:8000
```

Swagger documentation:

```
http://localhost:8000/docs
```

---

## API Endpoints

### Health Check

```
GET /health
```

Example response:

```json
{
  "status": "healthy",
  "service": "api-integration-automation"
}
```

---

### Synchronize External Data

```
POST /sync
```

Retrieves external customer data, transforms it, and stores the processed result.

Example response:

```json
{
  "message": "Synchronization completed",
  "records": 10
}
```

---

### Retrieve Customers

```
GET /customers
```

Returns the stored customer information.

---

## Testing

Run automated tests:

```bash
pytest
```

Current test coverage includes:

* API endpoints
* External API client
* Data transformation
* Storage operations

---

## Code Quality

The project uses:

Format code:

```bash
black src tests
```

Sort imports:

```bash
isort src tests
```

Lint:

```bash
flake8 src tests
```

---

## Screenshots

### Swagger API Documentation

![Swagger Documentation](screenshots/swagger_docs.png)

### Docker Execution

![Docker Execution](screenshots/docker_execution.png)

### Terminal Execution

![Terminal Execution](screenshots/terminal_execution.png)

---

## Future Improvements

Possible production extensions:

* Database persistence layer
* Background synchronization jobs
* Authentication and authorization
* Cloud deployment
* CI/CD pipeline integration
* Monitoring and observability

```
```
