from dataclasses import dataclass


@dataclass
class ExamResult:
    student: str
    score: int
    passed: bool


exam_results = [
    ExamResult("Alice", 85, False),
    ExamResult("Bob", 92, True),
    ExamResult("Charlie", 78, False),
]


def format_result(result: ExamResult) -> str:
    return f"{result.student} scored {result.score} and {'passed' if result.passed else 'failed'}."


def get_passed_results(results: list[ExamResult]) -> list[ExamResult]:
    passed_results = []

    for result in results:
        if result.passed:
            passed_results.append(result)

    return passed_results


passed_results = get_passed_results(exam_results)

for result in passed_results:
    print(format_result(result))
