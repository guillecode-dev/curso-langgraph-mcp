# ⚡ Desafío M7 — Agrega un segundo servidor MCP al agente

> Extiende el Proyecto M7 conectando un servidor MCP adicional.

## Objetivo

Conectar el agente del Proyecto M7 a un segundo servidor MCP (ej. búsqueda web)
usando `MultiServerMCPClient` con dos servidores simultáneos.

## Pasos sugeridos

1. Elige un servidor MCP adicional de [Smithery.ai](https://smithery.ai) o [mcp.so](https://mcp.so)
   - Opciones: `mcp-server-brave-search`, `mcp-server-duckduckgo`, `mcp-server-github`
2. Agrega el segundo servidor a `MultiServerMCPClient` en el Proyecto M7
3. Verifica que el agente puede usar tools de ambos servidores en la misma sesión

## Reflexión

- ¿El agente decide correctamente qué servidor usar para cada tipo de pregunta?
- ¿Hay conflictos de nombres entre tools de distintos servidores?
