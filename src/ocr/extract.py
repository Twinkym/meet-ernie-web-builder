from paddleocr import PaddleOCR
from pathlib import Path

INPUT_PDF = Path("docs/sample.pdf")
OUTPUT_MD = Path("output/content.md")

def extract_text_from_pdf(input_pdf: Path) -> list[str]:
    """
    Extract text from a PDF using PaddleOCR.
    Returns a list of human-readable Text lines.    
    """
    ocr = PaddleOCR(lang="en", use_textline_orientation=True)

    result = ocr.ocr(str(input_pdf))

    lines: list[str] = []

    for page in result:
        current_line: list[str] = []

        for block in page:
            text = block[1][0].strip()
            if text:
                current_line.append(text)
        if current_line:
            lines.append(" ".join(current_line))

    return lines

    OUTPUT_MD.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_MD.write_text("\n\n".join(lines), encoding="utf-8")

def save_markdown(lines: list[str], output_md: Path) -> None:
    """
    Save the extracted text lines to a Markdown file.

    :param lines: List of text lines to save
    :type lines: list[str]
    :param output_md: Path to the output Markdown file
    :type output_md: Path
    """
    
def main() -> None:
    if not INPUT_PDF.exists():
        raise FileNotFoundError(f"Input PDF not found: {INPUT_PDF}")
    
    lines = extract_text_from_pdf(INPUT_PDF)
    save_markdown(lines, OUTPUT_MD)

    print(f"OCR completed → {OUTPUT_MD}")

if __name__ == "__main__":
    main()
# This script extracts text from a PDF using PaddleOCR and saves it as a Markdown file.