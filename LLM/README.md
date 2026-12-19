# Language Models and LLM Applications

The lessons in this folder move from language-model foundations to the systems built around them. You can follow them in order or jump to a topic; each lesson links to its explanation and any related code.

## Lessons

### Foundations

1. [Fine-tuning with LoRA](01-fine-tuning-with-lora/README.md)
2. [NLP Foundations and Vector Spaces](02-nlp-foundations-and-vector-spaces/README.md)
3. [Probabilistic NLP and Sequence Models](03-probabilistic-nlp-and-sequence-models/README.md)
4. [Attention and Transformers](04-attention-and-transformers/README.md)
5. [Small Language Models and Quantization](05-small-language-models-and-quantization/README.md)
6. [LangChain and Workflow Frameworks](06-langchain-and-workflow-frameworks/README.md)

### Working with language models

7. [LLM Fundamentals](07-llm-fundamentals/README.md)
8. [Tokens and Context Windows](08-tokens-and-context-window/README.md)
9. [Prompt Engineering](09-prompt-engineering/README.md) covers ten techniques with examples.
10. [Structured Outputs](10-structured-outputs/README.md) demonstrates ten ways to shape model responses.

### Retrieval

11. [Embeddings](11-embeddings/README.md)
12. [Vector Databases](12-vector-databases/README.md)
13. [RAG Pipelines](13-rag-pipelines/README.md)
14. [Chunking Strategies](14-chunking-strategies/README.md)
15. [Reranking](15-reranking/README.md)

### Agents and tools

16. [Tool Calling](16-tool-calling/README.md)
17. [MCP Protocol](17-mcp-protocol/README.md)
18. [ReAct Agent Loop](18-react-agent-loop/README.md)
19. [Planning and Reflection](19-planning-and-reflection/README.md)
20. [Agent Memory](20-agent-memory/README.md)
21. [Multi-Agent Systems](21-multi-agent-systems/README.md) introduces supervisor, hand-off, and blackboard patterns.
   The [CrewAI lesson](21-multi-agent-systems/crewai/README.md) looks at agents, tasks, crews, and sequential versus hierarchical workflows.
22. [Agent Orchestration](22-agent-orchestration/README.md)

### Building dependable applications

23. [Guardrails](23-guardrails/README.md)
24. [Evals](24-evals/README.md)
25. [Observability and Tracing](25-observability-and-tracing/README.md)

## Running the examples

The earlier lessons can be run together from the repository root:

```bash
python LLM/run_concepts.py
```

The runner saves each lesson's console output and errors under `LLM/outputs/` and writes a summary there. It runs concept 05 in offline mode so model weights are not downloaded automatically. The vector database examples also keep their generated files in that output directory.

The agent examples use a shared telecom-support scenario and run offline by default. Their runner is:

```bash
python LLM/run_agent_concepts.py
```

It saves run logs and a summary under `LLM/outputs/`. The evaluation example has saved, regular, and intentionally buggy runs; the buggy run is expected to fail its regression gate. The shared demo tools and model adapters are in [`common.py`](common.py). The CrewAI example has separate setup instructions in its [lesson README](21-multi-agent-systems/crewai/README.md).

The prompt-engineering and structured-output examples each contain ten small examples. Run their scripts from their lesson folders:

```bash
python LLM/09-prompt-engineering/prompt_engineering.py
python LLM/10-structured-outputs/structured_outputs.py
```

## A way to use the lessons

Read the explanation, run the example when one is available, and then try the exercise in your own words or code. Pay attention to what the example assumes and where it would need more care in a real application.

## If you are using an older folder layout

The concepts were renumbered when the learning path was reorganized. This table maps the previous numbers to the current ones.

| Previous number | Current number | Concept |
|---|---|---|
| 20 | 01 | Fine-tuning with LoRA |
| 21 | 02 | NLP Foundations and Vector Spaces |
| 22 | 03 | Probabilistic NLP and Sequence Models |
| 23 | 04 | Attention and Transformers |
| 24 | 05 | Small Language Models and Quantization |
| 25 | 06 | LangChain and Workflow Frameworks |
| 01 | 07 | LLM Fundamentals |
| 02 | 08 | Tokens and Context Window |
| 03 | 09 | Prompt Engineering |
| 04 | 10 | Structured Outputs |
| 05 | 11 | Embeddings |
| 06 | 12 | Vector Databases |
| 07 | 13 | RAG Pipelines |
| 08 | 14 | Chunking Strategies |
| 09 | 15 | Reranking |
| 10 | 16 | Tool Calling |
| 11 | 17 | MCP Protocol |
| 12 | 18 | ReAct Agent Loop |
| 13 | 19 | Planning and Reflection |
| 14 | 20 | Agent Memory |
| 15 | 21 | Multi-Agent Systems |
| 16 | 22 | Agent Orchestration |
| 17 | 23 | Guardrails |
| 18 | 24 | Evals |
| 19 | 25 | Observability and Tracing |
