# 18. ReAct Agent Loop

ReAct combines reasoning and acting in a repeated cycle. The model chooses a next step, the application runs an allowed tool if needed, and the result—an observation—is added to the conversation. The model can then choose another action or return a final answer. A step limit keeps the cycle bounded.

## A local order-tracking example

The demo answers a question such as “Where is my order ORD-1042, and when should it arrive?” It first looks up the order and then uses the tracking number from that local record to look up a carrier update.

Run it from the repository root:

```bash
python LLM/18-react-agent-loop/react_agent_loop.py
```

You can pass a different order question as an argument:

```bash
python LLM/18-react-agent-loop/react_agent_loop.py "Can you check order ORD-1042?"
```

The script uses only the Python standard library. `DemoModel` is a deterministic stand-in that selects actions from the input and observations. The order and carrier records are local fixtures: the program does not call an LLM or a live shipping service.

## Following one turn through the code

1. `DemoModel` requests `lookup_order`.
2. The loop confirms that the tool is registered, runs it, and stores the result as an observation.
3. `DemoModel` reads that observation and requests `get_carrier_update`.
4. The carrier result becomes another observation, and the next turn returns the final answer.

The short decision summaries printed by the demo show which action was selected; they are not a model's private chain-of-thought. In a real application, an LLM adapter could replace `DemoModel`, but the tool registry should remain an explicit allowlist. Require confirmation before running tools that change user data or spend money.

## Key idea

The application controls the loop around the model: **decide → call an allowed tool → observe the result → decide again**. A step limit prevents an endless cycle, and the registry prevents the model from invoking arbitrary functions.
