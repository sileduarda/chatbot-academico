# Academic Methods & Statistics Chatbot (Under Development)

## Status
🚧 **Projeto em desenvolvimento ativo**  
Este repositório contém a estrutura inicial de um chatbot acadêmico voltado para apoio em **metodologia científica, estatística aplicada e desenho experimental**. Novas funcionalidades estão sendo implementadas progressivamente.

---

## Visão Geral
O objetivo deste projeto é desenvolver uma **API backend de assistente acadêmico baseada em IA**, capaz de:

- Auxiliar na escolha de testes estatísticos e modelos
- Apoiar na construção de delineamentos experimentais
- Ajudar na interpretação de resultados estatísticos
- Gerar planos estruturados de análise de dados
- Servir como base para integração futura com aplicações web e mobile

---

## Arquitetura (MVP)
- Backend: **Python + FastAPI**
- IA: integração com **LLM API**
- Estrutura modular:
  - Intent detection (classificação de perguntas)
  - Rule-based flows (respostas determinísticas)
  - LLM fallback (respostas inteligentes)
  - Logging de conversas
  - Memória de sessão

---

## Estrutura do Projeto
```
chatbot-academico/
├── app/
│ ├── main.py
│ ├── config.py
│ ├── intents.py
│ ├── memory.py
│ ├── llm.py
│ └── logging_utils.py
├── data/
├── requirements.txt
└── .env
```
---

## Funcionalidades já implementadas
- API REST inicial com endpoints de chatbot
- Classificação básica de intenções
- Integração inicial com modelo de linguagem
- Estrutura organizada para escalabilidade
- Logging de interações

---

## Próximas etapas (roadmap)
- Persistência de dados com banco SQLite
- Interface web simples para interação com o chatbot
- Deploy do backend em ambiente cloud
- Integração com base de conhecimento acadêmica (RAG)
- Versionamento e testes automatizados

---

## Execução local
```bash
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
uvicorn app.main:app --reload
```

Acesse:
http://127.0.0.1:8000/docs

***Observação: Este projeto encontra-se em fase inicial de desenvolvimento e melhorias estruturais estão sendo implementadas continuamente.***
