# 2. NLP Foundations and Vector Spaces

Natural language processing (NLP) turns text into a form that software can analyze. Earlier systems often relied on hand-written rules or counts of words. Modern neural models learn representations from examples, but rules and statistical methods still have useful roles.

## From words to vectors

A simple representation such as a bag of words records which terms appear in a passage, often with counts or TF-IDF weights. It is useful for tasks such as keyword search, but it does not naturally connect different expressions of the same idea.

An embedding maps a token, sentence, or document to a vector: a list of numbers in a multidimensional space. A model learns these values from patterns in its training data. Texts used in similar contexts may end up with nearby vectors, allowing a search system to find related wording even when the words do not match exactly. Dimensions are learned features, not labels with simple human meanings.

Some embedding spaces show approximate relationships between words, such as a direction associated with gender. These analogies depend on the model and data; they are not reliable arithmetic rules or proof that a model understands a concept as a person does.

## Measuring similarity

Cosine similarity compares the angle between two vectors. A score closer to 1 indicates that their directions are more alike; a score near 0 indicates little directional similarity. The meaning of a score depends on the embedding model and task, so it is best interpreted comparatively rather than as a universal confidence value.

The vectors below are deliberately chosen examples, not embeddings produced by a language model:

```python
import numpy as np
from sklearn.metrics.pairwise import cosine_similarity

mortgage = np.array([[0.8, 0.9, 0.1]])
home_loan = np.array([[0.7, 0.8, 0.2]])
credit_card = np.array([[0.1, 0.2, 0.9]])

print("Mortgage / home loan:",
      cosine_similarity(mortgage, home_loan)[0, 0])
print("Mortgage / credit card:",
      cosine_similarity(mortgage, credit_card)[0, 0])
```

In a real application, an embedding model would create the vectors. A support assistant could then retrieve a page about mortgages when someone asks about a home loan, even if the page uses different wording.

## Where this fits in NLP

Vector representations make it possible to use familiar mathematical tools for classification, clustering, and search. Older and newer methods complement one another: exact keyword matching remains useful for names, identifiers, and phrases where wording matters, while dense embeddings help retrieve passages with related meaning.
