# ⚡ Desafío M3 — Cambia el LLM: de Groq a Gemini

> Una línea en `config.yaml` — observa la diferencia en LangGraph Studio.

## Objetivo

Cambiar el proveedor de LLM del Proyecto M3 sin tocar ningún archivo Python.

## Pasos

1. Abre `config.yaml` en la raíz del repositorio
2. Cambia `provider: "groq"` → `provider: "gemini"`
3. Cambia el modelo según el proveedor:
   ```yaml
   llm:
     provider: "gemini"
     model: "gemini-2.0-flash"
     temperature: 0.7
   ```
4. Ejecuta el mismo `proyecto_m3_agente_memoria/main.py`
5. Abre LangGraph Studio y observa la ejecución

## Preguntas para reflexionar

- ¿Cambia la velocidad de respuesta?
- ¿Cambia el estilo o longitud de las respuestas?
- ¿El agente sigue recordando las conversaciones anteriores?
- ¿Por qué el agente puede cambiar de LLM sin que cambie la memoria?

## Solución esperada

El agente funciona exactamente igual con cualquier proveedor. La memoria
está en `SqliteSaver` (SQLite), no en el LLM. El patrón `get_llm()` abstrae
completamente el proveedor del resto del código.
