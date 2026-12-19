# 6. LangChain and Workflow Frameworks

An LLM application often involves more than a model call: it may retrieve documents, validate an answer, route a request, or ask for human review. Frameworks such as LangChain and LangGraph provide reusable components for connecting those steps. They help organize an application, but they do not make it production-ready automatically; reliability, security, evaluation, and monitoring still need deliberate design.

LangChain offers abstractions for prompts, models, retrievers, and other runnable components. LangGraph represents a workflow as nodes that read and update shared state, with edges that determine what runs next. A graph is useful when a request can follow different paths—for example, answer from retrieved notes when evidence is found and abstain when it is not.

## A local workflow example

The [example script](langchain_and_frameworks.py) builds a small graph with retrieval, answer, and abstain steps. It uses local notes and a fake chat model, so it runs without a model-provider API key. The fake model makes the example repeatable; it is not a substitute for testing a real model.

From the repository root, install the example's dependencies and run it:

```bash
python -m pip install langchain-core langgraph typing-extensions
python LLM/06-langchain-and-workflow-frameworks/langchain_and_frameworks.py
```

The script prints the path taken through the workflow for a question with a matching note and one without a match. Its state and conditional edge make the routing explicit. In a deployed system, you would also need to consider retries, timeouts, state persistence, observability, and how to handle model or retrieval failures.
