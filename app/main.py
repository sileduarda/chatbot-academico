from fastapi import FastAPI
from pydantic import BaseModel, Field
from fastapi.middleware.cors import CORSMiddleware

from app.intents import detect_intent
from app.memory import ConversationMemory
from app.llm import llm_reply
from app.logging_utils import log_turn
from app.config import LOG_PATH

app = FastAPI(title="Academic Chatbot API (MVP)")

# CORS (para futuramente conectar um site)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],   # em produção, troque pelo domínio do seu frontend
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

memory = ConversationMemory(max_turns=10)

class ChatRequest(BaseModel):
    session_id: str = Field(..., description="ID fixo por conversa")
    user_message: str = Field(..., description="Mensagem do usuário")

class ChatResponse(BaseModel):
    session_id: str
    intent: str
    answer: str

class PlanRequest(BaseModel):
    research_question: str
    response_variable: str
    predictors: str
    design_notes: str = ""

def rules_answer(intent: str) -> str | None:
    if intent == "choose_test":
        return (
            "Pra eu indicar teste/modelo, responda:\n"
            "1) Variável resposta: contínua / contagem / binária / categórica?\n"
            "2) Quantos grupos?\n"
            "3) Independente ou medidas repetidas?\n"
            "4) Objetivo: comparar, prever, explicar associação?\n"
            "5) n aproximado por grupo?"
        )
    if intent == "experimental_design":
        return (
            "Vamos fechar seu delineamento. Me diga:\n"
            "1) pergunta de pesquisa\n"
            "2) unidade amostral\n"
            "3) fatores e níveis\n"
            "4) variável resposta\n"
            "5) medidas repetidas? quantos tempos?"
        )
    if intent == "results_interpretation":
        return (
            "Cole o output (estimativa, p, IC, efeito) e descreva o contraste.\n"
            "Eu devolvo interpretação + o que NÃO pode afirmar + frase pronta."
        )
    return None

@app.post("/chat", response_model=ChatResponse)
async def chat(req: ChatRequest):
    intent = detect_intent(req.user_message)
    memory.add(req.session_id, "user", req.user_message)

    rule = rules_answer(intent)
    if rule:
        answer = rule
    else:
        system = {
            "role": "system",
            "content": (
                "Você é um assistente acadêmico de estatística e desenho experimental. "
                "Faça perguntas diagnósticas antes de recomendar testes/modelos. "
                "Responda em bullets e checklists quando fizer sentido. "
                "Não invente dados e não afirme causalidade sem delineamento."
            )
        }
        messages = [system] + memory.get(req.session_id)
        answer = await llm_reply(messages)

    memory.add(req.session_id, "assistant", answer)

    log_turn(LOG_PATH, {
        "session_id": req.session_id,
        "intent": intent,
        "user_message": req.user_message,
        "assistant_answer": answer,
    })

    return ChatResponse(session_id=req.session_id, intent=intent, answer=answer)


@app.post("/analysis-plan")
async def analysis_plan(req: PlanRequest):
    system = {
        "role": "system",
        "content": (
            "Você é um assistente acadêmico especialista em desenho experimental e estatística. "
            "Crie um plano de análise estruturado e conciso."
        )
    }

    user_prompt = {
        "role": "user",
        "content": (
            f"Pergunta de pesquisa: {req.research_question}\n"
            f"Variável resposta: {req.response_variable}\n"
            f"Preditores: {req.predictors}\n"
            f"Notas do delineamento: {req.design_notes}\n"
            "Gere:\n"
            "1) preparação de dados\n"
            "2) análise exploratória\n"
            "3) modelo/teste sugerido\n"
            "4) pressupostos e diagnósticos\n"
            "5) como reportar resultados"
        )
    }

    answer = await llm_reply([system, user_prompt])
    return {"analysis_plan": answer}

@app.get("/health")
def health():
    return {"status": "ok"}
