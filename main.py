import sys
import json
import os
from extractor import extract_text_from_pdf, parse_claim_data
from router import determine_route

def process_fnol(pdf_path):
    if not os.path.exists(pdf_path):
        return {
            "error": f"File not found: {pdf_path}"
        }

    # 1. Extraction
    print(f"Processing {pdf_path}...", file=sys.stderr)
    if pdf_path.lower().endswith('.txt'):
        with open(pdf_path, 'r', encoding='utf-8') as f:
            text_content = f.read()
    else:
        text_content = extract_text_from_pdf(pdf_path)
    
    if not text_content:
        return {"error": "Failed to extract text from file"}
        
    # 2. Parsing
    claim_data = parse_claim_data(text_content)
    
    # 3. Routing
    route_info = determine_route(claim_data)
    
    # 4. Construct Output
    output = {
        "extractedFields": claim_data.to_dict(),
        "missingFields": claim_data.missing_fields,
        "recommendedRoute": route_info["route"],
        "reasoning": route_info["reasoning"]
    }
    
    return output

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python main.py <path_to_pdf_fnol>")
        sys.exit(1)
        
    pdf_path = sys.argv[1]
    result = process_fnol(pdf_path)
    
    # Print JSON to stdout
    print(json.dumps(result, indent=2))
