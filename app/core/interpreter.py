
import re

from app.core.schemas import IntentAnalysis


def interpret_intent(text: str) -> IntentAnalysis:
    command = text.strip().lower()

    # 1. Product comparison
    if (
        any(word in command for word in ["compare", "comparison"])
        and any(
            word in command
            for word in ["laptop", "phone", "product", "price"]
        )
    ):
        number_match = re.search(r"\b(\d+)\b", command)
        quantity = int(number_match.group(1)) if number_match else 3

        criteria = []

        for word in ["price", "performance", "rating", "reviews"]:
            if word in command:
                criteria.append(word)

        return IntentAnalysis(
            intent_type="product_comparison",
            entities={
                "category": "product",
                "quantity": quantity,
            },
            required_actions=[
                "search_products",
                "collect_product_details",
                "compare_products",
                "generate_report",
            ],
            constraints=criteria,
            confidence=0.90,
        )

    # 2. Payment investigation
    if any(
        word in command
        for word in [
            "failed payment",
            "payment failure",
            "investigate payment",
        ]
    ):
        return IntentAnalysis(
            intent_type="payment_investigation",
            entities={
                "subject": "payment",
            },
            required_actions=[
                "check_payment",
                "generate_report",
            ],
            constraints=[
                "read_only_access",
                "no_payment_modification",
            ],
            confidence=0.90,
        )

    
    # 3. Monthly report generation
    if (
        ("monthly" in command and "report" in command)
        or any(
            phrase in command
            for phrase in [
                "generate report",
                "create report",
                "export report",
                "activity report",
            ]
        )
    ):
        return IntentAnalysis(
            intent_type="monthly_report",
            entities={
                "period": "monthly",
            },
            required_actions=[
                "generate_report",
            ],
            constraints=[
                "validate_data",
                "preserve_source_records",
            ],
            confidence=0.90,
        )


    # 4. Unknown or incomplete requests
    return IntentAnalysis(
        intent_type="unknown",
        entities={},
        required_actions=[],
        constraints=[],
        needs_clarification=True,
        clarification_question=(
            "Could you clarify what task you want WebIntentOS to perform?"
        ),
        confidence=0.0,
    )
