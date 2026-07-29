from unittest.mock import patch

from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_health_check() -> None:
    response = client.get("/health")

    assert response.status_code == 200
    assert response.json() == {"status": "healthy"}


@patch("app.main.save_ticket")
@patch("app.main.analyse_ticket")
def test_analyse_ticket(
    mock_analyse_ticket,
    mock_save_ticket,
) -> None:
    mock_analyse_ticket.return_value = {
        "priority": "High",
        "category": "Network",
        "department": "Network Operations",
        "summary": "Corporate VPN connection is unavailable.",
    }

    mock_save_ticket.return_value = {
        "id": "test-ticket-id",
        "title": "VPN unavailable",
        "description": "Employee cannot connect to the corporate VPN.",
        "priority": "High",
        "category": "Network",
        "department": "Network Operations",
        "summary": "Corporate VPN connection is unavailable.",
        "created_at": "2026-07-29T00:00:00+00:00",
    }

    response = client.post(
        "/tickets/analyse",
        json={
            "title": "VPN unavailable",
            "description": (
                "Employee cannot connect to the corporate VPN."
            ),
        },
    )

    assert response.status_code == 200
    assert response.json()["priority"] == "High"
    assert response.json()["category"] == "Network"

    mock_analyse_ticket.assert_called_once()
    mock_save_ticket.assert_called_once()


def test_invalid_ticket_request() -> None:
    response = client.post(
        "/tickets/analyse",
        json={
            "title": "IT",
            "description": "Too short",
        },
    )

    assert response.status_code == 422