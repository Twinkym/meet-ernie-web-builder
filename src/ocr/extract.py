from paddleocr import PaddleOCR
from pathlib import Path

INPUT_PDF = Path("docs/sample.pdf")
OUTPUT_MD = Path("output/content.md")

def extract_text():
    ocr = PaddleOCR(lang="en", use_textline_orientation=True)

    result = ocr.ocr(str(INPUT_PDF))

    lines = []
    for page in result:
        current_line = []
        for block in page:
            text = block[1][0].strip()
            if text:
                current_line.append(text)
        if current_line:
            lines.append(" ".join(current_line))

    OUTPUT_MD.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_MD.write_text("\n\n".join(lines), encoding="utf-8")

    print(f"OCR completed → {OUTPUT_MD}")

if __name__ == "__main__":
    extract_text()
# This script extracts text from a PDF using PaddleOCR and saves it as a Markdown file.