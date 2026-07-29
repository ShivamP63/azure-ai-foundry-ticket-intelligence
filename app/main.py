import logging

from fastapi import FastAPI, HTTPException

from app.ai_client import analyse_ticket
from app.cosmos import save_ticket
from app.models import TicketAnalysis, TicketRequest

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(name)s | %(message)s",
)

logger = logging.getLogger(__name__)

app = FastAPI(
    title="Azure AI Foundry Ticket Intelligence API",
    description=(
        "Classifies IT support tickets with GPT-5 Nano and "
        "stores results in Azure Cosmos DB."
    ),
    version="1.0.0",
)


@app.get("/health")
def health_check() -> dict[str, str]:
    return {"status": "healthy"}


@app.post("/tickets/analyse", response_model=TicketAnalysis)
def analyse(ticket: TicketRequest) -> TicketAnalysis:
    logger.info("Received support ticket: %s", ticket.title)

    try:
        result = analyse_ticket(
            ticket.title,
            ticket.description,
        )

        record = {
            "title": ticket.title,
            "description": ticket.description,
            **result,
        }

        saved_record = save_ticket(record)

        logger.info(
            "Stored ticket %s with category %s",
            saved_record["id"],
            saved_record["category"],
        )

        return TicketAnalysis(**result)

    except Exception as exc:
        logger.exception("Ticket analysis failed")
        raise HTTPException(
            status_code=500,
            detail="Ticket analysis could not be completed.",
        ) from exc