import httpx
from app.config import OPENAI_API_KEY, MODEL

OPENAI_URL = "https://api.openai.com/v1/chat/completions"

async def llm_reply(messages: list[dict]) -> str:
    if not OPENAI_API_KEY:
        return "OPENAI_API_KEY não configurada no .env."

    headers = {
        "Authorization": f"Bearer {OPENAI_API_KEY}",
        "Content-Type": "application/json",
    }
    payload = {"model": MODEL, "messages": messages, "temperature": 0.4}

    async with httpx.AsyncClient(timeout=25) as client:
        r = await client.post(OPENAI_URL, headers=headers, json=payload)

    # Tratamento de erros (não derruba a API)
    if r.status_code == 401:
        return (
            "Erro 401 (Unauthorized): sua OPENAI_API_KEY é inválida, "
            "foi colada incompleta, está com espaços/aspas, ou não está sendo lida do .env."
        )
    if r.status_code == 429:
        return "Erro 429: limite/uso excedido. Tente mais tarde ou revise limites/créditos."
    if r.status_code >= 400:
        return f"Erro {r.status_code}: {r.text}"

    data = r.json()
    return data["choices"][0]["message"]["content"]
