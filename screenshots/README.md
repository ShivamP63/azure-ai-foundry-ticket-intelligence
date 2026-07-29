# Screenshot Evidence

The screenshots below document the completed end-to-end implementation. Personal identifiers and subscription details have been lightly redacted; no keys or connection strings are included.

## 1. Swagger ticket classification response

![Swagger ticket classification response](01-swagger-ticket-classification-response.png)

A successful `POST /tickets/analyse` request returns HTTP `200` with a structured classification containing priority, category, department, and summary.

## 2. Cosmos DB ticket document

![Cosmos DB ticket document](02-cosmos-db-ticket-document.png)

Azure Cosmos DB Data Explorer shows the persisted ticket, AI-generated classification, UUID, UTC timestamp, partition metadata, and system fields.

## 3. Foundry GPT-5 Nano deployment

![Foundry GPT-5 Nano deployment](03-foundry-gpt-5-nano-deployment.png)

Microsoft Foundry deployment details confirm the `ticket-classifier` deployment, GPT-5 Nano model, rate limits, lifecycle status, and default model guardrails.

## 4. Cosmos DB Python verification

![Cosmos DB Python verification](04-cosmos-db-python-verification.png)

A Python SDK query verifies four stored tickets and prints their priority, category, and responsible department.

## 5. Pytest validation results

![Pytest validation results](05-pytest-validation-results.png)

All automated API tests pass, covering health, successful analysis with mocked Azure dependencies, and invalid request validation.

## 6. Azure resource group overview

![Azure resource group overview](06-azure-resource-group-overview.png)

The resource group contains the Microsoft Foundry resource, Foundry project, and Azure Cosmos DB account used by the application.
