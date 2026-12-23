
import re


def extract_tasks(text):
    """
    Trích xuất sơ bộ các câu có dấu hiệu giao nhiệm vụ
    từ văn bản chỉ đạo.
    """

    keywords = [
        "yêu cầu",
        "giao",
        "chỉ đạo",
        "triển khai",
        "thực hiện",
        "báo cáo",
        "hoàn thành",
        "xây dựng",
        "tổ chức"
    ]

    sentences = re.split(r'(?<=[.!?;])\s+|\n+', text)

    tasks = []

    for sentence in sentences:
        sentence = sentence.strip()

        if not sentence:
            continue

        if any(keyword in sentence.lower() for keyword in keywords):
            tasks.append({
                "noi_dung": sentence,
                "don_vi": "Chưa xác định trong văn bản",
                "thoi_han": "Chưa xác định trong văn bản",
                "trang_thai": "Chờ rà soát"
            })

    return tasks
