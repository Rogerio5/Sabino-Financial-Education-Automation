# Sabino Financial Education Automation

[English](README.en.md)

Projeto de portfólio de educação financeira e automação multicanal, derivado do MVP do [INNA AI Copilot Multichannel](https://github.com/Rogerio5/inna-ai-copilot-multichannel).

## Objetivo
Automatizar respostas educacionais sobre orçamento, reserva de emergência, Selic, CDI e planejamento financeiro usando dados fictícios.

## Arquitetura proposta
```mermaid
flowchart LR
 T[Telegram] --> N[n8n]
 G[Gmail] --> N
 W[Webhook] --> N
 N --> A[FastAPI]
 S[Streamlit] --> A
 A --> I[Agente de IA]
 I --> M[Gemini ou Mock Mode]
```

## Tecnologias
[n8n](https://n8n.io/) · [Telegram](https://core.telegram.org/bots/api) · [Gmail](https://developers.google.com/gmail/api) · [Python](https://www.python.org/) · [FastAPI](https://fastapi.tiangolo.com/) · [Streamlit](https://streamlit.io/) · [Gemini](https://ai.google.dev/)

## Estado
Migração seletiva em preparação. Os fluxos foram demonstrados no projeto de origem; a execução independente ainda não foi homologada. Conteúdo educacional, sem recomendações personalizadas de investimento.

Autor: Rogério Augusto Sabino.
