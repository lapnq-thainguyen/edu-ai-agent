from datetime import datetime
from pathlib import Path

from agent.assignment_agent import assign_tasks
from agent.document_reader import read_document
from agent.drafting_agent import export_dispatch_docx
from agent.reviewer_agent import review_tasks
from agent.task_extractor import extract_tasks


def run_pipeline(file_path: str) -> Path:
    print("\n[1/5] Đang đọc văn bản đầu vào...")
    text = read_document(file_path)

    print("[2/5] Đang trích xuất nhiệm vụ...")
    tasks = extract_tasks(text)

    print("[3/5] Đang đề xuất phân công nhiệm vụ...")
    assigned = assign_tasks(tasks)

    print("[4/5] Đang kiểm tra tính đầy đủ và thông tin cần xác nhận...")
    warnings = review_tasks(assigned)
    if warnings:
        print("\n--- CẢNH BÁO RÀ SOÁT ---")
        for w in warnings:
            print(f" * {w}")

    print("\n[5/5] Đang xuất dự thảo công văn Word...")
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    out_file = Path("outputs") / f"Du_thao_cong_van_{timestamp}.docx"
    saved = export_dispatch_docx(assigned, out_file, warnings=warnings)
    print(f"\nHOÀN TẤT! Tệp dự thảo đã được lưu tại: {saved.resolve()}")
    return saved


def main():
    print("=" * 55)
    print("EDU AI AGENT - TRỢ LÝ SOẠN THẢO CÔNG VĂN TRIỂN KHAI")
    print("=" * 55)
    file_path = input("Nhập đường dẫn tệp PDF hoặc DOCX cần xử lý: ").strip().strip('"')
    try:
        run_pipeline(file_path)
    except Exception as err:
        print(f"\n[LỖI] {err}")


if __name__ == "__main__":
    main()