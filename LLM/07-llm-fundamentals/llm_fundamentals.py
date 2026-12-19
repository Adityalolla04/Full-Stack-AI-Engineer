"""
MODULE 1: LLM FUNDAMENTALS
Concept: Models predict tokens, not facts. Fluent ≠ Accurate.
"""


# WRONG EXAMPLE 1: Trusting model confidence


class WrongApproach1:
    """WRONG: Just generate response without verification"""
    
    def answer_question(self, question):
        try:
            if "capital" in question.lower():
                return {
                    "answer": "The capital of France is Paris",
                    "confidence": 0.95,
                    "approach": "Just generate response without verification"
                }
            return {"error": "Question not found"}
        except Exception as e:
            return {"error": str(e)}



# CORRECT EXAMPLE 1: Verify with ground truth


class CorrectApproach1:
    """CORRECT: Check against verified facts"""
    
    def __init__(self):
        self.verified_facts = {
            "capital of France": "Paris",
            "capital of Germany": "Berlin",
            "capital of Japan": "Tokyo"
        }
    
    def answer_question(self, question):
        try:
            answer = "I don't know"
            confidence = 0.0
            source = "none"
            
            for fact, value in self.verified_facts.items():
                if fact in question.lower():
                    answer = value
                    confidence = 1.0
                    source = "verified_database"
                    break
            
            return {
                "answer": answer,
                "confidence": confidence,
                "source": source
            }
        except Exception as e:
            return {"error": str(e)}



# WRONG EXAMPLE 2: Assuming all outputs are reliable


class WrongApproach2:
    """WRONG: Use LLM output directly without fact-checking"""
    
    def process_user_query(self, query):
        try:
            responses = {
                "quantum": "Quantum computers can break all encryption instantly",
                "AI": "AI is definitely going to destroy humanity",
                "vaccines": "Vaccines have microchips in them"
            }
            
            for key in responses:
                if key in query.lower():
                    return {
                        "response": responses[key],
                        "verified": True
                    }
            
            return {"error": "Query not found"}
        except Exception as e:
            return {"error": str(e)}



# CORRECT EXAMPLE 2: Fact-check and add sources


class CorrectApproach2:
    """CORRECT: Verify facts and cite sources"""
    
    def __init__(self):
        self.fact_database = {
            "quantum": {
                "claim": "Quantum computers are powerful but limited",
                "truth": "Quantum computers excel at specific problems, not all tasks",
                "source": "MIT, 2024"
            },
            "AI": {
                "claim": "AI is a tool that needs careful governance",
                "truth": "AI systems have both benefits and risks requiring oversight",
                "source": "Stanford AI Index, 2024"
            }
        }
    
    def process_user_query(self, query):
        try:
            response = {
                "claim": "Unknown",
                "verified_statement": "No verified information",
                "source": "none",
                "confidence": 0.0
            }
            
            for key, info in self.fact_database.items():
                if key in query.lower():
                    response = {
                        "claim": info["claim"],
                        "verified_statement": info["truth"],
                        "source": info["source"],
                        "confidence": 0.95
                    }
            
            return response
        except Exception as e:
            return {"error": str(e)}



# WRONG EXAMPLE 3: Ignoring context in RAG


class WrongApproach3:
    """WRONG: Ignore the provided context, use only training data"""
    
    def answer_with_context(self, question, context):
        try:
            generic_answer = "Machine learning is a field of AI"
            return {
                "answer": generic_answer,
                "used_context": False
            }
        except Exception as e:
            return {"error": str(e)}



# CORRECT EXAMPLE 3: Use provided context first


class CorrectApproach3:
    """CORRECT: Use provided context, cite it"""
    
    def answer_with_context(self, question, context):
        try:
            if context:
                answer = {
                    "answer": f"Based on the provided information: {context}",
                    "used_context": True,
                    "source": "provided_context"
                }
            else:
                answer = {
                    "answer": "No context provided",
                    "used_context": False,
                    "source": "none"
                }
            
            return answer
        except Exception as e:
            return {"error": str(e)}



# TEST CASES


if __name__ == "__main__":
    print("=" * 70)
    print("MODULE 1: LLM FUNDAMENTALS - WRONG vs CORRECT EXAMPLES")
    print("=" * 70)
    
    # TEST 1: Trusting confidence alone
    print("\n❌ WRONG EXAMPLE 1: Trusting Confidence Alone")
    print("-" * 70)
    wrong1 = WrongApproach1()
    result = wrong1.answer_question("What is capital of France?")
    print(f"Question: What is capital of France?")
    print(f"Answer: {result}")
    print(f"Problem: Model sounds confident but could be wrong!")
    
    print("\n✅ CORRECT EXAMPLE 1: Verify with Ground Truth")
    print("-" * 70)
    correct1 = CorrectApproach1()
    result = correct1.answer_question("What is capital of France?")
    print(f"Question: What is capital of France?")
    print(f"Answer: {result}")
    print(f"Benefit: Only claims certainty for verified facts")
    
    # TEST 2: Assuming all outputs are reliable
    print("\n\n❌ WRONG EXAMPLE 2: Assuming All Outputs Are Reliable")
    print("-" * 70)
    wrong2 = WrongApproach2()
    result = wrong2.process_user_query("Tell me about quantum computers")
    print(f"Query: Tell me about quantum computers")
    print(f"Response: {result}")
    print(f"Problem: Spreads misinformation without fact-checking!")
    
    print("\n✅ CORRECT EXAMPLE 2: Fact-Check and Add Sources")
    print("-" * 70)
    correct2 = CorrectApproach2()
    result = correct2.process_user_query("Tell me about quantum computers")
    print(f"Query: Tell me about quantum computers")
    print(f"Response: {result}")
    print(f"Benefit: Factually accurate with cited sources")
    
    # TEST 3: Ignoring context in RAG
    print("\n\n❌ WRONG EXAMPLE 3: Ignoring Provided Context (RAG)")
    print("-" * 70)
    wrong3 = WrongApproach3()
    context = "Our company uses machine learning for fraud detection, with 99.5% accuracy"
    result = wrong3.answer_with_context("How does our company use ML?", context)
    print(f"Question: How does our company use ML?")
    print(f"Context provided: {context}")
    print(f"Answer: {result}")
    print(f"Problem: Ignores company-specific information!")
    
    print("\n✅ CORRECT EXAMPLE 3: Prioritize Provided Context (RAG)")
    print("-" * 70)
    correct3 = CorrectApproach3()
    result = correct3.answer_with_context("How does our company use ML?", context)
    print(f"Question: How does our company use ML?")
    print(f"Context provided: {context}")
    print(f"Answer: {result}")
    print(f"Benefit: Uses company-specific information accurately")
    
    # KEY TAKEAWAYS
    print("\n\n" + "=" * 70)
    print("KEY TAKEAWAYS - LLM FUNDAMENTALS")
    print("=" * 70)
    print("""
❌ WRONG APPROACHES:
   1. Trust model confidence alone
   2. Use output without verification
   3. Ignore provided context
   4. Assume fluent text = accurate

✅ CORRECT APPROACHES:
   1. Verify against ground truth
   2. Fact-check and cite sources
   3. Prioritize provided context (RAG)
   4. Test on fixed evaluation set

🎯 PRINCIPLE: Confidence ≠ Correctness
""")
