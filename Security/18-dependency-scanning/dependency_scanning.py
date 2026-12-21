"""Review a synthetic lock inventory without contacting package registries."""

inventory = [
    {"name": "demo-core", "version": "1.4.2", "pinned": True, "hash": True},
    {"name": "demo-parser", "version": "", "pinned": False, "hash": False},
]


def inventory_findings(packages):
    return [
        package["name"]
        for package in packages
        if not package["version"] or not package["pinned"] or not package["hash"]
    ]


findings = inventory_findings(inventory)
assert findings == ["demo-parser"]
print(f"Synthetic inventory reviewed; {len(findings)} entry needs lockfile review.")
