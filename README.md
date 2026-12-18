# Sabino Financial Education Automation

**Educação financeira | Inteligência artificial | Automação multicanal**

Projeto de portfólio desenvolvido por Rogério Augusto Sabino, derivado do MVP [INNA AI Copilot Multichannel](https://github.com/Rogerio5/inna-ai-copilot-multichannel).

![Python](https://img.shields.io/badge/Python-3776AB?logo=python&logoColor=white) ![n8n](https://img.shields.io/badge/n8n-automation-EA4B71) ![Status](https://img.shields.io/badge/status-em%20homologação-orange)

## Visão geral

Assistente educacional para explicar orçamento, reserva de emergência, Selic, CDI e planejamento financeiro com exemplos fictícios. A proposta integra canais de atendimento e um agente de IA, reduzindo tarefas repetitivas.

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
 I --> D[Base de conhecimento]
```

## Galeria de demonstrações

As imagens abaixo foram recuperadas do projeto de origem. São registros históricos, não comprovação de homologação independente desta versão.

### Identidade visual e arquitetura

<img src="assets/Inna_Bot_Ruiva.png" alt="Identidade visual INNA" width="260">

![Arquitetura original](assets/arquitetura-inna-ai-copilot.png)

### Automação n8n

![Painel n8n](assets/print-n8n.png)

### Telegram

![Workflow Telegram](assets/fluxo-telegram.png)

![Demonstração Telegram](assets/demo-telegram.png)

### Gmail

![Workflow Gmail](assets/fluxo-gmail.png)

![Demonstração Gmail](assets/demo-gmail.png)

### Integração webhook e API

![Workflow webhook](assets/fluxo-webhook-api.png)

### Agente financeiro e interface

![Demonstração do agente](assets/demo-agente.png)

![Interface Streamlit](assets/print-streamlit.png)

## Tecnologias

[Python](https://www.python.org/) · [n8n](https://n8n.io/) · [Telegram Bot API](https://core.telegram.org/bots/api) · [Gmail API](https://developers.google.com/gmail/api) · [FastAPI](https://fastapi.tiangolo.com/) · [Streamlit](https://streamlit.io/) · [Gemini](https://ai.google.dev/)

## Organização atual

| Pasta | Conteúdo |
|---|---|
| [src](src/) | Agente, prompts, integração Gemini e utilitários |
| [data](data/) | Glossário, dicas e produtos financeiros |
| [assets](assets/) | Dez imagens originais |
| [docs](docs/) | Documentação e evidências |
| [tests](tests/) | Estrutura inicial de testes |

## Preparação do ambiente

```bash
git clone https://github.com/Rogerio5/Sabino-Financial-Education-Automation.git
cd Sabino-Financial-Education-Automation
python -m venv .venv
python -m pip install -r requirements.txt
```

Ative o ambiente virtual antes de instalar as dependências. Não publique chaves de API, tokens ou dados pessoais. A execução completa ainda depende da migração dos componentes e da configuração das integrações.

## Roadmap

- [x] Recuperar imagens e código inicial
- [x] Organizar galeria de demonstrações
- [ ] Migrar e revisar API e interface Streamlit
- [ ] Revisar e importar workflows n8n
- [ ] Implementar testes automatizados
- [ ] Homologar integrações e registrar evidências
- [ ] Publicar versão V1.0.0

## Escopo

Conteúdo exclusivamente educacional, sem recomendações personalizadas de investimento. Os fluxos foram demonstrados no projeto original; a execução independente ainda não foi homologada.

## Autor e licença

**Rogério Augusto Sabino** — [GitHub](https://github.com/Rogerio5) · [LinkedIn](https://www.linkedin.com/in/rogerio-augusto-sabino/)

Consulte a [licença](LICENSE).
