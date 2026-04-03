# Módulo 7 — MCP: Usar y Crear Servidores

> Usa herramientas del ecosistema MCP y crea tu propio servidor.

## Contenido

| Archivo | Descripción |
|---------|-------------|
| `practicas/p01_mcp_filesystem.py` | 💻 Carga servidor MCP filesystem y lista archivos desde el agente |
| `practicas/p02_fastmcp_agente.py` | 💻 Conecta tu servidor FastMCP a un agente LangGraph |
| `proyectos/mcp_a_servidor_sqlite/server.py` | 🛠️ Proyecto MCP A: servidor CRUD SQLite con FastMCP |
| `proyectos/mcp_b_wrapper_openmeteo/server.py` | 🛠️ Proyecto MCP B: wrapper de API OpenMeteo con FastMCP |
| `proyectos/proyecto_m7_agente_mcp/main.py` | 🛠️ Agente LangGraph con servidor MCP propio |
| `desafios/DESAFIO.md` | ⚡ Desafío: agrega un segundo servidor MCP al agente |

## Ejecutar un servidor FastMCP

```bash
uv run modulo_07_mcp/proyectos/mcp_a_servidor_sqlite/server.py
```

## Probar con Claude Desktop

Agrega tu servidor a `~/Library/Application Support/Claude/claude_desktop_config.json` (macOS)
o `%APPDATA%\Claude\claude_desktop_config.json` (Windows).
