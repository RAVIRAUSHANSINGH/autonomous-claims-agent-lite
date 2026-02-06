from dataclasses import dataclass, field
from typing import List, Dict, Optional

@dataclass
class ClaimData:
    # Policy Info
    policy_number: Optional[str] = None
    policy_holder_name: Optional[str] = None
    effective_date: Optional[str] = None
    
    # Incident Info
    incident_date: Optional[str] = None
    incident_time: Optional[str] = None
    incident_location: Optional[str] = None
    incident_description: Optional[str] = None
    
    # Asset Details
    estimate_amount: float = 0.0
    
    # Mandatory Fields Checks
    claim_type: str = "Unknown" # e.g., "Injury", "Property Damage"
    
    # Metadata
    missing_fields: List[str] = field(default_factory=list)
    
    def to_dict(self):
        return {
            "policy_number": self.policy_number,
            "policy_holder_name": self.policy_holder_name,
            "incident_date": self.incident_date,
            "incident_time": self.incident_time,
            "incident_location": self.incident_location,
            "description": self.incident_description,
            "estimate_amount": self.estimate_amount,
            "claim_type": self.claim_type
        }
