# CloudNetMonitor

A lightweight system for collecting and visualizing network metrics from distributed hosts.

## Features

- Collects CPU, memory, and network usage from agents running on nodes
- Stores metrics in PostgreSQL via a FastAPI backend
- React-based frontend for visualization
- Alerts for high resource usage
- Docker and Kubernetes deployment configurations

## Technology Stack

- **Backend:** Python, FastAPI, SQLAlchemy, PostgreSQL
- **Frontend:** React, TypeScript, Vite, Material UI
- **Agent:** Python
- **Containerization:** Docker, docker-compose
- **Orchestration:** Kubernetes (YAML manifests)

## Installation

Clone the repository:

```bash
git clone https://github.com/adnansamore/CloudNetMonitor.git
cd CloudNetMonitor
```

Install Python dependencies (backend and agent):

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r backend/requirements.txt
pip install -r agent/requirements.txt
```

Install frontend dependencies:

```bash
cd frontend
npm install
```

## Development Setup

- Run the backend locally:
  ```bash
  cd backend
  uvicorn main:app --reload
  ```
- Start the frontend:
  ```bash
  cd frontend
  npm run dev
  ```
- Run the agent on a host:
  ```bash
  python3 agent/agent.py
  ```

## Docker Deployment

Bring up the full stack using Docker Compose:

```bash
docker compose up --build
```

The backend will be available at `http://localhost:8000` and the frontend at `http://localhost:5173`.

## Kubernetes Deployment

Apply the manifests in the `k8s/` directory:

```bash
kubectl apply -f k8s/
```

This will create deployments for the backend, frontend, and PostgreSQL database.

## Testing

Python API tests are located under `tests/`. Run them with pytest:

```bash
pytest tests/test_api.py
```

## Project Structure

```
/
├── agent/          # lightweight metric sender
├── backend/        # FastAPI service, database models
├── frontend/       # React app with TypeScript
├── k8s/            # Kubernetes manifests
├── tests/          # API and integration tests
├── docker-compose.yml
├── README.md       
```

## Configuration

- `backend` reads `DB_URL` environment variable for database connection
- Frontend uses `VITE_API_URL` to locate backend service

## Acknowledgments

- Docker for containerization
- Kubernetes for orchestration
- Robot Framework for testing
