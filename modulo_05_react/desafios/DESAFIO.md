# ⚡ Desafío M5 — Agrega el patrón Reflexion al Investigador

> Extiende el Proyecto M5 con un nodo de auto-crítica antes del output final.

## Objetivo

Agregar un nodo `revisar` al grafo del Proyecto M5 que:
1. Recibe el reporte generado por el ejecutor
2. Lo critica con el LLM: "¿Qué le falta a este reporte? ¿Qué es impreciso?"
3. Si la crítica es significativa, vuelve a ejecutar una búsqueda adicional
4. Si el reporte es satisfactorio, lo finaliza

## Pasos sugeridos

1. Abre `proyectos/proyecto_m5_investigador/main.py`
2. Agrega un nodo `revisar` que invoca al LLM con el reporte como input
3. Agrega una conditional edge: `revisar → ejecutar | END`
4. Limita el ciclo con un contador de revisiones para evitar loops infinitos

## Concepto clave

El patrón **Reflexion** es: generación → crítica → revisión en loop.
Es la base de los agentes que "piensan sobre su propio trabajo".
