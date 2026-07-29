# Azure AI Foundry Ticket Intelligence

A compact Azure AI engineering project that classifies IT support tickets with **GPT-5 Nano**, exposes the workflow through a **FastAPI REST API**, validates model output with **Pydantic**, and stores ticket records in **Azure Cosmos DB for NoSQL**.

The project demonstrates a complete request path from API input to AI-generated structured output and persistent NoSQL storage while keeping the Azure footprint intentionally small and cost-controlled.

## Project highlights

- Microsoft Foundry project with a `gpt-5-nano` deployment
- OpenAI Responses API integration using the current Python SDK
- Prompt-engineered ticket classification
- Structured JSON output for priority, category, department, and summary
- FastAPI endpoint with interactive Swagger documentation
- Pydantic request and response validation
- Azure Cosmos DB serverless persistence
- Application logging and defensive API error handling
- Unit tests with mocked Azure dependencies
- Runbook, architecture notes, screenshot evidence, and cleanup guidance

## Architecture

```mermaid
flowchart LR
    U[API Client / Swagger UI] --> F[FastAPI REST API]
    F --> P[Pydantic Validation]
    P --> A[Microsoft Foundry\nGPT-5 Nano]
    A --> J[Structured JSON Classification]
    J --> C[Azure Cosmos DB for NoSQL\nServerless]
    J --> R[HTTP Response]
```

More detail is available in [docs/architecture.md](docs/architecture.md).

## Ticket workflow

The API accepts a support ticket:

```json
{
  "title": "Suspicious login",
  "description": "Employee received unexpected MFA prompts without attempting to sign in."
}
```

The model returns a constrained classification:

```json
{
  "priority": "Critical",
  "category": "Security",
  "department": "Security Operations",
  "summary": "Unexpected MFA prompts indicate a possible account compromise."
}
```

The original ticket and AI-generated classification are then stored as a Cosmos DB document with a generated identifier and UTC timestamp.

## Technology stack

| Area | Technology |
|---|---|
| AI platform | Microsoft Foundry / Azure OpenAI |
| Model | GPT-5 Nano |
| AI API | OpenAI Responses API |
| Backend | Python, FastAPI, Uvicorn |
| Validation | Pydantic |
| Database | Azure Cosmos DB for NoSQL, serverless |
| Testing | pytest, FastAPI TestClient, unittest.mock |
| Configuration | python-dotenv |

## Repository structure

```text
azure-ai-foundry-ticket-intelligence/
├── app/
│   ├── ai_client.py          # Foundry / Azure OpenAI client
│   ├── cosmos.py             # Cosmos DB persistence
│   ├── main.py               # FastAPI application
│   ├── models.py             # Pydantic request/response models
│   └── prompts.py            # Classification prompt
├── docs/
│   └── architecture.md
├── screenshots/
│   ├── README.md
│   └── 01-...png
├── tests/
│   └── test_api.py
├── .env.example
├── cleanup.md
├── requirements.txt
├── runbook.md
└── README.md
```

## Local setup

### 1. Create and activate a virtual environment

```bash
python -m venv .venv
```

Git Bash on Windows:

```bash
source .venv/Scripts/activate
```

PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

### 2. Install dependencies

```bash
python -m pip install --upgrade pip
pip install -r requirements.txt
```

### 3. Configure environment variables

Copy `.env.example` to `.env` and provide the local secrets:

```env
AZURE_OPENAI_ENDPOINT=https://YOUR-RESOURCE.openai.azure.com
AZURE_OPENAI_API_KEY=YOUR_KEY
AZURE_OPENAI_DEPLOYMENT_NAME=ticket-classifier

COSMOS_ENDPOINT=https://YOUR-ACCOUNT.documents.azure.com:443/
COSMOS_KEY=YOUR_KEY
COSMOS_DATABASE_NAME=ticket-intelligence
COSMOS_CONTAINER_NAME=tickets
```

The `.env` file is excluded from Git and must never be committed.

### 4. Start the API

```bash
uvicorn app.main:app --reload
```

Open:

```text
http://127.0.0.1:8000/docs
```

## API endpoints

| Method | Endpoint | Purpose |
|---|---|---|
| `GET` | `/health` | Confirms the API is running |
| `POST` | `/tickets/analyse` | Classifies and stores a support ticket |

## Validation and tests

Run the automated tests:

```bash
pytest -v
```

The test suite verifies:

- health endpoint behaviour
- successful ticket classification flow with mocked Azure calls
- request validation and HTTP `422` handling

Azure integration was also validated manually through Swagger UI and by querying stored Cosmos DB items with the Python SDK.

## Azure resources

The completed implementation used:

- one resource group
- one Microsoft Foundry resource and project
- one serverless GPT-5 Nano deployment
- one Azure Cosmos DB serverless account
- one NoSQL database and container

The environment was deleted after validation to avoid ongoing charges. See [cleanup.md](cleanup.md).

## Evidence

Implementation evidence is organised in the [screenshot gallery](screenshots/README.md), including:

- successful Swagger API response
- Cosmos DB document persistence
- GPT-5 Nano deployment details
- Python SDK storage verification
- passing pytest results
- Azure resource group composition

## Scope decisions

This project intentionally excludes a frontend, authentication, container hosting, CI/CD, queues, and search services. Those additions would increase cost and implementation time without materially improving the core demonstration of Azure AI integration, REST API design, structured model output, and NoSQL persistence.

## Security notes

- Secrets are loaded only from environment variables.
- `.env`, virtual environments, caches, and logs are ignored by Git.
- Published screenshots redact personal identifiers and subscription details.
- The repository contains no Azure keys, connection strings, or live endpoints.

## Status

**Completed and decommissioned.** The application was tested end to end, evidence was captured, and the Azure resource group was deleted.
