"""Microsoft Foundry / Azure OpenAI integration."""

import json
import os
from typing import Any

from dotenv import load_dotenv
from openai import OpenAI

from app.prompts import SYSTEM_PROMPT, build_ticket_prompt

load_dotenv()


def _required_setting(name: str) -> str:
    """Return a required environment variable or raise a clear error."""
    value = os.getenv(name)
    if not value:
        raise RuntimeError(f"Missing required environment variable: {name}")
    return value


def analyse_ticket(title: str, description: str) -> dict[str, Any]:
    """Classify a support ticket with the configured Foundry deployment."""
    endpoint = _required_setting("AZURE_OPENAI_ENDPOINT").rstrip("/")
    deployment = _required_setting("AZURE_OPENAI_DEPLOYMENT_NAME")

    client = OpenAI(
        api_key=_required_setting("AZURE_OPENAI_API_KEY"),
        base_url=f"{endpoint}/openai/v1/",
    )

    response = client.responses.create(
        model=deployment,
        input=[
            {"role": "system", "content": SYSTEM_PROMPT},
            {
                "role": "user",
                "content": build_ticket_prompt(title, description),
            },
        ],
    )

    if not response.output_text:
        raise RuntimeError("The model returned an empty response.")

    return json.loads(response.output_text)
