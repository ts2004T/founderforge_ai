import json
import httpx
from services.config import OPENAI_API_KEY, OPENAI_BASE_URL, OPENAI_MODEL


async def generate_structured_output(system_prompt: str, user_prompt: str, fallback: dict) -> dict:
    if not OPENAI_API_KEY:
        return fallback

    try:
        async with httpx.AsyncClient(timeout=45.0) as client:
            response = await client.post(
                f"{OPENAI_BASE_URL}/chat/completions",
                headers={"Authorization": f"Bearer {OPENAI_API_KEY}"},
                json={
                    "model": OPENAI_MODEL,
                    "messages": [
                        {"role": "system", "content": system_prompt},
                        {"role": "user", "content": user_prompt},
                    ],
                    "temperature": 0.7,
                    "response_format": {"type": "json_object"},
                },
            )
            response.raise_for_status()
            data = response.json()
            return json.loads(data["choices"][0]["message"]["content"])
    except Exception:
        return fallback
