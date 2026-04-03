# Módulo 4 — Agentes Conversacionales, Memoria y Guardrails

> Dale memoria, guardrails y presencia multicanal a tu agente.

## Contenido

| Archivo | Descripción |
|---------|-------------|
| `practicas/p01_summary_memory.py` | 💻 ConversationSummaryMemory — compresión automática del historial |
| `practicas/p02_router_intencion.py` | 💻 Router de intención con 3 rutas por conditional edge |
| `practicas/p03_output_guardrail.py` | 💻 Nodo de validación de salida con Pydantic |
| `practicas/p04_human_in_the_loop.py` | 💻 interrupt() — flujo completo de aprobación |
| `practicas/p05_whatsapp_multiusuario.py` | 💻 Dos usuarios en WhatsApp con thread_id distintos |
| `practicas/p06_telegram.py` | 💻 Agente conectado a Telegram con memoria compartida |
| `proyectos/proyecto_m4_chatbot_multicanal/main.py` | 🛠️ Chatbot Gradio + WhatsApp + Telegram con guardrails |

## Requisitos adicionales

Para las prácticas de WhatsApp y Telegram necesitas:
- Cuenta Twilio (sandbox gratuito) → `TWILIO_*` en `.env`
- Bot de Telegram → `TELEGRAM_BOT_TOKEN` en `.env`
- Ngrok para exponer el webhook local
