"""组长集成验收：课程统计回归测试（保留各成员原始测试）。"""
import copy
import unittest
from workload import read_records, summarize, summarize_by_course


class CourseRegressionTests(unittest.TestCase):
    def test_empty_courses(self):
        self.assertEqual(summarize_by_course([]), {})

    def test_grouping_sort_and_immutability(self):
        records = [
            {"teacher": "T1", "course": "Z", "hours": 2, "classes": 3},
            {"teacher": "T2", "course": "A", "hours": 4, "classes": 2},
            {"teacher": "T3", "course": "Z", "hours": 1, "classes": 2},
        ]
        before = copy.deepcopy(records)
        result = summarize_by_course(records)
        self.assertEqual(result, {"A": 8, "Z": 8})
        self.assertEqual(list(result), ["A", "Z"])
        self.assertEqual(records, before)

    def test_total_consistency(self):
        records = read_records("data/workload.csv")
        courses = summarize_by_course(records)
        self.assertEqual(courses, {"数据库原理": 64, "程序设计": 24, "计算机网络": 48, "软件工程": 64})
        self.assertEqual(sum(courses.values()), sum(summarize(records).values()))
        self.assertEqual(sum(courses.values()), 200)


if __name__ == "__main__":
    unittest.main()
