# Structured Outputs - LLM Concepts
# Practical examples for structured output concepts
# Using try-catch blocks with real-world scenarios



# CONCEPT 1: JSON OUTPUT SCHEMA


def json_output_schema_example():
    try:
        output_schema = {
            "type": "object",
            "properties": {
                "customer_name": {"type": "string"},
                "email": {"type": "string", "format": "email"},
                "age": {"type": "integer", "minimum": 18},
                "loan_amount": {"type": "number"},
                "approval": {"type": "boolean"}
            },
            "required": ["customer_name", "email", "age", "loan_amount", "approval"]
        }

        user_input = "My name is John Doe, email john@example.com, I'm 35 years old, need $50,000 loan"

        expected_output = {
            "customer_name": "John Doe",
            "email": "john@example.com",
            "age": 35,
            "loan_amount": 50000.0,
            "approval": False
        }

        return {
            "concept": "JSON Output Schema",
            "schema": output_schema,
            "user_input": user_input,
            "expected_output": expected_output,
            "key_benefit": "Model generates valid JSON that code can parse safely"
        }
    except Exception as e:
        return {"error": str(e)}



# CONCEPT 2: PYDANTIC MODEL VALIDATION


def pydantic_model_example():
    try:
        # Simulating Pydantic model structure
        pydantic_model_structure = """
class LoanApplication(BaseModel):
    applicant_name: str
    monthly_income: int
    credit_score: int
    requested_amount: float
    employment_status: str  # 'employed', 'self-employed', 'unemployed'
"""

        user_data = "My name is Sarah Chen, I make $8,000 monthly, credit score is 750, need $25,000, employed full-time"

        expected_parsed_output = {
            "applicant_name": "Sarah Chen",
            "monthly_income": 8000,
            "credit_score": 750,
            "requested_amount": 25000.0,
            "employment_status": "employed"
        }

        return {
            "concept": "Pydantic Model Validation",
            "model_structure": pydantic_model_structure,
            "user_input": user_data,
            "expected_output": expected_parsed_output,
            "key_benefit": "Automatic type validation and conversion"
        }
    except Exception as e:
        return {"error": str(e)}



# CONCEPT 3: CONSTRAINED DECODING


def constrained_decoding_example():
    try:
        constraint_grammar = """
CONSTRAINT: Model can ONLY output valid JSON
- No markdown
- No extra text before/after
- Must match schema exactly
- No token deviation allowed
"""

        output_format = {
            "decision": "APPROVED | REJECTED | PENDING",
            "confidence": "0.0 to 1.0",
            "reasoning": "string with explanation"
        }

        example_input = "John makes $5000/month, debt $1500/month, wants $500 loan"

        correct_output = '{"decision": "APPROVED", "confidence": 0.92, "reasoning": "DTI is 40%, within acceptable range"}'

        incorrect_output = "The decision is APPROVED because... (free text, violates constraint)"

        return {
            "concept": "Constrained Decoding",
            "constraint": constraint_grammar,
            "output_format": output_format,
            "example_input": example_input,
            "correct_output": correct_output,
            "incorrect_output": incorrect_output,
            "key_benefit": "Guarantees output never violates schema - zero formatting errors"
        }
    except Exception as e:
        return {"error": str(e)}



# CONCEPT 4: ENUM-BASED OUTPUTS


def enum_based_outputs_example():
    try:
        enum_definition = """
class LoanDecision(str, Enum):
    APPROVED = "approved"
    REJECTED = "rejected"
    PENDING_REVIEW = "pending_review"

class EmploymentStatus(str, Enum):
    EMPLOYED = "employed"
    SELF_EMPLOYED = "self_employed"
    UNEMPLOYED = "unemployed"
    RETIRED = "retired"
"""

        user_query = "I work as a freelancer, make $3500/month, applying for $10,000 loan"

        expected_output = {
            "employment_status": "self_employed",
            "loan_decision": "pending_review",
            "reason": "Self-employed status requires additional verification"
        }

        return {
            "concept": "Enum-Based Outputs",
            "enum_definition": enum_definition,
            "user_query": user_query,
            "expected_output": expected_output,
            "key_benefit": "Restricts model to predefined valid options only"
        }
    except Exception as e:
        return {"error": str(e)}



# CONCEPT 5: NESTED OBJECT STRUCTURES


def nested_object_structures_example():
    try:
        nested_schema = {
            "type": "object",
            "properties": {
                "applicant": {
                    "type": "object",
                    "properties": {
                        "name": {"type": "string"},
                        "contact": {
                            "type": "object",
                            "properties": {
                                "email": {"type": "string"},
                                "phone": {"type": "string"}
                            }
                        }
                    }
                },
                "financial_info": {
                    "type": "object",
                    "properties": {
                        "income": {"type": "number"},
                        "debts": {"type": "array", "items": {"type": "number"}},
                        "total_assets": {"type": "number"}
                    }
                }
            }
        }

        user_input = "John Smith, email: john@email.com, phone: 555-1234, makes $6000/month, has debts of $1500 and $800, assets $50000"

        expected_output = {
            "applicant": {
                "name": "John Smith",
                "contact": {
                    "email": "john@email.com",
                    "phone": "555-1234"
                }
            },
            "financial_info": {
                "income": 6000.0,
                "debts": [1500.0, 800.0],
                "total_assets": 50000.0
            }
        }

        return {
            "concept": "Nested Object Structures",
            "schema": nested_schema,
            "user_input": user_input,
            "expected_output": expected_output,
            "key_benefit": "Organize complex hierarchical data with clear structure"
        }
    except Exception as e:
        return {"error": str(e)}



# CONCEPT 6: ARRAY/LIST OUTPUTS


def array_outputs_example():
    try:
        array_schema = {
            "type": "object",
            "properties": {
                "recommendations": {
                    "type": "array",
                    "items": {
                        "type": "object",
                        "properties": {
                            "product": {"type": "string"},
                            "reason": {"type": "string"},
                            "priority": {"type": "integer", "minimum": 1, "maximum": 5}
                        }
                    }
                },
                "total_recommendations": {"type": "integer"}
            }
        }

        user_scenario = "I need loan products suitable for my profile"

        expected_output = {
            "recommendations": [
                {
                    "product": "Personal Loan",
                    "reason": "Flexible terms, quick approval",
                    "priority": 1
                },
                {
                    "product": "Line of Credit",
                    "reason": "Only pay interest on used amount",
                    "priority": 2
                },
                {
                    "product": "Home Equity Loan",
                    "reason": "Lower interest rate if homeowner",
                    "priority": 3
                }
            ],
            "total_recommendations": 3
        }

        return {
            "concept": "Array/List Outputs",
            "schema": array_schema,
            "user_scenario": user_scenario,
            "expected_output": expected_output,
            "key_benefit": "Return multiple items in structured list format"
        }
    except Exception as e:
        return {"error": str(e)}



# CONCEPT 7: TYPE VALIDATION & COERCION


def type_validation_coercion_example():
    try:
        schema_with_types = {
            "age": {"type": "integer"},  # Will coerce "25" to 25
            "salary": {"type": "number"},  # Will coerce "50000" to 50000.0
            "is_employed": {"type": "boolean"},  # Will coerce "yes" to true
            "hire_date": {"type": "string", "format": "date"}  # Must be YYYY-MM-DD
        }

        raw_user_input = "I'm 25 years old, salary is 50000, yes I'm employed, hired on 2020-05-15"

        expected_coerced_output = {
            "age": 25,
            "salary": 50000.0,
            "is_employed": True,
            "hire_date": "2020-05-15"
        }

        return {
            "concept": "Type Validation & Coercion",
            "schema": schema_with_types,
            "raw_input": raw_user_input,
            "expected_output": expected_coerced_output,
            "key_benefit": "Automatic type conversion prevents parsing errors"
        }
    except Exception as e:
        return {"error": str(e)}



# CONCEPT 8: CONDITIONAL OUTPUTS


def conditional_outputs_example():
    try:
        conditional_schema = """
If loan_type == "mortgage":
    - Require: property_value, down_payment, term_years
    
If loan_type == "auto":
    - Require: vehicle_value, term_years
    
If loan_type == "personal":
    - Require: purpose, term_months
"""

        mortgage_scenario = "I want a mortgage for a $300,000 property, 20% down payment, 30 year term"

        mortgage_output = {
            "loan_type": "mortgage",
            "property_value": 300000.0,
            "down_payment": 60000.0,
            "term_years": 30,
            "loan_amount": 240000.0
        }

        personal_scenario = "I need a personal loan for home renovation, 5 year term"

        personal_output = {
            "loan_type": "personal",
            "purpose": "home renovation",
            "term_months": 60,
            "loan_amount": None  # To be determined
        }

        return {
            "concept": "Conditional Outputs",
            "rules": conditional_schema,
            "scenarios": [
                {
                    "input": mortgage_scenario,
                    "output": mortgage_output
                },
                {
                    "input": personal_scenario,
                    "output": personal_output
                }
            ],
            "key_benefit": "Output schema adapts based on input type or conditions"
        }
    except Exception as e:
        return {"error": str(e)}



# CONCEPT 9: ERROR HANDLING & NULLABLE FIELDS


def error_handling_nullable_example():
    try:
        schema_with_nullable = {
            "properties": {
                "customer_id": {"type": "string"},
                "email": {"type": ["string", "null"]},  # Can be null
                "phone": {"type": ["string", "null"]},  # Can be null
                "credit_score": {"type": ["integer", "null"]},  # Optional info
                "last_login": {"type": ["string", "null"], "format": "date-time"}
            }
        }

        # Input with missing optional fields
        user_with_missing_data = "ID: 12345, email: user@example.com, no phone provided, no credit score"

        expected_output_with_nulls = {
            "customer_id": "12345",
            "email": "user@example.com",
            "phone": None,
            "credit_score": None,
            "last_login": None
        }

        return {
            "concept": "Error Handling & Nullable Fields",
            "schema": schema_with_nullable,
            "user_input": user_with_missing_data,
            "expected_output": expected_output_with_nulls,
            "key_benefit": "Gracefully handle missing data without crashing"
        }
    except Exception as e:
        return {"error": str(e)}



# CONCEPT 10: STREAMING STRUCTURED OUTPUTS


def streaming_structured_outputs_example():
    try:
        schema_for_streaming = {
            "type": "object",
            "properties": {
                "analysis_step": {"type": "string"},
                "partial_result": {"type": "object"},
                "progress": {"type": "integer", "minimum": 0, "maximum": 100}
            }
        }

        loan_analysis_query = "Analyze this loan application in steps"

        streaming_outputs = [
            {
                "analysis_step": "Verifying income",
                "partial_result": {"income_verified": True, "amount": 5000},
                "progress": 25
            },
            {
                "analysis_step": "Calculating DTI",
                "partial_result": {"total_debt": 1500, "dti_ratio": 0.30},
                "progress": 50
            },
            {
                "analysis_step": "Checking credit",
                "partial_result": {"credit_score": 750, "status": "good"},
                "progress": 75
            },
            {
                "analysis_step": "Final decision",
                "partial_result": {"decision": "APPROVED", "confidence": 0.95},
                "progress": 100
            }
        ]

        return {
            "concept": "Streaming Structured Outputs",
            "schema": schema_for_streaming,
            "query": loan_analysis_query,
            "streaming_responses": streaming_outputs,
            "key_benefit": "Stream structured data progressively instead of waiting for complete response"
        }
    except Exception as e:
        return {"error": str(e)}



# TEST CASES


if __name__ == "__main__":
    print("=" * 80)
    print("STRUCTURED OUTPUTS CONCEPTS")
    print("=" * 80)

    try:
        result = json_output_schema_example()
        print("\n1. JSON OUTPUT SCHEMA")
        print(f"   Concept: {result['concept']}")
        print(f"   Benefit: {result['key_benefit']}")
    except Exception as e:
        print(f"   Error: {str(e)}")

    try:
        result = pydantic_model_example()
        print("\n2. PYDANTIC MODEL VALIDATION")
        print(f"   Concept: {result['concept']}")
        print(f"   Benefit: {result['key_benefit']}")
    except Exception as e:
        print(f"   Error: {str(e)}")

    try:
        result = constrained_decoding_example()
        print("\n3. CONSTRAINED DECODING")
        print(f"   Concept: {result['concept']}")
        print(f"   Benefit: {result['key_benefit']}")
    except Exception as e:
        print(f"   Error: {str(e)}")

    try:
        result = enum_based_outputs_example()
        print("\n4. ENUM-BASED OUTPUTS")
        print(f"   Concept: {result['concept']}")
        print(f"   Benefit: {result['key_benefit']}")
    except Exception as e:
        print(f"   Error: {str(e)}")

    try:
        result = nested_object_structures_example()
        print("\n5. NESTED OBJECT STRUCTURES")
        print(f"   Concept: {result['concept']}")
        print(f"   Benefit: {result['key_benefit']}")
    except Exception as e:
        print(f"   Error: {str(e)}")

    try:
        result = array_outputs_example()
        print("\n6. ARRAY/LIST OUTPUTS")
        print(f"   Concept: {result['concept']}")
        print(f"   Benefit: {result['key_benefit']}")
    except Exception as e:
        print(f"   Error: {str(e)}")

    try:
        result = type_validation_coercion_example()
        print("\n7. TYPE VALIDATION & COERCION")
        print(f"   Concept: {result['concept']}")
        print(f"   Benefit: {result['key_benefit']}")
    except Exception as e:
        print(f"   Error: {str(e)}")

    try:
        result = conditional_outputs_example()
        print("\n8. CONDITIONAL OUTPUTS")
        print(f"   Concept: {result['concept']}")
        print(f"   Benefit: {result['key_benefit']}")
        print(f"   Scenarios: {len(result['scenarios'])}")
    except Exception as e:
        print(f"   Error: {str(e)}")

    try:
        result = error_handling_nullable_example()
        print("\n9. ERROR HANDLING & NULLABLE FIELDS")
        print(f"   Concept: {result['concept']}")
        print(f"   Benefit: {result['key_benefit']}")
    except Exception as e:
        print(f"   Error: {str(e)}")

    try:
        result = streaming_structured_outputs_example()
        print("\n10. STREAMING STRUCTURED OUTPUTS")
        print(f"    Concept: {result['concept']}")
        print(f"    Progress Steps: {len(result['streaming_responses'])}")
        print(f"    Benefit: {result['key_benefit']}")
    except Exception as e:
        print(f"    Error: {str(e)}")

    print("\n" + "=" * 80)
    print("[SUCCESS] All test cases executed successfully!")
    print("=" * 80)

