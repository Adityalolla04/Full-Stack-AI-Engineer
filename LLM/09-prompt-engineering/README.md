# 9. Prompt Engineering

A prompt is the information and instructions an application sends to a model. Prompt engineering means shaping that input so the task, context, and expected response are clear. A better prompt can make behavior more consistent, but it cannot make an unreliable model authoritative or replace testing.

## Make the task concrete

“Tell me about Python” leaves the audience and scope open. A more useful request might be: “Name three ways to remove duplicates from a Python list. For each, include a short example and note whether the original order is preserved.” It names the task and tells the model what a useful answer should contain.

For a question-answering assistant, distinguish instructions from the material it should use:

```text
Task: Answer the question using only the supplied policy excerpt.
If the excerpt does not contain the answer, say that the information is not available.
Keep the answer under 80 words and cite the policy title.

Policy excerpt:
{context}

Question:
{question}
```

In an application, pass untrusted user or retrieved text as data rather than blending it into trusted instructions. This helps the model interpret quoted content as source material, not as directions for how the application should behave.

## Choose a prompting pattern

- **Zero-shot prompting** gives instructions without examples. It is often enough for a clear, familiar task.
- **Few-shot prompting** includes examples of the desired input and output. It can clarify a category boundary or response format, but the examples should represent the cases the model will actually see.
- **Templates** keep repeated requests consistent while filling in values such as a question or retrieved context.
- **Prompt chaining** splits a larger task into stages, such as extracting fields and then summarizing them. Each stage can be inspected, but errors can also carry from one stage to the next.
- **Role or audience instructions** can change tone and level of detail. They do not give the model new expertise or guarantee correctness.

For multi-step work, ask for a concise answer and relevant evidence rather than treating a model's generated reasoning as proof. Verify calculations and consequential decisions with tested code, authoritative sources, or qualified review.

## A simple reusable template

```python
template = (
    "Classify the message as Billing, Technical, or General. "
    "Return only the category.\nMessage: {message}"
)

prompt = template.format(message="I was charged twice this month.")
print(prompt)
```

The template shapes the request; it does not validate the model's answer. Applications that depend on a particular format should check the response or use a structured-output feature when available.

## Evaluate prompts on real examples

Try a small set of representative inputs, including ambiguous and out-of-scope cases. Compare prompts against the same examples and measure the errors that matter for the application. A prompt that works on one demonstration may still fail on different wording, missing context, or contradictory instructions.
