# ⚡ Desafío M6 — Reemplaza Chroma por FAISS

> Mismo pipeline RAG, distinto vector store — mide la diferencia.

## Objetivo

Cambiar el vector store del Proyecto M6 de Chroma a FAISS y comparar:
- Velocidad de indexación
- Velocidad de búsqueda
- Calidad de los resultados

## Pasos

1. En `proyectos/proyecto_m6_rag_streamlit/main.py`, sustituye:
   ```python
   # Antes (Chroma)
   from langchain_community.vectorstores import Chroma
   vectorstore = Chroma.from_documents(docs, embeddings, persist_directory="chroma_db")

   # Después (FAISS)
   from langchain_community.vectorstores import FAISS
   vectorstore = FAISS.from_documents(docs, embeddings)
   vectorstore.save_local("faiss_index")
   ```
2. Ejecuta ambas versiones con los mismos documentos
3. Mide el tiempo de indexación con `time.time()`
4. Compara los 3 primeros resultados de la misma query

## Reflexión

- ¿Cuál es más rápido en indexación?
- ¿Cuál ocupa menos disco?
- ¿Cambian los resultados de búsqueda?
- ¿Cuándo elegirías cada uno en producción?
