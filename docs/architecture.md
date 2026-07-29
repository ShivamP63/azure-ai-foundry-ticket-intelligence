# Architecture

## Overview

The application implements a small synchronous ticket-intelligence workflow. A client submits an IT support ticket to FastAPI. Pydantic validates the request before the application sends the ticket to a GPT-5 Nano deployment in Microsoft Foundry. The model returns JSON containing a priority, category, responsible department, and concise summary. The application stores the original ticket and classification in Azure Cosmos DB for NoSQL and returns the validated classification to the caller.

```mermaid
sequenceDiagram
    participant Client
    participant API as FastAPI
    participant Model as Microsoft Foundry / GPT-5 Nano
    participant DB as Azure Cosmos DB

    Client->>API: POST /tickets/analyse
    API->>API: Validate TicketRequest
    API->>Model: Responses API request + classification prompt
    Model-->>API: JSON classification
    API->>API: Validate TicketAnalysis
    API->>DB: Create ticket document
    DB-->>API: Stored document
    API-->>Client: HTTP 200 + classification
```

## Components

### FastAPI application

`app/main.py` defines the health and ticket-analysis endpoints. It coordinates model inference, storage, logging, and error handling.

### Validation models

`app/models.py` constrains accepted request sizes and restricts model output to approved priority, category, and department values. This converts free-form model output into an application contract.

### AI client

`app/ai_client.py` uses the OpenAI Python SDK and Azure OpenAI-compatible `/openai/v1/` base URL. The Responses API calls the configured `ticket-classifier` deployment.

### Prompt

`app/prompts.py` defines classification rules and explicitly asks for exactly four JSON fields. The prompt keeps the model focused on a bounded operational task rather than general conversation.

### Cosmos DB persistence

`app/cosmos.py` creates a UUID and UTC timestamp, then writes the complete ticket document to the `tickets` container. The container uses `/category` as its partition key.

## Data model

A stored ticket document contains:

```json
{
  "id": "generated-uuid",
  "created_at": "UTC ISO-8601 timestamp",
  "title": "Ticket title",
  "description": "Ticket description",
  "priority": "Low | Medium | High | Critical",
  "category": "Access | Application | Hardware | Network | Security | Other",
  "department": "IT Support | Network Operations | Security Operations | Application Support",
  "summary": "AI-generated concise summary"
}
```

## Reliability and security considerations

- Invalid input is rejected by Pydantic before any Azure call.
- Model output is validated before it is returned by FastAPI.
- Azure failures are logged and returned as a generic HTTP `500` response rather than exposing secrets or provider details.
- Tests mock both external Azure calls, allowing deterministic local validation.
- Credentials remain outside source control in a local `.env` file.

## Cost controls

- GPT-5 Nano was selected for a lightweight classification workload.
- The model deployment used consumption-based serverless capacity rather than provisioned throughput.
- Cosmos DB was configured in serverless mode.
- No managed compute, AI Search, Application Insights, or multi-region replication was added.
- All resources were deleted after validation.
