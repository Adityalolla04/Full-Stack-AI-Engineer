"""Map common application risks to local defensive controls."""

risk_controls = {
    "access control": "Check authorization for each protected operation.",
    "authentication": "Require verified identities and safe account recovery.",
    "input handling": "Validate input and use context-safe output handling.",
    "cryptography": "Use reviewed algorithms and managed keys.",
    "configuration": "Keep secure defaults and remove unused features.",
    "dependencies": "Inventory, pin, and review third-party components.",
    "logging": "Record security events without sensitive values.",
    "integrity": "Verify trusted updates and important data changes.",
    "availability": "Bound work and apply fair resource limits.",
    "server-side requests": "Constrain outbound destinations and redirects.",
}

unowned = [area for area, control in risk_controls.items() if not control]
assert not unowned
print(f"Reviewed {len(risk_controls)} risk areas; each has a defensive control.")
