from typing import Dict, List


DEFAULT_UNIT_FUNCTIONS: Dict[str, List[str]] = {
    "Phòng Quản lý chất lượng": ["ôn tập", "tốt nghiệp", "thi", "tuyển sinh", "kiểm định", "văn bằng", "chất lượng"],
    "Phòng Giáo dục Phổ thông": ["chương trình", "dạy học", "giáo dục trung học", "giáo dục tiểu học", "học sinh"],
    "Phòng Tổ chức cán bộ": ["biên chế", "nhân sự", "tuyển dụng", "bồi dưỡng", "cán bộ", "giáo viên"],
    "Văn phòng Sở": ["báo cáo", "tổng hợp", "hành chính", "lịch công tác", "thi đua"],
}


def assign_tasks(
    tasks: List[dict],
    unit_functions: Dict[str, List[str]] | None = None,
) -> List[dict]:
    """Đề xuất đơn vị chủ trì và phối hợp dựa trên từ khóa chức năng."""
    rules = unit_functions or DEFAULT_UNIT_FUNCTIONS
    assigned: List[dict] = []

    for task in tasks:
        content_lower = task.get("noi_dung", "").lower()
        matched_units = [
            unit for unit, keywords in rules.items()
            if any(kw.lower() in content_lower for kw in keywords)
        ]

        item = dict(task)
        if matched_units:
            item["don_vi_chu_tri"] = matched_units[0]
            item["don_vi_phoi_hop"] = (
                ", ".join(matched_units[1:]) if len(matched_units) > 1 else "[CẦN XÁC NHẬN]"
            )
            item["trang_thai_phan_cong"] = "Đề xuất theo từ khóa chức năng"
        else:
            item["don_vi_chu_tri"] = "[CẦN XÁC NHẬN]"
            item["don_vi_phoi_hop"] = "[CẦN XÁC NHẬN]"
            item["trang_thai_phan_cong"] = "Chưa xác định trong văn bản"

        assigned.append(item)

    return assigned