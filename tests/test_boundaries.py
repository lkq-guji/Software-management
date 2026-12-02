"""教学工作量输入校验的边界测试。"""
import tempfile
import unittest
from pathlib import Path

from workload import read_records, summarize


class WorkloadBoundaryTests(unittest.TestCase):
    def _read_csv(self, content):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "boundary.csv"
            path.write_text(content, encoding="utf-8")
            return read_records(path)

    def test_empty_input(self):
        records = self._read_csv(
            "teacher,course,hours,classes\n"
        )

        self.assertEqual(records, [])
        self.assertEqual(summarize(records), {})

    def test_invalid_class_count(self):
        for classes in ("0", "-2"):
            with self.subTest(classes=classes):
                with self.assertRaisesRegex(ValueError, "必须为正整数"):
                    self._read_csv(
                        "teacher,course,hours,classes\n"
                        f"张老师,测试课,2,{classes}\n"
                    )

    def test_empty_teacher(self):
        with self.assertRaisesRegex(ValueError, "教师或课程名称为空"):
            self._read_csv(
                "teacher,course,hours,classes\n"
                ",测试课,2,1\n"
            )

    def test_empty_course(self):
        with self.assertRaisesRegex(ValueError, "教师或课程名称为空"):
            self._read_csv(
                "teacher,course,hours,classes\n"
                "张老师,,2,1\n"
            )

    def test_non_integer_hours(self):
        with self.assertRaisesRegex(ValueError, "不是整数"):
            self._read_csv(
                "teacher,course,hours,classes\n"
                "张老师,测试课,2.5,1\n"
            )

    def test_missing_classes_column(self):
        with self.assertRaisesRegex(ValueError, "缺少必要列"):
            self._read_csv(
                "teacher,course,hours\n"
                "张老师,测试课,2\n"
            )


if __name__ == "__main__":
    unittest.main()
