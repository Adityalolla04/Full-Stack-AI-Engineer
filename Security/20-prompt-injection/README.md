# Prompt Injection

[Back to Security](../README.md) | [Adjacent local example: prompt_injection.py](prompt_injection.py)

## Explanation

Prompt injection occurs when untrusted content influences a language model to disregard intended boundaries or take actions outside the user's purpose. The content may arrive through a document, web page, email, or retrieved record. Separating instructions from data improves clarity, but formatting alone cannot guarantee that a model will ignore hostile instructions.

## Threat model

The model may see sensitive context or have access to tools, files, or external actions. An attacker can place misleading instructions in content the model is asked to summarize, creating risks of disclosure, unauthorized actions, or corrupted results.

## Defensive approach

Treat retrieved and user-supplied content as untrusted data, minimize secrets in model context, and give the model only narrowly scoped tools. Enforce authorization and validation in ordinary application code, require confirmation for consequential actions, and test refusal and escalation behavior. The adjacent example keeps synthetic document text in a separate structured field and makes no model or tool call.

## Trade-offs

Strict tool boundaries and human confirmation reduce automation convenience. Separation and explicit policies help but are not security controls by themselves; model behavior is probabilistic and can vary with context or model changes.

## Failure modes

Delimiters, labels, or a second prompt do not reliably neutralize hostile content. A model can still produce unsafe output, and a downstream system may execute it if application authorization is missing. Embedding credentials in prompts can turn a content-handling error into a secret disclosure.

## Safe practice steps

1. Run the local structure example and observe that it serializes ordinary synthetic text without calling an AI service.
2. For an application you own, inventory model inputs, tools, sensitive context, and consequential actions; enforce access outside the model.
3. Use benign adversarial-review fixtures in an isolated test harness, avoid real secrets, and require human approval where mistakes could cause harm.

## Local example

The adjacent Python file is a small standard-library demonstration using synthetic local data. Run it from this topic folder with Python and the bytecode-cache suppression flag. It makes no network requests and is not a complete production control. Read its assumptions before adapting the idea to an application you own.
