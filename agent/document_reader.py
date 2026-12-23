
from pathlib import Path
import fitz  # PyMuPDF
from docx import Document


def read_pdf(file_path):
    """Đọc nội dung văn bản từ tệp PDF."""

    path = Path(file_path)

    if not path.exists():
        raise FileNotFoundError(f"Không tìm thấy tệp: {path}")

    text_parts = []

    with fitz.open(path) as pdf:
        if pdf.is_encrypted:
            raise ValueError("PDF được bảo vệ bằng mật khẩu.")

        for page_number, page in enumerate(pdf, start=1):
            page_text = page.get_text("text")

            if page_text.strip():
                text_parts.append(
                    f"\n--- Trang {page_number} ---\n{page_text}"
                )

    result = "\n".join(text_parts).strip()

    if not result:
        raise ValueError(
            "Không trích xuất được văn bản. "
            "Có thể PDF là bản scan dạng ảnh, cần OCR."
        )

    return result


def read_docx(file_path):
    """Đọc nội dung văn bản từ tệp Word."""

    path = Path(file_path)

    if not path.exists():
        raise FileNotFoundError(f"Không tìm thấy tệp: {path}")

    document = Document(path)
    text_parts = []

    # Đọc các đoạn văn
    for paragraph in document.paragraphs:
        if paragraph.text.strip():
            text_parts.append(paragraph.text)

    # Đọc nội dung bảng
    for table_number, table in enumerate(document.tables, start=1):
        text_parts.append(f"\n[BẢNG {table_number}]")

        for row in table.rows:
            cells = [cell.text.strip() for cell in row.cells]
            text_parts.append(" | ".join(cells))

    result = "\n".join(text_parts).strip()

    if not result:
        raise ValueError("Tệp Word không có nội dung văn bản.")

    return result


def read_document(file_path):
    """Tự động nhận diện và đọc PDF hoặc Word."""

    path = Path(file_path)
    extension = path.suffix.lower()

    if extension == ".pdf":
        return read_pdf(path)

    if extension == ".docx":
        return read_docx(path)

    raise ValueError(
        "Định dạng chưa được hỗ trợ. "
        "Chỉ chấp nhận tệp PDF hoặc DOCX."
    )
