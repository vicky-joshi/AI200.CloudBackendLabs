import json
import os


def get_app_environment() -> str:
    return os.getenv("APP_ENV", "local")


def get_required_config(name: str) -> str:
    value = os.getenv(name)

    if value is None:
        raise ValueError(f"Missing required environment variable: {name}")

    return value


exam_result = {
    "student": "Bob",
    "score": 92,
    "passed": True,
}

json_text = json.dumps(exam_result)
parsed_result = json.loads(json_text)

print(exam_result)
print(json_text)
print(parsed_result)

app_environment = get_app_environment()
print(app_environment)

cosmos_endpoint = get_required_config("COSMOS_DB_ENDPOINT")
print(cosmos_endpoint)
