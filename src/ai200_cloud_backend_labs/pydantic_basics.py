from pydantic import BaseModel, ValidationError


class ExamResult(BaseModel):
    student: str
    score: int
    passed: bool


try:
    result = ExamResult(student="Bob", score="not-a-number", passed=True)
    print(result.student)
    print(result.model_dump())
except ValidationError as error:
    print("Validation failed")
    print(error)
