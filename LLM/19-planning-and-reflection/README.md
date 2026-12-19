# 19. Planning and Reflection

Planning turns a broad request into smaller steps that an agent can attempt and verify. Reflection adds a review point: after a step or draft, the system checks what happened, identifies a gap or error, and decides whether to revise the plan or continue.

## Planning a task

For a task such as preparing a financial report, an agent might first list the data it needs, then retrieve the relevant figures, calculate totals, and draft the report. Breaking work into explicit steps makes it easier to track what is complete and to recover when one step fails. A plan is still a proposal; the application should validate actions and results rather than assuming every planned step is correct.

## Reflection and critique

Reflection can compare a result with requirements or inspect the outcome of a tool call. A failed request may call for a retry with a different input; an incomplete report may need a targeted revision. A separate critic model can review a draft, but it can also make mistakes, so the system should use explicit criteria and cap the number of review rounds.

This simplified example shows how a critique can route a report back for revision:

```python
def reflection_node(state):
    draft_report = state["draft"]
    critique = llm.invoke(
        f"Review this report for missing tax details: {draft_report}"
    )

    if "missing tax details" in critique.content.lower():
        return {"needs_revision": True, "feedback": critique.content}
    return {"needs_revision": False}

# The workflow sends the draft back to the writer when needs_revision is true.
```

This is a schematic workflow fragment rather than a complete runnable program: it assumes an `llm` client and a state-management layer are defined elsewhere. In a real workflow, prefer structured critique fields over searching a free-form response for a phrase, and set a revision limit or a human-review path.

## Key idea

Planning provides a route through a task; reflection checks whether the work so far meets its requirements. Both can improve reliability when the steps, checks, and stopping conditions are explicit.
