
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