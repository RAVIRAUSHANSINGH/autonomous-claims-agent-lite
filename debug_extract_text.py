import sys
import os

try:
    import pypdf
except ImportError:
    try:
        import PyPDF2 as pypdf
    except ImportError:
        print("Neither pypdf nor PyPDF2 is installed.")
        sys.exit(1)

def extract_text(pdf_path):
    try:
        reader = pypdf.PdfReader(pdf_path)
        text = ""
        for page in reader.pages:
            text += page.extract_text() + "\n"
        return text
    except Exception as e:
        return str(e)

if __name__ == "__main__":
    if len(sys.argv) < 3:
        print("Usage: python extract_pdf_text.py <pdf_path> <output_path>")
        sys.exit(1)
    
    pdf_path = sys.argv[1]
    output_path = sys.argv[2]
    
    content = extract_text(pdf_path)
    
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(content)
        
    print(f"Extracted to {output_path}")
