# Módulo 8 — Proyecto Final del Curso

> Integra todo en un agente completo: RAG + MCP + multi-canal + memoria + guardrails.

## Contenido

| Archivo | Descripción |
|---------|-------------|
| `proyecto_final/main.py` | 🛠️ Agente completo — el proyecto de portafolio |

## Tecnologías integradas

- **LangGraph**: StateGraph + SqliteSaver + Human-in-the-Loop
- **RAG**: PyPDFLoader + Chroma + create_retriever_tool()
- **MCP**: MultiServerMCPClient + servidor FastMCP propio (SQLite CRUD)
- **Canales**: Gradio (streaming + file upload) + WhatsApp (Twilio)
- **Guardrails**: nodo de validación de entrada y salida con Pydantic
- **Visualización**: LangGraph Studio

## Checklist de entrega

- [ ] El agente indexa PDFs subidos por el usuario
- [ ] Responde preguntas sobre los documentos (RAG)
- [ ] Puede hacer operaciones CRUD en SQLite (MCP)
- [ ] Disponible en Gradio y WhatsApp
- [ ] Recuerda conversaciones entre sesiones
- [ ] Pide confirmación antes de operaciones de escritura (Human-in-the-Loop)
- [ ] README del proyecto con instrucciones de despliegue
