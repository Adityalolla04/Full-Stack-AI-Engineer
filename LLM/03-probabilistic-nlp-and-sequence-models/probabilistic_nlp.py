# Probabilistic NLP and Sequence Models - Practical Examples

import numpy as np
from collections import defaultdict, Counter
import math


# 1. LANGUAGE MODEL - Predict next word based on previous words


class BigramLanguageModel:
    """Simple language model using bigrams"""
    def __init__(self):
        self.bigrams = defaultdict(Counter)
        self.unigrams = Counter()
    
    def train(self, tokens):
        """Train on token sequence"""
        self.unigrams.update(tokens)
        for i in range(len(tokens) - 1):
            self.bigrams[tokens[i]][tokens[i+1]] += 1
    
    def predict_next_word(self, previous_word):
        """Predict next word probability"""
        if previous_word not in self.bigrams:
            return None
        
        total = sum(self.bigrams[previous_word].values())
        return {
            word: count/total 
            for word, count in self.bigrams[previous_word].items()
        }

try:
    tokens = "the cat sat on the mat the dog ran on the mat".split()
    lm = BigramLanguageModel()
    lm.train(tokens)
    probs = lm.predict_next_word("the")
    print(f"Next word after 'the': {probs}")
except Exception as e:
    print(f"Language model error: {e}")


# 2. MARKOV CHAIN - Model sequence transitions


class MarkovChain:
    """Markov chain for sequence modeling"""
    def __init__(self, order=1):
        self.order = order
        self.transitions = defaultdict(Counter)
    
    def build_chain(self, sequence):
        """Build transition matrix"""
        for i in range(len(sequence) - self.order):
            state = tuple(sequence[i:i+self.order])
            next_state = sequence[i+self.order]
            self.transitions[state][next_state] += 1
    
    def get_transition_probability(self, state, next_state):
        """Get probability of transition"""
        if state not in self.transitions:
            return 0
        
        total = sum(self.transitions[state].values())
        return self.transitions[state].get(next_state, 0) / total

try:
    sequence = "rain rain rain sun sun rain rain sun sun rain".split()
    mc = MarkovChain(order=1)
    mc.build_chain(sequence)
    prob = mc.get_transition_probability(("rain",), "sun")
    print(f"P(sun | rain) = {prob:.4f}")
except Exception as e:
    print(f"Markov chain error: {e}")


# 3. SEQUENCE LABELING - Label each element in sequence


class SequenceLabeler:
    """Tag sequences with labels (POS, NER, etc)"""
    def __init__(self):
        self.label_vocab = {}
        self.emission_probs = defaultdict(Counter)
        self.transition_probs = defaultdict(Counter)
    
    def train(self, sequences, labels):
        """Train sequence labeler"""
        for seq, label_seq in zip(sequences, labels):
            for word, label in zip(seq, label_seq):
                self.emission_probs[label][word] += 1
                
            for i in range(len(label_seq) - 1):
                self.transition_probs[label_seq[i]][label_seq[i+1]] += 1
    
    def predict_label(self, word, prev_label=None):
        """Predict label for word"""
        if not self.emission_probs:
            return "UNK"
        
        best_label = max(
            self.emission_probs.keys(),
            key=lambda l: self.emission_probs[l].get(word, 0)
        )
        return best_label

try:
    seqs = [["the", "cat", "sat"], ["a", "dog", "ran"]]
    lbls = [["DET", "NOUN", "VERB"], ["DET", "NOUN", "VERB"]]
    
    labeler = SequenceLabeler()
    labeler.train(seqs, lbls)
    
    label = labeler.predict_label("cat")
    print(f"Label for 'cat': {label}")
except Exception as e:
    print(f"Sequence labeling error: {e}")


# 4. HIDDEN MARKOV MODEL - Model hidden states in sequence


class HiddenMarkovModel:
    """HMM for sequence analysis"""
    def __init__(self, states, observations):
        self.states = states
        self.observations = observations
        self.start_probs = {s: 1/len(states) for s in states}
        self.transition_probs = defaultdict(lambda: {s: 1/len(states) for s in states})
        self.emission_probs = defaultdict(lambda: {o: 1/len(observations) for o in observations})
    
    def set_emission_prob(self, state, observation, prob):
        """Set emission probability"""
        self.emission_probs[state][observation] = prob
    
    def viterbi_path(self, sequence):
        """Find most likely path using Viterbi algorithm"""
        # Simplified version - returns probable path
        path = []
        for obs in sequence:
            best_state = max(
                self.states,
                key=lambda s: self.emission_probs[s].get(obs, 0.1)
            )
            path.append(best_state)
        return path

try:
    states = ["Rainy", "Sunny"]
    observations = ["walk", "shop", "clean"]
    
    hmm = HiddenMarkovModel(states, observations)
    hmm.set_emission_prob("Rainy", "walk", 0.1)
    hmm.set_emission_prob("Rainy", "shop", 0.4)
    hmm.set_emission_prob("Sunny", "walk", 0.6)
    hmm.set_emission_prob("Sunny", "shop", 0.3)
    
    sequence = ["walk", "shop", "clean"]
    path = hmm.viterbi_path(sequence)
    print(f"Most likely state sequence: {path}")
except Exception as e:
    print(f"HMM error: {e}")


# 5. RECURRENT SEQUENCE PROCESSING - Process sequences with memory


class SimpleRNN:
    """Simplified RNN for sequence processing"""
    def __init__(self, input_dim, hidden_dim):
        np.random.seed(42)
        self.input_dim = input_dim
        self.hidden_dim = hidden_dim
        
        self.W_ih = np.random.randn(input_dim, hidden_dim) * 0.1
        self.W_hh = np.random.randn(hidden_dim, hidden_dim) * 0.1
        self.b_h = np.zeros(hidden_dim)
    
    def forward(self, sequence):
        """Process sequence forward"""
        h = np.zeros(self.hidden_dim)
        outputs = []
        
        for x in sequence:
            h = np.tanh(np.dot(x, self.W_ih) + np.dot(h, self.W_hh) + self.b_h)
            outputs.append(h)
        
        return outputs

try:
    sequence = [np.array([1, 0]), np.array([0, 1]), np.array([1, 1])]
    rnn = SimpleRNN(input_dim=2, hidden_dim=5)
    outputs = rnn.forward(sequence)
    print(f"RNN processed {len(outputs)} timesteps")
except Exception as e:
    print(f"RNN error: {e}")


# 6. SEQUENCE-TO-SEQUENCE MAPPING - Map input sequence to output sequence


class Seq2SeqModel:
    """Encoder-decoder for sequence to sequence"""
    def __init__(self):
        self.encoder_states = []
        self.decoder_outputs = []
    
    def encode(self, sequence):
        """Encode input sequence"""
        # Simplified: just aggregate
        encoded = np.mean(sequence, axis=0) if sequence else np.array([0])
        self.encoder_states.append(encoded)
        return encoded
    
    def decode(self, encoded_state, output_len):
        """Decode to output sequence"""
        outputs = [encoded_state * (1 - i*0.1) for i in range(output_len)]
        return outputs

try:
    input_seq = [np.array([1, 2]), np.array([3, 4]), np.array([5, 6])]
    model = Seq2SeqModel()
    
    encoded = model.encode(input_seq)
    output = model.decode(encoded, 2)
    print(f"Seq2Seq decoded {len(output)} outputs")
except Exception as e:
    print(f"Seq2Seq error: {e}")


# 7. ATTENTION MECHANISM - Focus on relevant parts


class AttentionMechanism:
    """Simple attention for sequence modeling"""
    def __init__(self, hidden_dim):
        self.hidden_dim = hidden_dim
        self.W_q = np.random.randn(hidden_dim, hidden_dim) * 0.1
        self.W_k = np.random.randn(hidden_dim, hidden_dim) * 0.1
        self.W_v = np.random.randn(hidden_dim, hidden_dim) * 0.1
    
    def compute_attention(self, query, keys, values):
        """Compute attention weights"""
        scores = np.dot(query, keys.T) / np.sqrt(self.hidden_dim)
        weights = np.exp(scores) / np.sum(np.exp(scores))
        output = np.sum(weights[:, np.newaxis] * values, axis=0)
        return output, weights

try:
    attn = AttentionMechanism(hidden_dim=5)
    query = np.random.randn(5)
    keys = np.random.randn(3, 5)
    values = np.random.randn(3, 5)
    
    output, weights = attn.compute_attention(query, keys, values)
    print(f"Attention output shape: {output.shape}")
except Exception as e:
    print(f"Attention error: {e}")


# 8. SEQUENCE PROBABILITY - Calculate sequence likelihood


class SequenceProbability:
    """Calculate probability of sequences"""
    def __init__(self, vocab):
        self.vocab = vocab
        self.unigram_probs = {}
        self.bigram_probs = defaultdict(dict)
    
    def calculate_sequence_prob(self, tokens):
        """Calculate probability of sequence using bigram model"""
        prob = 1.0
        
        for i in range(len(tokens) - 1):
            bigram = (tokens[i], tokens[i+1])
            if bigram in self.bigram_probs:
                prob *= self.bigram_probs[bigram]
            else:
                prob *= 0.001  # Smoothing
        
        return prob

try:
    sp = SequenceProbability(vocab={"the": 0, "cat": 1, "sat": 2})
    sp.bigram_probs[("the", "cat")] = 0.5
    sp.bigram_probs[("cat", "sat")] = 0.8
    
    tokens = ["the", "cat", "sat"]
    prob = sp.calculate_sequence_prob(tokens)
    print(f"Sequence probability: {prob:.6f}")
except Exception as e:
    print(f"Sequence probability error: {e}")


# 9. BEAM SEARCH - Efficient sequence generation


class BeamSearch:
    """Beam search for sequence generation"""
    def __init__(self, beam_width=3):
        self.beam_width = beam_width
    
    def search(self, start_token, vocab, max_length=5):
        """Generate sequences using beam search"""
        # Simplified: just generate top sequences
        sequences = [[start_token]]
        
        for _ in range(max_length - 1):
            candidates = []
            for seq in sequences:
                for token in vocab:
                    new_seq = seq + [token]
                    score = len(new_seq) * 0.1
                    candidates.append((new_seq, score))
            
            sequences = sorted(candidates, key=lambda x: x[1], reverse=True)
            sequences = [s[0] for s in sequences[:self.beam_width]]
        
        return sequences[:self.beam_width]

try:
    bs = BeamSearch(beam_width=2)
    vocab = ["cat", "dog", "sat", "ran"]
    results = bs.search("the", vocab, max_length=3)
    print(f"Generated {len(results)} sequences")
except Exception as e:
    print(f"Beam search error: {e}")


# 10. SEQUENCE LOSS - Calculate training loss


class SequenceLoss:
    """Loss functions for sequence models"""
    @staticmethod
    def cross_entropy_loss(predictions, targets):
        """Cross-entropy loss for sequence"""
        # predictions: (seq_len, vocab_size)
        # targets: (seq_len,)
        total_loss = 0
        
        for pred, target in zip(predictions, targets):
            pred_prob = pred[target] if target < len(pred) else 0.001
            loss = -np.log(pred_prob + 1e-10)
            total_loss += loss
        
        return total_loss / len(targets)

try:
    preds = np.random.rand(3, 5)  # 3 timesteps, 5 vocab
    preds = preds / preds.sum(axis=1, keepdims=True)  # normalize
    targets = np.array([1, 2, 0])
    
    loss = SequenceLoss.cross_entropy_loss(preds, targets)
    print(f"Sequence loss: {loss:.4f}")
except Exception as e:
    print(f"Sequence loss error: {e}")


# TEST CASES


if __name__ == "__main__":
    print("\n" + "="*70)
    print("PROBABILISTIC NLP AND SEQUENCE MODELS - ALL TESTS COMPLETED")
    print("="*70)
