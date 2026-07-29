import json
import os

from dotenv import load_dotenv
from openai import OpenAI

from app.prompts import SYSTEM_PROMPT, build_ticket_prompt

load_dotenv()

client = OpenAI(
    api_key=os.getenv("AZURE_OPENAI_API_KEY"),
    base_url=f"{os.getenv('AZURE_OPENAI_ENDPOINT').rstrip('/')}/openai/v1/",
)

DEPLOYMENT = os.getenv("AZURE_OPENAI_DEPLOYMENT_NAME")


def analyse_ticket(title: str, description: str) -> dict:
    response = client.responses.create(
        model=DEPLOYMENT,
        input=[
            {
                "role": "system",
                "content": SYSTEM_PROMPT,
            },
            {
                "role": "user",
                "content": build_ticket_prompt(title, description),
            },
        ],
    )

    text = response.output_text
    return json.loads(text)