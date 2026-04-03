# Módulo 6 — RAG: Agentes con Conocimiento Externo

> Conecta tu agente a documentos propios mediante RAG.

## Contenido

| Archivo | Descripción |
|---------|-------------|
| `practicas/p01_document_loaders.py` | 💻 Carga un PDF y un sitio web, imprime page_content y metadata |
| `practicas/p02_text_splitter.py` | 💻 Divide el mismo PDF con chunk_size 200 y 800 — compara |
| `practicas/p03_embeddings.py` | 💻 Embeddings de 5 frases + similitud coseno en tabla Rich |
| `practicas/p04_vector_stores.py` | 💻 similarity_search() vs max_marginal_relevance_search() |
| `practicas/p05_retrievers.py` | 💻 MultiQueryRetriever + ContextualCompressionRetriever |
| `practicas/p06_corrective_rag.py` | 💻 Nodo de grading que descarta chunks con score bajo |
| `proyectos/proyecto_m6_rag_streamlit/main.py` | 🛠️ Agente RAG sobre documentos propios + Streamlit |
| `desafios/DESAFIO.md` | ⚡ Desafío: reemplaza Chroma por FAISS |

## Notas

- Los embeddings locales (`HuggingFaceEmbeddings`) se descargan la primera vez (~90MB)
- La base de datos Chroma persiste en `chroma_db/` (ignorada por .gitignore)
- Agrega tus PDFs de prueba localmente; no se suben al repositorio
