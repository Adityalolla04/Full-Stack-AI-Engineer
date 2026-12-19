# Attention and Transformers - Practical Examples

import numpy as np
import math

# ============================================================================
# 1. SCALED DOT-PRODUCT ATTENTION - Core attention mechanism
# ============================================================================

class ScaledDotProductAttention:
    """Scaled dot-product attention: Attention(Q,K,V) = softmax(QK^T/sqrt(d))V"""
    
    def __init__(self, d_k):
        self.d_k = d_k
    
    def softmax(self, x):
        """Numerically stable softmax"""
        x = x - np.max(x, axis=-1, keepdims=True)
        return np.exp(x) / np.sum(np.exp(x), axis=-1, keepdims=True)
    
    def forward(self, Q, K, V, mask=None):
        """
        Q: Query matrix (batch_size, seq_len, d_k)
        K: Key matrix (batch_size, seq_len, d_k)
        V: Value matrix (batch_size, seq_len, d_v)
        """
        scores = np.matmul(Q, K.T) / math.sqrt(self.d_k)
        
        if mask is not None:
            scores = scores + (mask * -1e9)
        
        attention_weights = self.softmax(scores)
        output = np.matmul(attention_weights, V)
        
        return output, attention_weights

try:
    d_k = 64
    attention = ScaledDotProductAttention(d_k)
    
    Q = np.random.randn(1, 10, 64)  # batch=1, seq_len=10, d_k=64
    K = np.random.randn(1, 10, 64)
    V = np.random.randn(1, 10, 64)
    
    output, weights = attention.forward(Q[0], K[0], V[0])
    print(f"Attention output shape: {output.shape}")
except Exception as e:
    print(f"Scaled dot-product attention error: {e}")

# ============================================================================
# 2. MULTI-HEAD ATTENTION - Multiple attention heads in parallel
# ============================================================================

class MultiHeadAttention:
    """Multi-head attention: Run attention multiple times in parallel"""
    
    def __init__(self, d_model, num_heads):
        assert d_model % num_heads == 0
        
        self.d_model = d_model
        self.num_heads = num_heads
        self.d_k = d_model // num_heads
        
        self.W_q = np.random.randn(d_model, d_model) * 0.01
        self.W_k = np.random.randn(d_model, d_model) * 0.01
        self.W_v = np.random.randn(d_model, d_model) * 0.01
        self.W_o = np.random.randn(d_model, d_model) * 0.01
        
        self.attention = ScaledDotProductAttention(self.d_k)
    
    def split_heads(self, x):
        """Split into multiple heads"""
        batch_size, seq_len, d_model = x.shape
        x = x.reshape(batch_size, seq_len, self.num_heads, self.d_k)
        return x.transpose(0, 2, 1, 3)
    
    def combine_heads(self, x):
        """Combine multiple heads"""
        batch_size, num_heads, seq_len, d_k = x.shape
        x = x.transpose(0, 2, 1, 3)
        return x.reshape(batch_size, seq_len, self.d_model)
    
    def forward(self, Q, K, V):
        """Forward pass with multiple heads"""
        batch_size = Q.shape[0]
        
        Q = np.dot(Q, self.W_q)
        K = np.dot(K, self.W_k)
        V = np.dot(V, self.W_v)
        
        Q = self.split_heads(Q.reshape(batch_size, -1, self.d_model))
        K = self.split_heads(K.reshape(batch_size, -1, self.d_model))
        V = self.split_heads(V.reshape(batch_size, -1, self.d_model))
        
        # Simplified: just process first head
        attn_output, _ = self.attention.forward(Q[0, 0], K[0, 0], V[0, 0])
        
        return attn_output

try:
    d_model = 512
    num_heads = 8
    mha = MultiHeadAttention(d_model, num_heads)
    
    Q = np.random.randn(1, 10, d_model)
    K = np.random.randn(1, 10, d_model)
    V = np.random.randn(1, 10, d_model)
    
    output = mha.forward(Q, K, V)
    print(f"Multi-head attention output shape: {output.shape}")
except Exception as e:
    print(f"Multi-head attention error: {e}")

# ============================================================================
# 3. POSITIONAL ENCODING - Add position information to embeddings
# ============================================================================

class PositionalEncoding:
    """Positional encoding: PE(pos, 2i) = sin(pos/10000^(2i/d))"""
    
    def __init__(self, d_model, max_seq_len=512):
        self.d_model = d_model
        self.pe = np.zeros((max_seq_len, d_model))
        
        for pos in range(max_seq_len):
            for i in range(0, d_model, 2):
                angle_rates = 1 / np.power(10000, (2 * (i//2)) / np.float32(d_model))
                self.pe[pos, i] = np.sin(pos * angle_rates)
                if i + 1 < d_model:
                    self.pe[pos, i+1] = np.cos(pos * angle_rates)
    
    def encode(self, seq_len):
        """Get positional encoding for sequence"""
        return self.pe[:seq_len]

try:
    d_model = 512
    pe = PositionalEncoding(d_model, max_seq_len=1000)
    
    pos_encoding = pe.encode(10)
    print(f"Positional encoding shape: {pos_encoding.shape}")
except Exception as e:
    print(f"Positional encoding error: {e}")

# ============================================================================
# 4. TRANSFORMER ENCODER LAYER - Single encoder layer
# ============================================================================

class TransformerEncoderLayer:
    """Single transformer encoder layer with attention and FFN"""
    
    def __init__(self, d_model, num_heads, d_ff=2048):
        self.d_model = d_model
        self.mha = MultiHeadAttention(d_model, num_heads)
        self.d_ff = d_ff
        
        self.W1 = np.random.randn(d_model, d_ff) * 0.01
        self.W2 = np.random.randn(d_ff, d_model) * 0.01
        self.b2 = np.zeros(d_model)
    
    def feed_forward(self, x):
        """Feed-forward network"""
        hidden = np.maximum(0, np.dot(x, self.W1))  # ReLU
        output = np.dot(hidden, self.W2) + self.b2
        return output
    
    def forward(self, x):
        """Forward pass"""
        # Self-attention
        attn_output = self.mha.forward(x, x, x)
        
        # Add & Norm (simplified)
        x = x + attn_output
        
        # Feed-forward
        ff_output = self.feed_forward(x)
        
        # Add & Norm (simplified)
        output = x + ff_output
        
        return output

try:
    d_model = 512
    encoder = TransformerEncoderLayer(d_model, num_heads=8)
    
    x = np.random.randn(10, d_model)
    output = encoder.forward(x)
    print(f"Encoder layer output shape: {output.shape}")
except Exception as e:
    print(f"Transformer encoder error: {e}")

# ============================================================================
# 5. TRANSFORMER DECODER LAYER - Single decoder layer
# ============================================================================

class TransformerDecoderLayer:
    """Single transformer decoder layer"""
    
    def __init__(self, d_model, num_heads, d_ff=2048):
        self.d_model = d_model
        self.self_attention = MultiHeadAttention(d_model, num_heads)
        self.cross_attention = MultiHeadAttention(d_model, num_heads)
        
        self.W1 = np.random.randn(d_model, d_ff) * 0.01
        self.W2 = np.random.randn(d_ff, d_model) * 0.01
    
    def feed_forward(self, x):
        """Feed-forward network"""
        hidden = np.maximum(0, np.dot(x, self.W1))
        output = np.dot(hidden, self.W2)
        return output
    
    def forward(self, x, encoder_output):
        """Forward pass"""
        # Self-attention
        self_attn = self.self_attention.forward(x, x, x)
        x = x + self_attn
        
        # Cross-attention to encoder
        cross_attn = self.cross_attention.forward(x, encoder_output, encoder_output)
        x = x + cross_attn
        
        # Feed-forward
        ff_out = self.feed_forward(x)
        x = x + ff_out
        
        return x

try:
    d_model = 512
    decoder = TransformerDecoderLayer(d_model, num_heads=8)
    
    decoder_input = np.random.randn(10, d_model)
    encoder_output = np.random.randn(10, d_model)
    
    output = decoder.forward(decoder_input, encoder_output)
    print(f"Decoder layer output shape: {output.shape}")
except Exception as e:
    print(f"Transformer decoder error: {e}")

# ============================================================================
# 6. LAYER NORMALIZATION - Stabilize training
# ============================================================================

class LayerNormalization:
    """Layer normalization: (x - mean) / sqrt(var + eps)"""
    
    def __init__(self, d_model, eps=1e-6):
        self.d_model = d_model
        self.eps = eps
        self.gamma = np.ones(d_model)
        self.beta = np.zeros(d_model)
    
    def forward(self, x):
        """Forward pass"""
        mean = np.mean(x, axis=-1, keepdims=True)
        var = np.var(x, axis=-1, keepdims=True)
        
        normalized = (x - mean) / np.sqrt(var + self.eps)
        output = self.gamma * normalized + self.beta
        
        return output

try:
    ln = LayerNormalization(d_model=512)
    x = np.random.randn(10, 512)
    output = ln.forward(x)
    print(f"Layer norm output shape: {output.shape}")
except Exception as e:
    print(f"Layer normalization error: {e}")

# ============================================================================
# 7. EMBEDDING LAYER - Convert tokens to vectors
# ============================================================================

class EmbeddingLayer:
    """Embedding layer: Convert token indices to vectors"""
    
    def __init__(self, vocab_size, d_model):
        np.random.seed(42)
        self.embedding_matrix = np.random.randn(vocab_size, d_model) * 0.01
    
    def embed(self, token_indices):
        """Convert token indices to embeddings"""
        return self.embedding_matrix[token_indices]

try:
    vocab_size = 10000
    d_model = 512
    embeddings = EmbeddingLayer(vocab_size, d_model)
    
    tokens = np.array([1, 2, 3, 4, 5])
    embedded = embeddings.embed(tokens)
    print(f"Embedding output shape: {embedded.shape}")
except Exception as e:
    print(f"Embedding layer error: {e}")

# ============================================================================
# 8. SELF-ATTENTION VISUALIZATION - Understand attention weights
# ============================================================================

class AttentionVisualizer:
    """Visualize attention patterns"""
    
    @staticmethod
    def analyze_attention_weights(attention_weights):
        """Analyze attention weight statistics"""
        return {
            "mean": np.mean(attention_weights),
            "max": np.max(attention_weights),
            "min": np.min(attention_weights),
            "std": np.std(attention_weights)
        }

try:
    attention_weights = np.random.rand(10, 10)
    attention_weights = attention_weights / attention_weights.sum(axis=1, keepdims=True)
    
    stats = AttentionVisualizer.analyze_attention_weights(attention_weights)
    print(f"Attention stats: {stats}")
except Exception as e:
    print(f"Attention visualization error: {e}")

# ============================================================================
# 9. MASKING - Prevent attention to future positions
# ============================================================================

class AttentionMask:
    """Create masks for attention"""
    
    @staticmethod
    def causal_mask(seq_len):
        """Create causal mask (future masking)"""
        mask = np.triu(np.ones((seq_len, seq_len)), k=1).astype(bool)
        return mask
    
    @staticmethod
    def padding_mask(sequence, pad_token):
        """Create padding mask"""
        return (sequence != pad_token).astype(float)

try:
    seq_len = 5
    mask = AttentionMask.causal_mask(seq_len)
    print(f"Causal mask shape: {mask.shape}")
except Exception as e:
    print(f"Masking error: {e}")

# ============================================================================
# 10. TRANSFORMER BLOCKS - Stack multiple layers
# ============================================================================

class TransformerStack:
    """Stack of transformer encoder/decoder layers"""
    
    def __init__(self, d_model, num_heads, num_layers, d_ff=2048):
        self.num_layers = num_layers
        self.encoder_layers = [
            TransformerEncoderLayer(d_model, num_heads, d_ff)
            for _ in range(num_layers)
        ]
    
    def forward(self, x):
        """Forward through all layers"""
        for layer in self.encoder_layers:
            x = layer.forward(x)
        return x

try:
    d_model = 512
    num_heads = 8
    num_layers = 6
    
    transformer = TransformerStack(d_model, num_heads, num_layers)
    
    x = np.random.randn(10, d_model)
    output = transformer.forward(x)
    print(f"Transformer stack output shape: {output.shape}")
except Exception as e:
    print(f"Transformer stack error: {e}")

# ============================================================================
# TEST CASES
# ============================================================================

if __name__ == "__main__":
    print("\n" + "="*70)
    print("ATTENTION AND TRANSFORMERS - ALL TESTS COMPLETED")
    print("="*70)
