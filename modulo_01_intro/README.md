# Módulo 1 — Introducción, Entorno y LLMs

> Configura tu entorno, elige tu proveedor de LLM y escribe tus primeras líneas de código que hablan con una IA real.

## Contenido

| Archivo | Descripción |
|---------|-------------|
| `practicas/p01_hola_mundo_sdk.py` | 💻 Práctica: hola mundo con SDK nativo (sin LangChain) |
| `practicas/p02_hola_mundo_langchain.py` | 💻 Práctica: hola mundo con LangChain |
| `proyectos/m1a_sin_langchain/main.py` | 🛠️ Mini-Proyecto: llamada directa al LLM |
| `proyectos/m1b_con_langchain/main.py` | 🛠️ Mini-Proyecto: chain LCEL básica |

## Setup inicial

```bash
# 1. Instala uv si no lo tienes
pip install uv

# 2. Crea el entorno virtual e instala dependencias
uv sync

# 3. Configura tus variables de entorno
cp .env.example .env
# Edita .env con tu API key

# 4. Configura tu proveedor de LLM
cp config.yaml.example config.yaml
# Edita config.yaml para elegir provider y model
```

## Ejecutar prácticas

```bash
uv run modulo_01_intro/practicas/p01_hola_mundo_sdk.py
uv run modulo_01_intro/practicas/p02_hola_mundo_langchain.py
```
