from fastapi import FastAPI

from app.models import TicketAnalysis, TicketRequest

app = FastAPI(
    title="Azure AI Foundry Ticket Intelligence API",
    description=(
        "Classifies IT support tickets using Azure AI and stores "
        "the results in Azure Cosmos DB."
    ),
    version="1.0.0",
)


@app.get("/health")
def health_check() -> dict[str, str]:
    return {"status": "healthy"}


@app.post("/tickets/analyse", response_model=TicketAnalysis)
def analyse_ticket(ticket: TicketRequest) -> TicketAnalysis:
    """
    Temporary local response used to validate the FastAPI application.

    Azure AI integration will replace this response in the next milestone.
    """
    return TicketAnalysis(
        priority="Medium",
        category="Other",
        department="IT Support",
        summary=f"Support request received: {ticket.title}",
    )