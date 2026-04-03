"""
Patrón factory para instanciar el LLM configurado en config.yaml.
Este módulo es el corazón del curso: get_llm() se usa en todos los proyectos.
"""

import yaml
from pathlib import Path
from langchain_core.language_models import BaseChatModel


def get_llm(config_path: str = "config.yaml") -> BaseChatModel:
    """
    Lee config.yaml y devuelve el LLM configurado.
    Cambia de proveedor con una sola línea en config.yaml.

    Uso:
        from shared import get_llm
        llm = get_llm()
    """
    config_file = Path(config_path)
    if not config_file.exists():
        raise FileNotFoundError(
            f"No se encontró {config_path}. "
            "Copia config.yaml.example como config.yaml y configura tu proveedor."
        )

    with open(config_file) as f:
        config = yaml.safe_load(f)

    provider = config["llm"]["provider"].lower()
    model = config["llm"]["model"]
    temperature = config["llm"].get("temperature", 0.7)

    if provider == "groq":
        from langchain_groq import ChatGroq
        return ChatGroq(model=model, temperature=temperature)

    elif provider == "gemini":
        from langchain_google_genai import ChatGoogleGenerativeAI
        return ChatGoogleGenerativeAI(model=model, temperature=temperature)

    elif provider == "openai":
        from langchain_openai import ChatOpenAI
        return ChatOpenAI(model=model, temperature=temperature)

    else:
        raise ValueError(
            f"Proveedor '{provider}' no reconocido. "
            "Opciones válidas: 'groq', 'gemini', 'openai'."
        )
