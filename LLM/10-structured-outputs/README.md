# 10. Structured Outputs

Applications often need model responses in a form that code can read, such as a JSON object with named fields. Asking for “valid JSON” in a prompt may help, but it does not enforce a schema. Where supported, structured-output APIs or constrained decoding can limit generation to a specified shape. A schema makes parsing more predictable; it does not make the values true or suitable for a database without validation.

## Describe the data you expect

A JSON Schema or a Pydantic model can define required fields, types, allowed values, and nested structures. For example, an application that extracts a loan request might require a name and whole-dollar amounts. If the person did not provide an amount, represent that deliberately as missing or nullable rather than inventing a value.

Pydantic validates the data it receives and may coerce some types depending on its configuration. Do not assume every provider or mode performs the same coercion. Validate business rules—such as an amount being positive—separately from JSON shape.

## Parse a response with Pydantic

This example uses the OpenAI Python SDK's parsed chat completion interface and a model that supports structured outputs:

```python
from openai import OpenAI
from pydantic import BaseModel


class LoanApplication(BaseModel):
    applicant_name: str
    monthly_income_usd: int
    requested_amount_usd: int


client = OpenAI()
completion = client.beta.chat.completions.parse(
    model="gpt-4o-2024-08-06",
    messages=[
        {
            "role": "user",
            "content": (
                "My name is Sarah, I make $8,000 a month, "
                "and I want to borrow $20,000."
            ),
        }
    ],
    response_format=LoanApplication,
)

message = completion.choices[0].message
if message.parsed is None:
    raise ValueError("The response did not contain a parsed application.")

application = message.parsed
print(application.monthly_income_usd)
```

Handle refusals, incomplete responses, and validation failures in the surrounding application. Before storing extracted financial details, confirm that the values meet the application's rules and that the user has authorized the operation.

## Useful schema features

Enums keep classifications within a defined set of values. Arrays represent multiple records, while nested models describe related fields. Optional and nullable fields represent information that may be absent. Some APIs support streaming structured output, but partial fields should not be treated as complete until the response has finished and passed validation.

Structured output reduces formatting work; it does not eliminate error handling, fact checking, or application-level validation.
