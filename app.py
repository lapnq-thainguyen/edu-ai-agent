
from pathlib import Path
from agent.document_reader import read_document


def main():
    print("=" * 55)
    print("EDU AI AGENT - KIỂM TRA ĐỌC VĂN BẢN")
    print("=" * 55)

    file_path = input(
        "\nNhập đường dẫn tệp PDF hoặc DOCX cần đọc: "
    ).strip().strip('"')

    try:
        content = read_document(file_path)

        print("\nĐỌC VĂN BẢN THÀNH CÔNG")
        print("-" * 55)
        print(content[:10000])

        if len(content) > 10000:
            print("\n... Nội dung còn lại đã được lược khỏi màn hình.")

        print("\nTổng số ký tự:", len(content))

    except Exception as error:
        print("\nKHÔNG ĐỌC ĐƯỢC VĂN BẢN")
        print("Lý do:", error)


if __name__ == "__main__":
    main()

from agent.task_extractor import extract_tasks

van_ban_mau = """
Sở Giáo dục và Đào tạo yêu cầu các trường THPT
triển khai kế hoạch ôn tập cho học sinh lớp 12.
Các đơn vị hoàn thành trước ngày 30/3/2027.
Các trường gửi báo cáo kết quả về Sở Giáo dục và Đào tạo.
"""

print("\n===== KET QUA TRICH XUAT NHIEM VU =====")

nhiem_vu = extract_tasks(van_ban_mau)

for i, task in enumerate(nhiem_vu, 1):
    print(f"\nNhiệm vụ {i}:")
    for key, value in task.items():
        print(f"{key}: {value}")
