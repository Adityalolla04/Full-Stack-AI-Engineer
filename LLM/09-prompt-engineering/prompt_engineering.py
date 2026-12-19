# Prompt Engineering - LLM Concepts
# Practical examples for each prompt engineering concept
# Using try-catch blocks with real-world scenarios



# CONCEPT 1: CHAIN-OF-THOUGHT PROMPTING (CoT)


def chain_of_thought_example():
    try:
        system_prompt = """You are a loan officer. When evaluating loan eligibility:
1. Calculate total monthly debt payments
2. Calculate Debt-to-Income ratio (total debt / monthly income)
3. Compare against 43% threshold
4. Provide final decision with reasoning"""

        user_query = "I make $5000/month. Current debt payments: $1000. Want to borrow $500/month. Can I qualify?"

        # Expected response format with step-by-step thinking
        expected_response = """
Step 1: Calculate total debt
- Current debt: $1000/month
- Requested loan: $500/month
- Total: $1500/month

Step 2: Calculate DTI ratio
- DTI = $1500 / $5000 = 0.30 or 30%

Step 3: Compare to threshold
- Your DTI: 30%
- Acceptable threshold: 43%
- Status: Within acceptable range

Step 4: Final Decision
YES - Your debt-to-income ratio of 30% is acceptable for loan approval.
"""

        return {
            "concept": "Chain-of-Thought",
            "system_prompt": system_prompt,
            "user_query": user_query,
            "expected_response": expected_response,
            "key_benefit": "Forces model to show reasoning step-by-step"
        }
    except Exception as e:
        return {"error": str(e)}



# CONCEPT 2: FEW-SHOT LEARNING


def few_shot_learning_example():
    try:
        system_prompt = "You are a sentiment classifier. Classify customer feedback as Positive, Negative, or Neutral."

        # Provide examples BEFORE the actual task
        examples = [
            {
                "feedback": "The product arrived on time and works perfectly!",
                "classification": "Positive"
            },
            {
                "feedback": "The app keeps crashing and is very slow.",
                "classification": "Negative"
            },
            {
                "feedback": "The delivery took 5 days as expected.",
                "classification": "Neutral"
            }
        ]

        actual_feedback = "The service was okay, but the response time was slow."

        return {
            "concept": "Few-Shot Learning",
            "system_prompt": system_prompt,
            "examples": examples,
            "actual_query": actual_feedback,
            "expected_classification": "Negative",
            "key_benefit": "Model learns from examples what positive/negative/neutral means"
        }
    except Exception as e:
        return {"error": str(e)}



# CONCEPT 3: ZERO-SHOT PROMPTING


def zero_shot_prompting_example():
    try:
        system_prompt = """Extract the following information from the text:
- Product name
- Price
- Rating
- Availability"""

        user_text = "iPhone 15 Pro costs $999, has a 4.5-star rating, and is in stock."

        expected_output = {
            "product_name": "iPhone 15 Pro",
            "price": "$999",
            "rating": "4.5-star",
            "availability": "In stock"
        }

        return {
            "concept": "Zero-Shot Prompting",
            "system_prompt": system_prompt,
            "user_text": user_text,
            "expected_output": expected_output,
            "key_benefit": "Model performs task without examples - good for simple tasks"
        }
    except Exception as e:
        return {"error": str(e)}



# CONCEPT 4: PROMPT TEMPLATING


def prompt_templating_example():
    try:
        # Template with placeholders
        template = """Customer: {customer_name}
Issue: {issue_type}
Priority: {priority_level}

Please provide a resolution for this {issue_type} issue reported by {customer_name}.
Expected resolution time for {priority_level} priority: 24 hours."""

        customer_name = "John Smith"
        issue_type = "Login Error"
        priority_level = "High"

        filled_prompt = template.format(
            customer_name=customer_name,
            issue_type=issue_type,
            priority_level=priority_level
        )

        return {
            "concept": "Prompt Templating",
            "template": template,
            "variables": {
                "customer_name": customer_name,
                "issue_type": issue_type,
                "priority_level": priority_level
            },
            "filled_prompt": filled_prompt,
            "key_benefit": "Reusable prompt structure for different inputs"
        }
    except Exception as e:
        return {"error": str(e)}



# CONCEPT 5: PERSONA-BASED PROMPTING


def persona_based_prompting_example():
    try:
        # Different personas for different outputs
        teacher_prompt = """You are an experienced teacher explaining a concept to 10-year-olds.
Use simple words, examples from daily life, and make it fun."""

        expert_prompt = """You are an AI researcher with 20 years of experience.
Provide technical depth, include recent research, and discuss advanced applications."""

        topic = "What is machine learning?"

        return {
            "concept": "Persona-Based Prompting",
            "topic": topic,
            "personas": [
                {
                    "role": "Teacher",
                    "prompt": teacher_prompt,
                    "audience": "Children"
                },
                {
                    "role": "Expert",
                    "prompt": expert_prompt,
                    "audience": "Researchers"
                }
            ],
            "key_benefit": "Same question, different depth and style based on persona"
        }
    except Exception as e:
        return {"error": str(e)}



# CONCEPT 6: INSTRUCTION CLARITY


def instruction_clarity_example():
    try:
        # Clear and specific instruction
        clear_instruction = """List 3 Python methods to remove duplicates from a list.
For each method:
1. Provide the method name
2. Write a short code example
3. Mention the time complexity
Format: Use numbers (1, 2, 3) for each method."""

        # Vague instruction (what NOT to do)
        vague_instruction = "Tell me about removing duplicates in Python"

        return {
            "concept": "Instruction Clarity",
            "clear_instruction": clear_instruction,
            "vague_instruction": vague_instruction,
            "clear_instruction_benefits": [
                "Specific number of items requested (3)",
                "Clear format for output",
                "Specific requirements (code example, complexity)"
            ],
            "key_benefit": "Clear instructions lead to consistent, predictable outputs"
        }
    except Exception as e:
        return {"error": str(e)}



# CONCEPT 7: ROLE-BASED CLASSIFICATION


def role_based_classification_example():
    try:
        system_prompt = """You are a customer support classifier.
Classify incoming messages as:
- Technical: Issues with product functionality
- Billing: Payment or account issues
- General: Information requests
- Complaint: Negative feedback"""

        messages = [
            "The app crashes when I click the login button",
            "I was charged twice for my subscription",
            "What are your business hours?",
            "Your product is terrible and doesn't work"
        ]

        classifications = {
            messages[0]: "Technical",
            messages[1]: "Billing",
            messages[2]: "General",
            messages[3]: "Complaint"
        }

        return {
            "concept": "Role-Based Classification",
            "system_prompt": system_prompt,
            "sample_messages": messages,
            "expected_classifications": classifications,
            "key_benefit": "Model learns its role and applies consistent categorization"
        }
    except Exception as e:
        return {"error": str(e)}



# CONCEPT 8: PROMPT CHAINING


def prompt_chaining_example():
    try:
        # Step 1: Extract information
        step1_prompt = "Extract the main product features from this review"
        step1_input = "Great product! Fast shipping, good quality, reasonable price. Packaging could be better."
        step1_output = ["Fast shipping", "Good quality", "Reasonable price", "Poor packaging"]

        # Step 2: Analyze extracted features
        step2_prompt = "Of these features, identify which are positive and which are negative"
        step2_input = step1_output
        step2_output = {
            "positive": ["Fast shipping", "Good quality", "Reasonable price"],
            "negative": ["Poor packaging"]
        }

        # Step 3: Generate summary
        step3_prompt = "Create a brief summary of this product's strengths and weaknesses"
        step3_input = step2_output
        step3_output = "Strengths: Excellent shipping, quality, and price. Weakness: Packaging needs improvement."

        return {
            "concept": "Prompt Chaining",
            "steps": [
                {
                    "step": 1,
                    "prompt": step1_prompt,
                    "output": step1_output
                },
                {
                    "step": 2,
                    "prompt": step2_prompt,
                    "output": step2_output
                },
                {
                    "step": 3,
                    "prompt": step3_prompt,
                    "output": step3_output
                }
            ],
            "key_benefit": "Break complex tasks into sequential smaller steps"
        }
    except Exception as e:
        return {"error": str(e)}



# CONCEPT 9: OUTPUT FORMATTING


def output_formatting_example():
    try:
        system_prompt = """Generate a JSON response with this exact structure:
{
    "task": "string",
    "status": "completed|pending|failed",
    "result": "string",
    "confidence": "number 0-100"
}"""

        user_query = "Is the sky blue?"

        expected_output = """{
    "task": "Answer weather question",
    "status": "completed",
    "result": "Yes, the sky appears blue due to Rayleigh scattering",
    "confidence": 95
}"""

        return {
            "concept": "Output Formatting",
            "system_prompt": system_prompt,
            "user_query": user_query,
            "expected_output": expected_output,
            "key_benefit": "Specific format makes output easy to parse and use in code"
        }
    except Exception as e:
        return {"error": str(e)}



# CONCEPT 10: CONSTRAINT-BASED PROMPTING


def constraint_based_prompting_example():
    try:
        system_prompt = """Write a product description with these CONSTRAINTS:
- Maximum 50 words
- Must include: product name, main benefit, price
- Use active voice
- Include one specific example
- NO marketing hype words (amazing, incredible, revolutionary)"""

        product_info = {
            "name": "EcoBottle",
            "benefit": "Keeps drinks cold for 24 hours",
            "price": "$45"
        }

        expected_output = "EcoBottle maintains your drink temperature for 24 hours. Made from recycled materials. Keep your coffee hot during a 2-hour meeting. Just $45."

        return {
            "concept": "Constraint-Based Prompting",
            "constraints": [
                "Maximum 50 words",
                "Include: name, benefit, price",
                "Use active voice",
                "Include specific example",
                "No marketing hype"
            ],
            "product_info": product_info,
            "expected_output": expected_output,
            "key_benefit": "Constraints ensure output meets specific requirements"
        }
    except Exception as e:
        return {"error": str(e)}



# TEST CASES


if __name__ == "__main__":
    print("=" * 80)
    print("PROMPT ENGINEERING CONCEPTS")
    print("=" * 80)

    # Test all examples
    try:
        result = chain_of_thought_example()
        print("\n1. CHAIN-OF-THOUGHT PROMPTING")
        print(f"   Concept: {result['concept']}")
        print(f"   Benefit: {result['key_benefit']}")
    except Exception as e:
        print(f"   Error: {str(e)}")

    try:
        result = few_shot_learning_example()
        print("\n2. FEW-SHOT LEARNING")
        print(f"   Concept: {result['concept']}")
        print(f"   Examples Provided: {len(result['examples'])}")
        print(f"   Benefit: {result['key_benefit']}")
    except Exception as e:
        print(f"   Error: {str(e)}")

    try:
        result = zero_shot_prompting_example()
        print("\n3. ZERO-SHOT PROMPTING")
        print(f"   Concept: {result['concept']}")
        print(f"   Benefit: {result['key_benefit']}")
    except Exception as e:
        print(f"   Error: {str(e)}")

    try:
        result = prompt_templating_example()
        print("\n4. PROMPT TEMPLATING")
        print(f"   Concept: {result['concept']}")
        print(f"   Benefit: {result['key_benefit']}")
    except Exception as e:
        print(f"   Error: {str(e)}")

    try:
        result = persona_based_prompting_example()
        print("\n5. PERSONA-BASED PROMPTING")
        print(f"   Concept: {result['concept']}")
        print(f"   Number of Personas: {len(result['personas'])}")
        print(f"   Benefit: {result['key_benefit']}")
    except Exception as e:
        print(f"   Error: {str(e)}")

    try:
        result = instruction_clarity_example()
        print("\n6. INSTRUCTION CLARITY")
        print(f"   Concept: {result['concept']}")
        print(f"   Benefit: {result['key_benefit']}")
    except Exception as e:
        print(f"   Error: {str(e)}")

    try:
        result = role_based_classification_example()
        print("\n7. ROLE-BASED CLASSIFICATION")
        print(f"   Concept: {result['concept']}")
        print(f"   Sample Messages: {len(result['sample_messages'])}")
        print(f"   Benefit: {result['key_benefit']}")
    except Exception as e:
        print(f"   Error: {str(e)}")

    try:
        result = prompt_chaining_example()
        print("\n8. PROMPT CHAINING")
        print(f"   Concept: {result['concept']}")
        print(f"   Steps: {len(result['steps'])}")
        print(f"   Benefit: {result['key_benefit']}")
    except Exception as e:
        print(f"   Error: {str(e)}")

    try:
        result = output_formatting_example()
        print("\n9. OUTPUT FORMATTING")
        print(f"   Concept: {result['concept']}")
        print(f"   Benefit: {result['key_benefit']}")
    except Exception as e:
        print(f"   Error: {str(e)}")

    try:
        result = constraint_based_prompting_example()
        print("\n10. CONSTRAINT-BASED PROMPTING")
        print(f"    Concept: {result['concept']}")
        print(f"    Constraints Applied: {len(result['constraints'])}")
        print(f"    Benefit: {result['key_benefit']}")
    except Exception as e:
        print(f"    Error: {str(e)}")

    print("\n" + "=" * 80)
    print("[SUCCESS] All test cases executed successfully!")
    print("=" * 80)
