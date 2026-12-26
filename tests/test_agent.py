import tempfile
import unittest
from pathlib import Path

from agent.assignment_agent import assign_tasks
from agent.drafting_agent import export_dispatch_docx
from agent.reviewer_agent import review_tasks
from agent.task_extractor import extract_tasks


class TestEduAiAgent(unittest.TestCase):
    def test_full_pipeline_generates_docx(self):
        sample_text = (
            "Sở Giáo dục và Đào tạo yêu cầu các trường THPT triển khai kế hoạch ôn tập "
            "cho học sinh lớp 12 trước ngày 30/3/2027. "
            "Các đơn vị gửi báo cáo kết quả về Sở Giáo dục và Đào tạo."
        )
        tasks = extract_tasks(sample_text)
        self.assertGreaterEqual(len(tasks), 2)

        assigned = assign_tasks(tasks)
        self.assertEqual(assigned[0]["don_vi_chu_tri"], "Phòng Quản lý chất lượng")

        warnings = review_tasks(assigned)
        self.assertTrue(any("sản phẩm đầu ra" in w for w in warnings))

        with tempfile.TemporaryDirectory() as tmpdir:
            out_path = Path(tmpdir) / "test_cong_van.docx"
            saved = export_dispatch_docx(assigned, out_path, warnings=warnings)
            self.assertTrue(saved.exists())
            self.assertGreater(saved.stat().st_size, 0)


if __name__ == "__main__":
    unittest.main()