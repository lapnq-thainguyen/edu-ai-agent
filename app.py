
from pathlib import Path
from datetime import datetime

# Tên hệ thống
APP_NAME = "EDU AI AGENT"
APP_VERSION = "0.1.0"

# Thư mục gốc của dự án
BASE_DIR = Path(__file__).resolve().parent

# Các thư mục dữ liệu cần thiết
REQUIRED_DIRS = [
    "agent",
    "knowledge/legal_documents",
    "knowledge/official_templates",
    "knowledge/procedures",
    "outputs",
    "tests"
]


def check_project_structure():
    """Kiểm tra các thư mục của dự án."""

    print("\nKIEM TRA CAU TRUC DU AN")

    for folder in REQUIRED_DIRS:
        folder_path = BASE_DIR / folder

        if folder_path.exists():
            print(f"[OK] {folder}")
        else:
            print(f"[THIEU] {folder}")


def main():
    """Chương trình chính."""

    print("=" * 50)
    print(f"CHAO MUNG DEN VOI {APP_NAME}")
    print(f"Phien ban: {APP_VERSION}")
    print("=" * 50)

    print("Thoi gian:", datetime.now().strftime("%d/%m/%Y %H:%M:%S"))

    check_project_structure()

    print("\nHe thong da khoi dong thanh cong.")
    print("San sang phat trien cac chuc nang AI Agent.")


if __name__ == "__main__":
    main()
