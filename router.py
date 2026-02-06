from models import ClaimData
from typing import Dict, Any

def determine_route(data: ClaimData) -> Dict[str, Any]:
    reasoning = []
    recommended_route = "Manual Review" # Default safety net

    # 1. Check for Fraud Indicators
    fraud_keywords = ["fraud", "inconsistent", "staged", "scam", "suspicious"]
    if data.incident_description:
        for word in fraud_keywords:
            if word in data.incident_description.lower():
                recommended_route = "Investigation Flag"
                reasoning.append(f"Description features suspicious keyword: '{word}'")
                return {
                    "route": recommended_route,
                    "reasoning": "; ".join(reasoning)
                }

    # 2. Check for Missing Mandatory Fields
    if data.missing_fields:
        recommended_route = "Manual Review"
        reasoning.append(f"Missing mandatory fields: {', '.join(data.missing_fields)}")
        return {
            "route": recommended_route,
            "reasoning": "; ".join(reasoning)
        }

    # 3. Check for Injury (Specialist Queue)
    is_injury = False
    if data.claim_type and "injury" in data.claim_type.lower():
        is_injury = True
    
    if is_injury:
        recommended_route = "Specialist Queue"
        reasoning.append("Claim involves injury")
        return {
            "route": recommended_route,
            "reasoning": "; ".join(reasoning)
        }

    # 4. Check Estimate Threshold
    if data.estimate_amount < 25000:
        recommended_route = "Fast-track"
        reasoning.append(f"Estimate amount ${data.estimate_amount:,.2f} is under $25,000 threshold")
    else:
        recommended_route = "Manual Review"
        reasoning.append(f"Estimate amount ${data.estimate_amount:,.2f} exceeds or equals $25,000 threshold")

    return {
        "route": recommended_route,
        "reasoning": "; ".join(reasoning)
    }
