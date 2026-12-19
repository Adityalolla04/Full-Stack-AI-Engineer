# NLP Foundations and Vector Spaces - Practical Examples

import numpy as np
from collections import defaultdict
import math

# ============================================================================
# 1. TOKENIZATION - Breaking text into tokens
# ============================================================================

def tokenize(text):
    """Simple tokenization: split by whitespace and lowercase"""
    return text.lower().split()

try:
    text = "Natural Language Processing is fascinating and powerful"
    tokens = tokenize(text)
    print(f"Tokens: {tokens}")
except Exception as e:
    print(f"Tokenization error: {e}")

# ============================================================================
# 2. VOCABULARY BUILDING - Create word-to-index mapping
# ============================================================================

def build_vocabulary(texts):
    """Build word to index mapping"""
    vocab = {}
    idx = 0
    for text in texts:
        for word in tokenize(text):
            if word not in vocab:
                vocab[word] = idx
                idx += 1
    return vocab

try:
    corpus = [
        "Machine learning is powerful",
        "Natural language processing is useful",
        "Deep learning models are complex"
    ]
    vocab = build_vocabulary(corpus)
    print(f"Vocabulary size: {len(vocab)}")
except Exception as e:
    print(f"Vocabulary building error: {e}")

# ============================================================================
# 3. BAG OF WORDS - Convert text to vector representation
# ============================================================================

def bag_of_words(text, vocab):
    """Convert text to bag-of-words vector"""
    vector = [0] * len(vocab)
    tokens = tokenize(text)
    for token in tokens:
        if token in vocab:
            vector[vocab[token]] += 1
    return np.array(vector)

try:
    text = "Machine learning is powerful and machine learning is useful"
    bow_vector = bag_of_words(text, vocab)
    print(f"BoW vector shape: {bow_vector.shape}")
except Exception as e:
    print(f"BoW error: {e}")

# ============================================================================
# 4. TERM FREQUENCY - Inverse DOCUMENT FREQUENCY (TF-IDF)
# ============================================================================

def tf_idf(doc_tokens, all_docs_tokens, vocab):
    """Calculate TF-IDF vector"""
    tf = defaultdict(int)
    for token in doc_tokens:
        tf[token] += 1
    
    idf = {}
    num_docs = len(all_docs_tokens)
    
    for word in vocab:
        docs_with_word = sum(1 for doc in all_docs_tokens if word in doc)
        idf[word] = math.log(num_docs / (1 + docs_with_word))
    
    tfidf_vector = [0] * len(vocab)
    for word, count in tf.items():
        if word in vocab:
            tfidf_vector[vocab[word]] = (count / len(doc_tokens)) * idf[word]
    
    return np.array(tfidf_vector)

try:
    doc_tokens = tokenize("Machine learning models learn patterns")
    all_docs = [tokenize(text) for text in corpus]
    tfidf_vec = tf_idf(doc_tokens, all_docs, vocab)
    print(f"TF-IDF vector shape: {tfidf_vec.shape}")
except Exception as e:
    print(f"TF-IDF error: {e}")

# ============================================================================
# 5. COSINE SIMILARITY - Measure similarity between vectors
# ============================================================================

def cosine_similarity(vec1, vec2):
    """Calculate cosine similarity between two vectors"""
    dot_product = np.dot(vec1, vec2)
    norm1 = np.linalg.norm(vec1)
    norm2 = np.linalg.norm(vec2)
    
    if norm1 == 0 or norm2 == 0:
        return 0
    
    return dot_product / (norm1 * norm2)

try:
    vec1 = bag_of_words("machine learning", vocab)
    vec2 = bag_of_words("deep learning models", vocab)
    similarity = cosine_similarity(vec1, vec2)
    print(f"Cosine similarity: {similarity:.4f}")
except Exception as e:
    print(f"Cosine similarity error: {e}")

# ============================================================================
# 6. WORD EMBEDDINGS - Distributed vector representation
# ============================================================================

class SimpleWordEmbedding:
    """Simple word embedding using random vectors"""
    def __init__(self, vocab_size, embedding_dim=50):
        np.random.seed(42)
        self.embeddings = np.random.randn(vocab_size, embedding_dim) * 0.1
        self.embedding_dim = embedding_dim
    
    def get_embedding(self, word_idx):
        return self.embeddings[word_idx]

try:
    embedding_model = SimpleWordEmbedding(len(vocab), embedding_dim=50)
    word_idx = vocab.get("learning", 0)
    embedding = embedding_model.get_embedding(word_idx)
    print(f"Word embedding shape: {embedding.shape}")
except Exception as e:
    print(f"Word embedding error: {e}")

# ============================================================================
# 7. VECTOR SPACE MODEL - Represent documents in vector space
# ============================================================================

class VectorSpaceModel:
    """Vector Space Model for document representation"""
    def __init__(self, vocab):
        self.vocab = vocab
    
    def vectorize_document(self, text):
        """Convert document to vector"""
        return bag_of_words(text, self.vocab)
    
    def find_similar_documents(self, query_text, documents, top_k=3):
        """Find similar documents to query"""
        query_vec = self.vectorize_document(query_text)
        similarities = []
        
        for doc in documents:
            doc_vec = self.vectorize_document(doc)
            sim = cosine_similarity(query_vec, doc_vec)
            similarities.append((doc, sim))
        
        return sorted(similarities, key=lambda x: x[1], reverse=True)[:top_k]

try:
    vsm = VectorSpaceModel(vocab)
    query = "machine learning"
    similar = vsm.find_similar_documents(query, corpus, top_k=2)
    print(f"Similar documents found: {len(similar)}")
except Exception as e:
    print(f"Vector space model error: {e}")

# ============================================================================
# 8. TEXT PREPROCESSING - Clean and normalize text
# ============================================================================

def preprocess_text(text):
    """Basic text preprocessing"""
    text = text.lower()
    text = text.replace(".", "").replace(",", "").replace("!", "")
    return text

try:
    raw_text = "Machine Learning! Is powerful, indeed."
    cleaned = preprocess_text(raw_text)
    print(f"Cleaned text: {cleaned}")
except Exception as e:
    print(f"Preprocessing error: {e}")

# ============================================================================
# 9. ONE-HOT ENCODING - Convert categorical words to binary vectors
# ============================================================================

def one_hot_encode(word, vocab):
    """Convert word to one-hot encoded vector"""
    vector = [0] * len(vocab)
    if word in vocab:
        vector[vocab[word]] = 1
    return np.array(vector)

try:
    word = "learning"
    onehot = one_hot_encode(word, vocab)
    print(f"One-hot vector shape: {onehot.shape}")
except Exception as e:
    print(f"One-hot encoding error: {e}")

# ============================================================================
# 10. SEMANTIC SIMILARITY - Understand meaning relationships
# ============================================================================

class SemanticSimilarity:
    """Measure semantic similarity using multiple methods"""
    def __init__(self, vocab):
        self.vocab = vocab
    
    def word_overlap_similarity(self, text1, text2):
        """Calculate similarity based on word overlap"""
        words1 = set(tokenize(text1))
        words2 = set(tokenize(text2))
        
        if len(words1) == 0 or len(words2) == 0:
            return 0
        
        intersection = len(words1 & words2)
        union = len(words1 | words2)
        return intersection / union
    
    def vector_similarity(self, text1, text2):
        """Calculate similarity using vector cosine"""
        vec1 = bag_of_words(text1, self.vocab)
        vec2 = bag_of_words(text2, self.vocab)
        return cosine_similarity(vec1, vec2)

try:
    sem_sim = SemanticSimilarity(vocab)
    text1 = "machine learning models"
    text2 = "deep learning neural networks"
    
    overlap = sem_sim.word_overlap_similarity(text1, text2)
    vector_sim = sem_sim.vector_similarity(text1, text2)
    
    print(f"Overlap similarity: {overlap:.4f}")
    print(f"Vector similarity: {vector_sim:.4f}")
except Exception as e:
    print(f"Semantic similarity error: {e}")

# ============================================================================
# TEST CASES
# ============================================================================

if __name__ == "__main__":
    print("\n" + "="*70)
    print("NLP FOUNDATIONS - ALL TESTS COMPLETED")
    print("="*70)
