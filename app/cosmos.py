"""Azure Cosmos DB persistence helpers."""

import os
import uuid
from datetime import UTC, datetime
from typing import Any

from azure.cosmos import CosmosClient
from dotenv import load_dotenv

load_dotenv()


def _required_setting(name: str) -> str:
    """Return a required environment variable or raise a clear error."""
    value = os.getenv(name)
    if not value:
        raise RuntimeError(f"Missing required environment variable: {name}")
    return value


def save_ticket(ticket: dict[str, Any]) -> dict[str, Any]:
    """Create and persist a ticket document, then return it."""
    client = CosmosClient(
        _required_setting("COSMOS_ENDPOINT"),
        credential=_required_setting("COSMOS_KEY"),
    )
    database = client.get_database_client(
        _required_setting("COSMOS_DATABASE_NAME")
    )
    container = database.get_container_client(
        _required_setting("COSMOS_CONTAINER_NAME")
    )

    document = {
        "id": str(uuid.uuid4()),
        "created_at": datetime.now(UTC).isoformat(),
        **ticket,
    }

    container.create_item(document)
    return document
