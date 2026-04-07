# TaskFlow

**TaskFlow** — an asynchronous task processing service.  
Users can create tasks via a REST API (FastAPI). Task metadata is stored in **PostgreSQL**, and task processing is handled asynchronously using **Redis** queues.  

This project demonstrates:  
- Python OOP, MRO, context managers, async, and GIL  
- SQL with indexes and connection management (PostgreSQL)  
- NoSQL (Redis) for queues and caching  
- System Design: Factory, Observer, Singleton patterns  
- Kubernetes-ready: Deployment, Service, HPA, ConfigMap/Secret  
- Docker Compose for easy local development 

## Project Structure

taskflow/ │ 
├── app/ │   
 ├── main.py          # FastAPI REST API │   
 ├── models.py        # Pydantic models │   
 ├── db.py            # PostgreSQL connection + context manager │   
 ├── tasks.py         # Task classes (OOP, MRO demo) │   
 ├── factory.py       # Factory pattern for tasks │   
 └── worker.py        # Async worker for task queue │ 
├── tests/ │   
 ├── test_api.py │   
 ├── test_tasks.py │   
 └── fixtures.py │ 
├── Dockerfile 
├── docker-compose.yml 
├── k8s/ │   
 ├── deployment.yaml │   
 └── service.yaml 
├── .github/workflows/ci.yml 
└── README.md

## Quick Start (Docker Compose)

1. **Clone the repository**
```bash
git clone https://github.com/yourusername/taskflow.git
cd taskflow
```

2. Build and start containers

```bash
docker-compose up --build
```
API: http://localhost:8000

PostgreSQL: localhost:5432

Redis: localhost:6379


3. Create a task

```bash
curl -X POST http://localhost:8000/tasks -H "Content-Type: application/json" -d '{"type": "email"}'
```

4. Check task status

```bash
curl http://localhost:8000/tasks/1
```

5. Follow worker logs

```bash
docker-compose logs -f worker
```

## Running Tests

Tests are located in the tests/ folder using pytest.

Run tests inside the API container:

```bash
docker-compose exec api pytest -v --maxfail=1 --disable-warnings
```

Fixtures handle temporary database setup.
Unit tests cover task execution, database persistence, and API endpoints.