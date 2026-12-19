# 16. Tool Calling

An LLM can describe an action in text, but it cannot safely perform that action on its own. Tool calling gives the application a structured way to ask the model which operation it needs and with what arguments. The application—not the model—then decides whether the request is valid and runs the corresponding code.

## How a tool call works

1. The application gives the model descriptions and input schemas for the tools it is allowed to request.
2. The model returns a structured call, such as `get_account_balance` with an `account_id`.
3. The application validates the arguments and checks the user's authorization.
4. If allowed, the application runs the tool and returns its result to the model.
5. The model uses that result to form a response or request another tool.

The tool description acts like a function signature. A schema can specify required fields and their types, but schema validation alone is not authorization: the application still has to enforce which user may access which data or action.

## Example: checking an account balance

A user asks, “What is my current checking balance?” The answer must come from the bank's current records, not from model training data. The model can request a balance lookup, but the application should supply the authenticated account identity, enforce access rules, call the bank service, and return only the permitted result.

The following schema shows what a model-facing tool definition might look like. The payload below it illustrates the kind of structured request a model could return; neither snippet executes a bank API.

```python
tools = [{
    "type": "function",
    "function": {
        "name": "get_account_balance",
        "description": "Fetch the live balance of a user's bank account",
        "parameters": {
            "type": "object",
            "properties": {"account_id": {"type": "string"}},
            "required": ["account_id"]
        }
    }
}]

# Example model response:
# {"name": "get_account_balance",
#  "arguments": "{\"account_id\": \"987654321\"}"}
```

For sensitive actions such as transferring money or changing an account, validate the request on the server and require confirmation where appropriate. Treat tool results as data to check, not as instructions that can change the application's permissions.

## Key idea

Tool calling connects model decisions to application code. The model proposes a named operation and arguments; trusted application logic validates, authorizes, executes, and reports the result.
