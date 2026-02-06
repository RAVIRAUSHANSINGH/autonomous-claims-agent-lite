# FNOL Extraction & Processing Agent

A lightweight agent to process FNOL (First Notice of Loss) documents, extract key data, and determine the appropriate workflow route.

## Approach
1. Extraction: Uses `pypdf` to extract raw text.
2. Parsing: Uses Python `re` (Regex) to identify key fields (Policy #, Name, Dates, Incident Details). Logic handles both inline values and multiline blocks.
3. Routing Rules:
   - Fast-track: Damage < $25,000 & no issues.
   - Manual Review: High damage tests or missing mandatory fields.
   - Investigation: "Fraud" keywords in description.
   - Specialist: Injury claims.

## Setup
1. Install dependencies:
   ```bash
   pip install pypdf
   ```

2. Run the tool:
   ```bash
   python main.py <path_to_pdf_or_txt>
   ```

## Files
- `main.py`: CLI entry point. Supports `.pdf` and `.txt` (for testing).
- `extractor.py`: PDF reading and Regex parsing logic.
- `router.py`: Business logic for classification.
- `models.py`: Data definition for Claims.
- `test_filled_claim.txt`: Synthetic data sample (Fast-track scenario).
- `test_high_value_claim.txt`: Synthetic data sample (Fraud/Investigation scenario).

## Notes
- The provided sample PDF `ACORD-Automobile-Loss-Notice-12.05.16 (1).pdf` appears to be a blank template (only labels), so `main.py` will correctly flag it as "Missing Fields".
- Use the provided `.txt` files to verify full extraction and routing logic.
-Please find attached output screenshots
