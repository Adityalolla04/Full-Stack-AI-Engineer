# Tool Calling
import json
import anthropic

client = anthropic.Anthropic()

# 1. Real functions. In your project, these call the legacy API or DB.
def get_credit_score(customer_id: str) -> dict:
    fake_db = {"C100": 712, "C200": 580}
    return {"customer_id": customer_id, "score": fake_db.get(customer_id, "not found")}

def calculate_dti(monthly_debt: float, monthly_income: float) -> dict:
    return {"dti_percent": round(monthly_debt / monthly_income * 100, 1)}

FUNCTIONS = {"get_credit_score": get_credit_score, "calculate_dti": calculate_dti}

# 2. Tool definitions (the contract the model reads)
tools = [
    {
        "name": "get_credit_score",
        "description": "Look up a customer's current credit score by customer ID. Use for any credit score question.",
        "input_schema": {
            "type": "object",
            "properties": {"customer_id": {"type": "string", "description": "e.g. C100"}},
            "required": ["customer_id"],
        },
    },
    {
        "name": "calculate_dti",
        "description": "Calculate the debt-to-income ratio as a percentage. Always use this instead of doing math yourself.",
        "input_schema": {
            "type": "object",
            "properties": {
                "monthly_debt": {"type": "number"},
                "monthly_income": {"type": "number"},
            },
            "required": ["monthly_debt", "monthly_income"],
        },
    },
]

messages = [{"role": "user", "content":
    "Customer C200 has $2,400 monthly debt and $5,000 monthly income. "
    "What's their credit score and DTI, and is DTI under our 43% limit?"}]

# 3. The agent loop
for step in range(5):  # safety cap on iterations
    resp = client.messages.create(
        model="claude-sonnet-5-5", max_tokens=1024, tools=tools, messages=messages,
    )
    messages.append({"role": "assistant", "content": resp.content})

    if resp.stop_reason != "tool_use":
        print("FINAL ANSWER:\n", resp.content[0].text)
        break

    results = []
    for block in resp.content:
        if block.type == "tool_use":
            print(f"-> model calls {block.name}({block.input})")
            output = FUNCTIONS[block.name](**block.input)  # YOUR code runs it
            results.append({
                "type": "tool_result",
                "tool_use_id": block.id,
                "content": json.dumps(output),
            })
    messages.append({"role": "user", "content": results})