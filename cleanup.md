# Azure Cleanup Guide

The project was designed as a short-lived portfolio environment. Deleting the resource group removes the Foundry resources, model deployment, Cosmos DB account, database, container, and stored test documents together.

## Pre-deletion checklist

Before cleanup, confirm that you have captured:

- a successful Swagger request and response
- the Foundry model deployment details
- a Cosmos DB item in Data Explorer
- Python storage-verification output
- passing pytest output
- the resource group and resource list

Never capture or publish API keys, Cosmos DB keys, full connection strings, or personal subscription identifiers.

## Delete with Azure CLI

```bash
az group delete \
  --name rg-ticket-intelligence-dev \
  --yes \
  --no-wait
```

Check deletion progress:

```bash
az group exists --name rg-ticket-intelligence-dev
```

When deletion is complete, the command returns:

```text
false
```

## Delete through Azure Portal

1. Open **Resource groups**.
2. Select `rg-ticket-intelligence-dev`.
3. Choose **Delete resource group**.
4. Enter the resource-group name when prompted.
5. Confirm deletion.

## Local cleanup

Do not commit local runtime artefacts. The repository `.gitignore` excludes:

```text
.env
.venv/
__pycache__/
.pytest_cache/
*.log
```

Deactivate the virtual environment when finished:

```bash
deactivate
```

The final project repository should retain only source code, tests, documentation, and redacted evidence.
