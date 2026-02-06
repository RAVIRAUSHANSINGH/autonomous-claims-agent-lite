import re
import sys
try:
    import pypdf
except ImportError:
    import PyPDF2 as pypdf

from models import ClaimData

def extract_text_from_pdf(pdf_path: str) -> str:
    try:
        reader = pypdf.PdfReader(pdf_path)
        text = ""
        for page in reader.pages:
            text += page.extract_text() + "\n"
        return text
    except Exception as e:
        print(f"Error reading PDF: {e}")
        return ""

def clean_text(text: str) -> str:
    # Normalize whitespace
    return text.strip()

def parse_claim_data(text: str) -> ClaimData:
    data = ClaimData()
    cleaned_text = clean_text(text)
    
    # Policy Number
    policy_match = re.search(r'POLICY NUMBER[:\s]*([A-Za-z0-9-]+)', text, re.IGNORECASE)
    if policy_match:
        data.policy_number = policy_match.group(1).strip()
    else:
        data.missing_fields.append("Policy Number")

    # Policy Holder Name
    name_match = re.search(r'NAME OF INSURED[:\s]+([^\n]+)', text, re.IGNORECASE)
    if name_match and name_match.group(1).strip():
        data.policy_holder_name = name_match.group(1).strip()
    else:
        # Check next line if empty
        name_multiline = re.search(r'NAME OF INSURED.*?\n(.*?)(?:\n|INSURED)', text, re.IGNORECASE | re.DOTALL)
        if name_multiline:
             data.policy_holder_name = name_multiline.group(1).strip()
        else:
            data.missing_fields.append("Policyholder Name")

    # Date of Loss
    date_match = re.search(r'DATE OF LOSS[:\s]*(\d{1,2}[/-]\d{1,2}[/-]\d{2,4})', text, re.IGNORECASE)
    if date_match:
        data.incident_date = date_match.group(1).strip()
    else:
        # Flag missing if not found
        data.missing_fields.append("Date of Loss")

    # Time of Loss
    time_match = re.search(r'TIME[:\s]*(?:AM|PM)?[:\s]*(\d{1,2}:\d{2}\s*(?:AM|PM)?)', text, re.IGNORECASE)
    if time_match:
        data.incident_time = time_match.group(1).strip()

    # Location
    loc_match = re.search(r'LOCATION OF LOSS.*?\n(.*?)(?:\n|AUTHORITY)', text, re.IGNORECASE | re.DOTALL)
    if loc_match:
         data.incident_location = loc_match.group(1).strip().replace('\n', ', ')
    else:
        data.missing_fields.append("Location")

    # Description
    desc_match = re.search(r'DESCRIPTION OF ACCIDENT.*?\n(.*?)(?:\n\n|LOSS)', text, re.IGNORECASE | re.DOTALL)
    if desc_match:
        data.incident_description = desc_match.group(1).strip().replace('\n', ' ')
    else:
        data.missing_fields.append("Description")

    # Estimate Amount
    est_match = re.search(r'ESTIMATE AMOUNT[:\s]*\$?([\d,.]+)', text, re.IGNORECASE)
    if est_match:
        amount_str = est_match.group(1).replace(',', '')
        try:
            data.estimate_amount = float(amount_str)
        except ValueError:
            data.estimate_amount = 0.0
    # Claim Type inference
    if re.search(r'INJUR(Y|ED)', text, re.IGNORECASE):
        # Assume injury if mentioned in description or context
        pass
        
    return data
