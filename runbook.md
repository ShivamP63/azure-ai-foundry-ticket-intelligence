# Operations Runbook

## Purpose

This runbook covers local startup, validation, common failure modes, and evidence checks for the Azure AI Foundry Ticket Intelligence application.

## Prerequisites

- Python 3.11 or later
- Azure CLI for resource inspection
- Active Microsoft Foundry model deployment
- Azure Cosmos DB for NoSQL account, database, and container
- Local `.env` file populated from `.env.example`

## Start the application

```bash
source .venv/Scripts/activate
uvicorn app.main:app --reload
```

PowerShell activation:

```powershell
.\.venv\Scripts\Activate.ps1
uvicorn app.main:app --reload
```

Confirm the health endpoint:

```bash
curl http://127.0.0.1:8000/health
```

Expected response:

```json
{"status":"healthy"}
```

## Submit a test ticket

Open `http://127.0.0.1:8000/docs`, expand `POST /tickets/analyse`, and submit:

```json
{
  "title": "VPN connection failure",
  "description": "Employee cannot connect to the corporate VPN after changing password."
}
```

A successful request returns HTTP `200` and a four-field classification.

## Run automated tests

```bash
pytest -v
```

Expected result:

```text
3 passed
```

The tests use mocks and therefore do not consume Azure model tokens or Cosmos DB requests.

## Verify Cosmos DB records

Use Azure Portal:

1. Open the Cosmos DB account.
2. Select **Data Explorer**.
3. Expand `ticket-intelligence` → `tickets` → **Items**.
4. Open an item and confirm the ticket fields and generated metadata.

A Python SDK query may also be used:

```python
items = list(
    container.query_items(
        query="SELECT * FROM c",
        enable_cross_partition_query=True,
    )
)
```

## Troubleshooting

### `404 Resource not found` from the model call

Confirm all three values match the deployment:

- `AZURE_OPENAI_ENDPOINT` is the Azure OpenAI resource endpoint, not the Foundry project endpoint.
- `AZURE_OPENAI_DEPLOYMENT_NAME` exactly matches the deployed model name.
- The deployment belongs to the resource represented by the endpoint and key.

The correct endpoint format is:

```text
https://RESOURCE-NAME.openai.azure.com
```

Do not place the full `/responses` URL in `.env`; the client builds the API path.

### `api-version query parameter is not allowed when using /v1 path`

Use the OpenAI `OpenAI` client with the Responses API as implemented in `app/ai_client.py`. Do not combine the `/openai/v1/` route with the legacy `AzureOpenAI(..., api_version=...)` pattern.

### Cosmos partition-key path becomes `C:/Program Files/Git/category`

Git Bash can rewrite `/category` as a Windows path. Create the container from PowerShell:

```powershell
az cosmosdb sql container create `
  --account-name cosmos-ticket-intelligence-dev `
  --resource-group rg-ticket-intelligence-dev `
  --database-name ticket-intelligence `
  --name tickets `
  --partition-key-path "/category"
```

### HTTP `422 Unprocessable Entity`

Check the request constraints:

- title length: 3–150 characters
- description length: 10–2,000 characters

### HTTP `500 Ticket analysis could not be completed`

Review the Uvicorn terminal log. Common causes include missing environment variables, an invalid key, deployment quota, network connectivity, or Cosmos DB access failure.

## Stop the application

Press `Ctrl+C` in the terminal running Uvicorn.

## Decommissioning

After final validation and screenshot capture, follow [cleanup.md](cleanup.md) to delete the resource group.
