"""Adapt two provider response shapes to one application contract."""


class LegacyProvider:
    def generate(self, prompt):
        return {"completion_text": f"legacy answer: {prompt}", "tokens_used": 12}


class ModernProvider:
    def generate(self, prompt):
        return {"content": f"modern answer: {prompt}", "usage": {"total": 9}}


class LegacyAdapter:
    def __init__(self, provider):
        self.provider = provider

    def generate(self, prompt):
        response = self.provider.generate(prompt)
        return {"text": response["completion_text"], "tokens": response["tokens_used"]}


class ModernAdapter:
    def __init__(self, provider):
        self.provider = provider

    def generate(self, prompt):
        response = self.provider.generate(prompt)
        return {"text": response["content"], "tokens": response["usage"]["total"]}


def main():
    providers = (LegacyAdapter(LegacyProvider()), ModernAdapter(ModernProvider()))
    for provider in providers:
        print(provider.generate("explain replication"))


if __name__ == "__main__":
    main()
