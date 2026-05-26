# RAG Knowledge Graph — LLM Knowledge Assistant

A collection of experiments building knowledge graph-enhanced retrieval-augmented generation (RAG) systems. The project explores how graph databases and vector stores can improve LLM context retrieval compared to naive chunked-text RAG.

## Subprojects

### [`knowledge-graph-neo4j/`](Knowledge-Graph-for-RAG-using-Neo4j/)
The most complete implementation. Ingests documents, extracts entities and relationships via LLM, stores them in a Neo4j graph database, then answers queries by traversing the graph and augmenting the LLM prompt with relevant subgraphs.

**Tech:** Python, Neo4j, LangChain, OpenAI GPT-4, Poetry

> Base architecture adapted from [homayounsr's GraphRAG implementation](https://github.com/homayounsr/Knowledge-Graph-for-RAG-using-Neo4j) with significant extensions to the query pipeline and entity extraction. See that repo and the associated [Medium article](https://medium.com/@homayounsr/knowledge-graph-for-rag-using-neo4j-and-langchain-0b6fc07bded8) for the original approach.

---

### [`knowledge-graph-v1/`](knowledge_graphv1/)
Earlier notebook-based experiments comparing graph construction approaches: automated extraction vs. manual annotation. Good starting point for understanding the problem space.

**Tech:** Python, Jupyter, OpenAI, basic graph construction

---

### [`exp-knowledge-assistant/`](exp_Knowledge_Assistant/)
The most recent experiment — a document query assistant backed by Weaviate (vector store) with a graph overlay for relationship queries. Includes design documents (Excalidraw diagrams, architecture notes) in `docs/`.

**Tech:** Python, Weaviate, OpenAI, Anthropic Claude, Arize Phoenix (tracing)

---

## Design Documents

See [`docs/`](exp_Knowledge_Assistant/docs/) for architecture diagrams, the original MVP spec, and notes on embedding model fine-tuning and LSTM experiments.

## Setup

Each subproject manages its own dependencies:

**knowledge-graph-neo4j** (Poetry):
```bash
cd Knowledge-Graph-for-RAG-using-Neo4j
poetry install
cp .env.example .env   # fill in your keys
poetry run python main.py
```

**knowledge-graph-v1** (pip):
```bash
cd knowledge_graphv1
pip install openai langchain neo4j
cp .env.example .env
jupyter notebook
```

**exp-knowledge-assistant** (pip):
```bash
cd exp_Knowledge_Assistant
pip install -r requirements.txt   # if present, else see imports in src/
cp src/processors/.env.example src/processors/.env
```

## Environment Variables

Copy `.env.example` to `.env` in each subproject and fill in:

```
OPENAI_API_KEY=sk-proj-...
NEO4J_URI=neo4j+s://your-instance.databases.neo4j.io
NEO4J_PASSWORD=...
LLAMA_CLOUD_API_KEY=llx-...       # knowledge_graphv1 only
ANTHROPIC_API_KEY=sk-ant-...      # exp_Knowledge_Assistant only
PHOENIX_API_KEY=...               # exp_Knowledge_Assistant only
```

## Status

Active research / work in progress. The three subprojects represent an iterative progression toward a production-ready knowledge assistant. `exp-knowledge-assistant` is the current focus.
