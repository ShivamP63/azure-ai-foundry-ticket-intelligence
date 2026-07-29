import os
import uuid
from datetime import datetime, UTC

from dotenv import load_dotenv
from azure.cosmos import CosmosClient

load_dotenv()

client = CosmosClient(
    os.getenv("COSMOS_ENDPOINT"),
    credential=os.getenv("COSMOS_KEY"),
)

database = client.get_database_client(
    os.getenv("COSMOS_DATABASE_NAME")
)

container = database.get_container_client(
    os.getenv("COSMOS_CONTAINER_NAME")
)


def save_ticket(ticket: dict):

    document = {
        "id": str(uuid.uuid4()),
        "created_at": datetime.now(UTC).isoformat(),
        **ticket,
    }

    container.create_item(document)

    return document