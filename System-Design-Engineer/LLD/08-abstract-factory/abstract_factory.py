"""Create compatible tokenizer, embedder, and generator families."""

from abc import ABC, abstractmethod


class ProviderFactory(ABC):
    @abstractmethod
    def create_tokenizer(self):
        raise NotImplementedError

    @abstractmethod
    def create_embedder(self):
        raise NotImplementedError

    @abstractmethod
    def create_generator(self):
        raise NotImplementedError


class CloudTokenizer:
    def tokenize(self, text):
        return f"cloud tokens for {text}"


class CloudEmbedder:
    def embed(self, text):
        return ("cloud-space", text.lower())


class CloudGenerator:
    def generate(self, prompt):
        return f"cloud answer to {prompt}"


class CloudFactory(ProviderFactory):
    def create_tokenizer(self):
        return CloudTokenizer()

    def create_embedder(self):
        return CloudEmbedder()

    def create_generator(self):
        return CloudGenerator()


class LocalTokenizer:
    def tokenize(self, text):
        return f"local tokens for {text}"


class LocalEmbedder:
    def embed(self, text):
        return ("local-space", text.casefold())


class LocalGenerator:
    def generate(self, prompt):
        return f"local answer to {prompt}"


class LocalFactory(ProviderFactory):
    def create_tokenizer(self):
        return LocalTokenizer()

    def create_embedder(self):
        return LocalEmbedder()

    def create_generator(self):
        return LocalGenerator()


def summarize(factory, text):
    tokenizer = factory.create_tokenizer()
    embedder = factory.create_embedder()
    generator = factory.create_generator()
    tokens = tokenizer.tokenize(text)
    vector = embedder.embed(text)
    answer = generator.generate(text)
    return tokens, vector, answer


def main():
    for factory in (CloudFactory(), LocalFactory()):
        print(summarize(factory, "Study system design"))


if __name__ == "__main__":
    main()
