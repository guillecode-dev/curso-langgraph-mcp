# Agentes de IA con LangGraph y MCP

Repositorio oficial del curso de Udemy **"Agentes de IA con LangGraph y MCP"**.

> Construye agentes de IA reales con LangGraph 2.0, RAG, servidores MCP propios, memoria persistente y multi-canal — en 22 horas de práctica desde cero.

---

## Inicio rápido

```bash
# 1. Clona el repositorio
git clone https://github.com/guillecode-dev/curso-langgraph-mcp.git
cd curso-langgraph-mcp

# 2. Instala uv (gestor de paquetes moderno)
pip install uv

# 3. Crea el entorno virtual e instala todas las dependencias
uv sync

# 4. Configura tus API keys
cp .env.example .env
# → Abre .env y agrega al menos una clave: GROQ_API_KEY (gratis en console.groq.com)

# 5. Elige tu proveedor de LLM
cp config.yaml.example config.yaml
# → El valor por defecto es Groq + llama-3.3-70b-versatile (gratis)
```

**¡Listo!** Puedes ejecutar cualquier práctica o proyecto desde la raíz:

```bash
uv run modulo_01_intro/practicas/p01_hola_mundo_sdk.py
```

---

## Mapa del curso

| # | Módulo | Prácticas | Proyecto | Desafío |
|---|--------|-----------|----------|---------|
| M1 | [Introducción, Entorno y LLMs](modulo_01_intro/) | 2 | Mini-Proy. M1a + M1b | — |
| M2 | [Fundamentos de LangChain](modulo_02_langchain/) | 6 | Mini-Proy. M2 | — |
| M3 | [LangGraph — Grafos, Estado y Persistencia](modulo_03_langgraph/) | 5 | Agente con memoria | ⚡ Cambio de LLM |
| M4 | [Agentes Conversacionales, Memoria y Guardrails](modulo_04_conversacional/) | 6 | Chatbot multi-canal | — |
| M5 | [ReAct — Razonamiento y Acción](modulo_05_react/) | 3 | Agente Investigador | ⚡ Reflexion |
| M6 | [RAG — Conocimiento Externo](modulo_06_rag/) | 6 | RAG + Streamlit | ⚡ Chroma → FAISS |
| M7 | [MCP — Usar y Crear Servidores](modulo_07_mcp/) | 2 | Agente MCP + 2 servidores | ⚡ 2º servidor MCP |
| M8 | [Proyecto Final](modulo_08_proyecto_final/) | — | RAG + MCP + multi-canal | — |

---

## Estructura del repositorio

```
curso-langgraph-mcp/
├── shared/                          # 🔧 Código compartido en todo el curso
│   ├── llm_factory.py               #    get_llm() — patrón factory del curso
│   └── __init__.py
├── config.yaml.example              # ⚙️  Plantilla de configuración del LLM
├── .env.example                     # 🔑 Plantilla de API keys
├── pyproject.toml                   # 📦 Dependencias (instala con uv sync)
│
├── modulo_01_intro/
│   ├── practicas/                   # 💻 p01_hola_mundo_sdk.py, p02_hola_mundo_langchain.py
│   └── proyectos/                   # 🛠️ m1a_sin_langchain/, m1b_con_langchain/
│
├── modulo_02_langchain/
│   ├── practicas/                   # 💻 p01 – p06 (mensajes, prompts, parsers, tools...)
│   └── proyectos/                   # 🛠️ mini_proyecto_m2/ (chain búsqueda web)
│
├── modulo_03_langgraph/
│   ├── practicas/                   # 💻 p01 – p05 (grafos, Studio, estado, persistencia, streaming)
│   ├── proyectos/                   # 🛠️ proyecto_m3_agente_memoria/
│   └── desafios/                    # ⚡ DESAFIO.md
│
├── modulo_04_conversacional/
│   ├── practicas/                   # 💻 p01 – p06 (memoria, router, guardrails, WhatsApp, Telegram)
│   └── proyectos/                   # 🛠️ proyecto_m4_chatbot_multicanal/
│
├── modulo_05_react/
│   ├── practicas/                   # 💻 p01 – p03 (ReAct, Plan-Execute, API tool)
│   ├── proyectos/                   # 🛠️ proyecto_m5_investigador/
│   └── desafios/                    # ⚡ DESAFIO.md (patrón Reflexion)
│
├── modulo_06_rag/
│   ├── practicas/                   # 💻 p01 – p06 (loaders, splitters, embeddings, vectorstores, RAG)
│   ├── proyectos/                   # 🛠️ proyecto_m6_rag_streamlit/
│   └── desafios/                    # ⚡ DESAFIO.md (Chroma → FAISS)
│
├── modulo_07_mcp/
│   ├── practicas/                   # 💻 p01 – p02 (consumir MCP, FastMCP + agente)
│   ├── proyectos/
│   │   ├── mcp_a_servidor_sqlite/   # 🛠️ Servidor CRUD SQLite con FastMCP
│   │   ├── mcp_b_wrapper_openmeteo/ # 🛠️ Wrapper API OpenMeteo con FastMCP
│   │   └── proyecto_m7_agente_mcp/  # 🛠️ Agente LangGraph con servidor MCP propio
│   └── desafios/                    # ⚡ DESAFIO.md (2º servidor MCP)
│
└── modulo_08_proyecto_final/
    ├── proyecto_final/              # 🛠️ Proyecto integrador completo
    └── README.md
```

---

## Stack del curso

| Categoría | Herramienta |
|-----------|-------------|
| IDE | Cursor |
| LLM (gratis) | Groq (`llama-3.3-70b-versatile`) · Gemini (`gemini-2.0-flash`) |
| LLM (pago) | OpenAI (`gpt-4o-mini`) |
| Framework principal | LangGraph 2.0 |
| Framework base | LangChain |
| Visualización | LangGraph Studio |
| Persistencia | SqliteSaver (dev) · PostgresSaver (prod) |
| Embeddings | HuggingFaceEmbeddings (local) · GoogleGenerativeAIEmbeddings |
| Vector Store | Chroma · FAISS |
| MCP (consumo) | langchain-mcp-adapters |
| MCP (creación) | FastMCP |
| Canales | Gradio · Streamlit · Twilio WhatsApp · Telegram |
| Gestión de paquetes | uv |

---

## Leyenda

| Icono | Tipo |
|-------|------|
| 💻 | Práctica guiada (naranja en el temario) |
| 🛠️ | Proyecto integrador (celeste en el temario) |
| ⚡ | Desafío opcional (morado en el temario) |

---

## Licencia

MIT — puedes usar el código en tus proyectos personales y profesionales.
