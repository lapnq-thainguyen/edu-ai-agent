from typing import List


def review_tasks(assigned_tasks: List[dict]) -> List[str]:
    """Kiểm tra các trường thông tin còn thiếu cần người dùng xác nhận."""
    warnings: List[str] = []

    if not assigned_tasks:
        return ["Chưa trích xuất được nhiệm vụ nào từ văn bản đầu vào."]

    for idx, task in enumerate(assigned_tasks, start=1):
        if "[CẦN XÁC NHẬN]" in task.get("don_vi_chu_tri", ""):
            warnings.append(f"Nhiệm vụ {idx}: Chưa xác định rõ đơn vị chủ trì.")
        if "Chưa xác định" in task.get("thoi_han", ""):
            warnings.append(f"Nhiệm vụ {idx}: Văn bản nguồn chưa nêu rõ thời hạn.")
        if "Chưa xác định" in task.get("san_pham", ""):
            warnings.append(f"Nhiệm vụ {idx}: Chưa xác định sản phẩm đầu ra cụ thể.")

    return warnings