from pathlib import Path
from typing import Dict, List
from docx import Document
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Pt, Cm


DEFAULT_METADATA: Dict[str, str] = {
    "co_quan_chu_quan": "UBND TỈNH THÁI NGUYÊN",
    "co_quan_ban_hanh": "SỞ GIÁO DỤC VÀ ĐÀO TẠO",
    "so_ky_hieu": "Số:      /SGDĐT-QLCL",
    "dia_danh_ngay": "Thái Nguyên, ngày    tháng    năm 2026",
    "trich_yeu": "V/v triển khai thực hiện nhiệm vụ theo văn bản chỉ đạo",
    "kinh_gui": "Các đơn vị trực thuộc Sở Giáo dục và Đào tạo",
    "chuc_vu_ky_1": "KT. GIÁM ĐỐC",
    "chuc_vu_ky_2": "PHÓ GIÁM ĐỐC",
    "nguoi_ky": "Nguyễn Văn Hưng",
    "noi_nhan_luu": "Lưu: VT, QLCL, Lậpnq.",
}


def _set_run_font(run, size: int = 14, bold: bool = False, italic: bool = False):
    run.font.name = "Times New Roman"
    run.font.size = Pt(size)
    run.bold = bold
    run.italic = italic
    rPr = run._element.get_or_add_rPr()
    rFonts = rPr.get_or_add_rFonts()
    for attr in ("w:ascii", "w:hAnsi", "w:cs", "w:eastAsia"):
        rFonts.set(qn(attr), "Times New Roman")


def _remove_table_borders(table):
    tbl_pr = table._tbl.tblPr
    borders = OxmlElement("w:tblBorders")
    for border_name in ("top", "left", "bottom", "right", "insideH", "insideV"):
        border = OxmlElement(f"w:{border_name}")
        border.set(qn("w:val"), "none")
        borders.append(border)
    tbl_pr.append(borders)


def export_dispatch_docx(
    assigned_tasks: List[dict],
    output_path: str | Path,
    metadata: Dict[str, str] | None = None,
    warnings: List[str] | None = None,
) -> Path:
    """Xuất dự thảo công văn triển khai và phụ lục nhiệm vụ ra tệp DOCX."""
    meta = {**DEFAULT_METADATA, **(metadata or {})}
    out_file = Path(output_path)
    out_file.parent.mkdir(parents=True, exist_ok=True)

    doc = Document()
    for section in doc.sections:
        section.top_margin = Cm(2.0)
        section.bottom_margin = Cm(2.0)
        section.left_margin = Cm(3.0)
        section.right_margin = Cm(1.5)

    # 1. Bảng tiêu đề (không viền)
    header_tbl = doc.add_table(rows=2, cols=2)
    header_tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
    _remove_table_borders(header_tbl)

    c00 = header_tbl.cell(0, 0).paragraphs[0]
    c00.alignment = WD_ALIGN_PARAGRAPH.CENTER
    _set_run_font(c00.add_run(f"{meta['co_quan_chu_quan']}\n"), size=12)
    _set_run_font(c00.add_run(meta["co_quan_ban_hanh"]), size=12, bold=True)

    c01 = header_tbl.cell(0, 1).paragraphs[0]
    c01.alignment = WD_ALIGN_PARAGRAPH.CENTER
    _set_run_font(c01.add_run("CỘNG HÒA XÃ HỘI CHỦ NGHĨA VIỆT NAM\n"), size=12, bold=True)
    _set_run_font(c01.add_run("Độc lập - Tự do - Hạnh phúc"), size=13, bold=True)

    c10 = header_tbl.cell(1, 0).paragraphs[0]
    c10.alignment = WD_ALIGN_PARAGRAPH.CENTER
    _set_run_font(c10.add_run(f"{meta['so_ky_hieu']}\n"), size=13)
    _set_run_font(c10.add_run(meta["trich_yeu"]), size=12)

    c11 = header_tbl.cell(1, 1).paragraphs[0]
    c11.alignment = WD_ALIGN_PARAGRAPH.CENTER
    _set_run_font(c11.add_run(meta["dia_danh_ngay"]), size=13, italic=True)

    # 2. Kính gửi
    p_kg = doc.add_paragraph()
    p_kg.paragraph_format.space_before = Pt(12)
    p_kg.paragraph_format.space_after = Pt(6)
    _set_run_font(p_kg.add_run("Kính gửi: "), bold=True)
    _set_run_font(p_kg.add_run(meta["kinh_gui"] + "."))

    # 3. Nội dung chính
    intro = doc.add_paragraph()
    intro.paragraph_format.first_line_indent = Cm(1.0)
    intro.paragraph_format.space_after = Pt(6)
    _set_run_font(
        intro.add_run(
            "Thực hiện văn bản chỉ đạo của cấp trên ([CẦN XÁC NHẬN: số, ký hiệu, ngày ban hành]), "
            "Sở Giáo dục và Đào tạo yêu cầu các đơn vị triển khai thực hiện các nhiệm vụ trọng tâm sau:"
        )
    )

    for idx, task in enumerate(assigned_tasks, start=1):
        p_task = doc.add_paragraph()
        p_task.paragraph_format.first_line_indent = Cm(1.0)
        p_task.paragraph_format.space_after = Pt(6)
        _set_run_font(p_task.add_run(f"{idx}. "), bold=True)
        _set_run_font(p_task.add_run(task.get("noi_dung", "")))
        _set_run_font(
            p_task.add_run(
                f" (Chủ trì: {task.get('don_vi_chu_tri', '[CẦN XÁC NHẬN]')}; "
                f"Thời hạn: {task.get('thoi_han', 'Chưa xác định trong văn bản')}.)"
            ),
            italic=True,
        )

    closing = doc.add_paragraph()
    closing.paragraph_format.first_line_indent = Cm(1.0)
    closing.paragraph_format.space_after = Pt(12)
    _set_run_font(
        closing.add_run(
            "Đề nghị các đơn vị nghiêm túc triển khai thực hiện. Trong quá trình thực hiện, "
            "nếu có khó khăn, vướng mắc kịp thời báo cáo về Sở Giáo dục và Đào tạo để được hướng dẫn./."
        )
    )

    # 4. Nơi nhận & Chữ ký (bảng không viền)
    sig_tbl = doc.add_table(rows=1, cols=2)
    sig_tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
    _remove_table_borders(sig_tbl)

    p_nn = sig_tbl.cell(0, 0).paragraphs[0]
    _set_run_font(p_nn.add_run("Nơi nhận:\n"), size=12, bold=True, italic=True)
    _set_run_font(p_nn.add_run("- Như trên;\n- Lãnh đạo Sở;\n- "), size=11)
    _set_run_font(p_nn.add_run(meta["noi_nhan_luu"]), size=11)

    p_sig = sig_tbl.cell(0, 1).paragraphs[0]
    p_sig.alignment = WD_ALIGN_PARAGRAPH.CENTER
    _set_run_font(p_sig.add_run(f"{meta['chuc_vu_ky_1']}\n"), size=13, bold=True)
    _set_run_font(p_sig.add_run(f"{meta['chuc_vu_ky_2']}\n\n\n\n"), size=13, bold=True)
    _set_run_font(p_sig.add_run(meta["nguoi_ky"]), size=14, bold=True)

    # 5. Phụ lục phân công nhiệm vụ
    doc.add_page_break()
    p_pl = doc.add_paragraph()
    p_pl.alignment = WD_ALIGN_PARAGRAPH.CENTER
    _set_run_font(p_pl.add_run("PHỤ LỤC PHÂN CÔNG NHIỆM VỤ"), bold=True)

    tbl = doc.add_table(rows=1, cols=5)
    tbl.style = "Table Grid"
    headers = ["STT", "Nội dung nhiệm vụ", "Đơn vị chủ trì", "Đơn vị phối hợp", "Thời hạn"]
    for i, text in enumerate(headers):
        p = tbl.rows[0].cells[i].paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        _set_run_font(p.add_run(text), size=12, bold=True)

    for idx, task in enumerate(assigned_tasks, start=1):
        row = tbl.add_row().cells
        values = [
            str(idx),
            task.get("noi_dung", ""),
            task.get("don_vi_chu_tri", "[CẦN XÁC NHẬN]"),
            task.get("don_vi_phoi_hop", "[CẦN XÁC NHẬN]"),
            task.get("thoi_han", "Chưa xác định trong văn bản"),
        ]
        for i, val in enumerate(values):
            p = row[i].paragraphs[0]
            if i == 0:
                p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            _set_run_font(p.add_run(val), size=12)

    if warnings:
        p_note = doc.add_paragraph()
        p_note.paragraph_format.space_before = Pt(12)
        _set_run_font(p_note.add_run("LƯU Ý RÀ SOÁT TỰ ĐỘNG:\n"), size=12, bold=True)
        for w in warnings:
            _set_run_font(p_note.add_run(f"- {w}\n"), size=11, italic=True)

    doc.save(out_file)
    return out_file