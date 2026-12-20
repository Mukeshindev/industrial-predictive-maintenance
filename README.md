# Industrial Predictive Maintenance System

An end-to-end Machine Learning application that predicts potential industrial machine failures using sensor data. The system provides REST APIs for machine management, failure predictions, and prediction history, backed by PostgreSQL.

## Project Overview

Unexpected industrial machine failures can cause production downtime, financial losses, and maintenance delays.

This project uses Machine Learning to analyze machine sensor information and predict potential equipment failures before they occur.

The application combines a trained ML model with a FastAPI backend, PostgreSQL database, Docker containerization, automated testing, and CI/CD.

## Key Features

- Machine failure prediction using Machine Learning.
- REST API development using FastAPI.
- Machine registration and management.
- Prediction history storage and retrieval.
- PostgreSQL database integration.
- Database schema management using Alembic.
- Input validation using Pydantic.
- Automated API testing using Pytest.
- Model loading and prediction through API endpoints.
- Docker and Docker Compose deployment.
- Container health checks.
- Environment-based configuration.
- Git and GitHub version control.
- GitHub Actions CI pipeline.

## Technology Stack

| Category | Technologies |
|---|---|
| Programming | Python |
| Machine Learning | Scikit-learn |
| Backend | FastAPI |
| API Validation | Pydantic |
| Database | PostgreSQL |
| ORM | SQLAlchemy |
| Migrations | Alembic |
| Testing | Pytest |
| Containerization | Docker |
| Orchestration | Docker Compose |
| Version Control | Git, GitHub |
| CI/CD | GitHub Actions |
| Model Storage | Joblib |

## Project Structure

```text
Industrial-Predictive-Maintenance/
│
├── src/
│   ├── main.py
│   ├── api/
│   ├── models/
│   ├── schemas/
│   ├── database/
│   └── core/
│
├── models/
│   └── predictive_maintenance_v1.joblib
│
├── migrations/
│   ├── versions/
│   └── env.py
│
├── tests/
│
├── .github/
│   └── workflows/
│
├── Dockerfile
├── docker-compose.yml
├── alembic.ini
├── requirements.txt
├── .env.example
└── README.md
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd Industrial-Predictive-Maintenance
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

Activate it on Windows:

```bash
.venv\Scripts\activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure environment variables

Create a `.env` file using `.env.example` and configure your database connection and application settings.

Never commit your actual `.env` file or database credentials.

### 5. Start the application using Docker

```bash
docker compose up -d --build
```

### 6. Check running containers

```bash
docker compose ps
```

### 7. Run database migrations

```bash
docker compose exec api alembic upgrade head
```

## API Documentation

Once the application is running, access the interactive Swagger documentation:

```text
http://localhost:8000/docs
```

Alternative API documentation:

```text
http://localhost:8000/redoc
```

The API supports machine management, predictive maintenance operations, and prediction history.

## Testing

Run automated tests:

```bash
pytest -v
```

Run tests with coverage:

```bash
pytest --cov=src --cov-report=term-missing
```

## Docker Commands

Start services:

```bash
docker compose up -d
```

Stop services:

```bash
docker compose down
```

Rebuild containers:

```bash
docker compose up -d --build
```

View logs:

```bash
docker compose logs -f
```

## CI/CD

GitHub Actions is used to automate the continuous integration workflow.

The CI pipeline helps verify code quality and run automated tests whenever changes are pushed to the repository or a pull request is created.

## Future Improvements

- MLflow experiment tracking.
- Model performance monitoring.
- Data drift detection.
- Automated model retraining.
- Model version management.
- Production model deployment.
- Advanced monitoring and observability.

## Author

**Mukesh M**

B.E. Computer Science and Engineering  
Sona College of Technology

GitHub: https://github.com/Mukeshindev

LinkedIn: https://www.linkedin.com/in/mukeshindev/
