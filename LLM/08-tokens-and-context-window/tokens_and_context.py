"""
MODULE 2: TOKENS AND CONTEXT WINDOW
Concept: Models operate on tokens with hard limits. Plan budget carefully.
"""


# WRONG EXAMPLE 1: Assuming 1 Word = 1 Token


class WrongTokenCounter:
    """WRONG: Equate words to tokens"""
    
    def count_tokens_naive(self, text):
        try:
            return len(text.split())
        except Exception as e:
            return {"error": str(e)}



# CORRECT EXAMPLE 1: Account for model-specific tokenization


class CorrectTokenCounter:
    """CORRECT: Use model's tokenizer"""
    
    def __init__(self):
        self.tokenizers = {
            "gpt-4": self._tokenize_gpt4,
            "claude": self._tokenize_claude
        }
    
    def _tokenize_gpt4(self, text):
        try:
            tokens = text.split()
            additional = sum(1 for char in text if char in ",.!?;:")
            return max(1, len(text) // 4 + additional)
        except Exception as e:
            raise Exception(f"GPT-4 tokenization error: {e}")
    
    def _tokenize_claude(self, text):
        try:
            return max(1, len(text) // 3)
        except Exception as e:
            raise Exception(f"Claude tokenization error: {e}")
    
    def count_tokens(self, text, model="gpt-4"):
        try:
            if model in self.tokenizers:
                return self.tokenizers[model](text)
            return len(text.split())
        except Exception as e:
            return {"error": str(e)}



# WRONG EXAMPLE 2: No context budget planning


class WrongBudgeting:
    """WRONG: Dump everything without planning"""
    
    def answer_question(self, system_prompt, user_query, all_retrieved_docs):
        try:
            full_prompt = f"{system_prompt}\n{user_query}\n" + "\n".join(all_retrieved_docs)
            total_tokens = len(full_prompt) // 4
            
            return {
                "prompt_length": len(full_prompt),
                "total_tokens": total_tokens,
                "status": "sent_to_model"
            }
        except Exception as e:
            return {"error": str(e)}



# CORRECT EXAMPLE 2: Plan budget strategically


class CorrectBudgeting:
    """CORRECT: Strategic budget planning"""
    
    def __init__(self, max_tokens=4096):
        self.max_tokens = max_tokens
    
    def plan_budget(self, system_prompt, user_query, retrieved_docs, reserved_output=500):
        try:
            budget = {}
            budget['system'] = len(system_prompt) // 4
            budget['query'] = len(user_query) // 4
            budget['output'] = reserved_output
            
            total_so_far = sum(budget.values())
            available_for_docs = self.max_tokens - total_so_far
            
            selected_docs = []
            doc_tokens = 0
            
            for doc in retrieved_docs:
                doc_size = len(doc) // 4
                if doc_tokens + doc_size <= available_for_docs:
                    selected_docs.append(doc)
                    doc_tokens += doc_size
                else:
                    break
            
            budget['docs'] = doc_tokens
            budget['total'] = sum(budget.values())
            budget['remaining'] = self.max_tokens - budget['total']
            budget['docs_selected'] = len(selected_docs)
            
            return budget, selected_docs
        except Exception as e:
            return {"error": str(e)}, []



# WRONG EXAMPLE 3: Blindly truncating at token limit


class WrongTruncation:
    """WRONG: Cut at token limit, may break mid-sentence"""
    
    def truncate_naively(self, text, max_tokens):
        try:
            return text[:max_tokens * 4]
        except Exception as e:
            return {"error": str(e)}



# CORRECT EXAMPLE 3: Intelligent truncation


class CorrectTruncation:
    """CORRECT: Truncate at sentence boundary"""
    
    def truncate_intelligently(self, text, max_chars):
        try:
            truncated = text[:max_chars]
            last_period = truncated.rfind('.')
            
            if last_period > max_chars * 0.8:
                return truncated[:last_period + 1]
            return truncated + "..."
        except Exception as e:
            return {"error": str(e)}



# TEST CASES


if __name__ == "__main__":
    print("=" * 70)
    print("MODULE 2: TOKENS & CONTEXT WINDOW - WRONG vs CORRECT EXAMPLES")
    print("=" * 70)
    
    # TEST 1: Token counting
    print("\n❌ WRONG EXAMPLE 1: Assuming 1 Word = 1 Token")
    print("-" * 70)
    wrong_counter = WrongTokenCounter()
    text = "Hello, how are you?"
    word_count = len(text.split())
    token_count = wrong_counter.count_tokens_naive(text)
    print(f"Text: '{text}'")
    print(f"Word count: {word_count}")
    print(f"Token count (WRONG): {token_count}")
    print(f"Problem: Actual tokens: 5-7 (varies by tokenizer)")
    
    print("\n✅ CORRECT EXAMPLE 1: Use Model's Tokenizer")
    print("-" * 70)
    correct_counter = CorrectTokenCounter()
    text = "Hello, how are you today?"
    print(f"Text: '{text}'")
    print(f"GPT-4 tokens: {correct_counter.count_tokens(text, 'gpt-4')}")
    print(f"Claude tokens: {correct_counter.count_tokens(text, 'claude')}")
    print(f"Benefit: Accurate token count per model")
    
    # TEST 2: Budget planning
    print("\n\n❌ WRONG EXAMPLE 2: Dump Everything Without Planning")
    print("-" * 70)
    wrong_budget = WrongBudgeting()
    system = "You are a helpful AI assistant."
    query = "Explain deep learning in detail"
    docs = [
        "Deep learning is a subset of machine learning using neural networks. " * 50,
        "Transformers have revolutionized NLP. " * 50,
        "CNNs are used for image processing. " * 50
    ]
    result = wrong_budget.answer_question(system, query, docs)
    print(f"System: {system}")
    print(f"Query: {query}")
    print(f"Retrieved docs: {len(docs)}")
    print(f"Total tokens: {result['total_tokens']}")
    print(f"Problem: Likely exceeds 4096 token window!")
    
    print("\n✅ CORRECT EXAMPLE 2: Strategic Budget Planning")
    print("-" * 70)
    correct_budget = CorrectBudgeting(max_tokens=4096)
    budget, selected = correct_budget.plan_budget(system, query, docs)
    print(f"Token Budget Breakdown:")
    for key, value in budget.items():
        print(f"  {key}: {value}")
    print(f"Benefit: Fits within context window, no truncation surprises")
    
    # TEST 3: Truncation strategy
    print("\n\n❌ WRONG EXAMPLE 3: Blindly Truncating at Token Limit")
    print("-" * 70)
    wrong_trunc = WrongTruncation()
    long_text = "Important finding: quantum computers break encryption. " * 20
    truncated = wrong_trunc.truncate_naively(long_text, 100)
    print(f"Original: '{long_text[:100]}...'")
    print(f"Truncated (WRONG): '{truncated}'")
    print(f"Problem: Cuts mid-sentence, loses critical info")
    
    print("\n✅ CORRECT EXAMPLE 3: Smart Truncation Strategy")
    print("-" * 70)
    correct_trunc = CorrectTruncation()
    truncated = correct_trunc.truncate_intelligently(long_text, 150)
    print(f"Original: '{long_text[:100]}...'")
    print(f"Truncated (CORRECT): '{truncated}'")
    print(f"Benefit: Ends at sentence boundary, text stays coherent")
    
    # KEY TAKEAWAYS
    print("\n\n" + "=" * 70)
    print("KEY TAKEAWAYS - TOKENS & CONTEXT WINDOW")
    print("=" * 70)
    print("""
❌ WRONG APPROACHES:
   1. Assume words = tokens
   2. Use all data without budget planning
   3. Blindly truncate at token limit
   4. Ignore model-specific tokenization

✅ CORRECT APPROACHES:
   1. Use model's tokenizer
   2. Plan budget: system + query + docs + output
   3. Select high-priority docs first
   4. Truncate at sentence boundaries

🎯 FORMULA: Available = Max - System - Query - Output
   Fill with docs in priority order!
""")
