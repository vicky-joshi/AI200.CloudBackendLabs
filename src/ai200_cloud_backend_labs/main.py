import os
from contextlib import asynccontextmanager
from collections.abc import AsyncIterator
from dotenv import load_dotenv
from fastapi import FastAPI, status,Request

from ai200_cloud_backend_labs.AppConfiguration.runtime_configuration_service import (
    RuntimeConfiguration,
)
from ai200_cloud_backend_labs.message_builder import (
    build_learning_request_submitted_message,
)
from ai200_cloud_backend_labs.models import (
    ExamResult,
    LearningRequest,
    LearningRequestResponse,
    RuntimeConfigurationResponse
)


def get_required_environment_value(name: str) -> str:
    value = os.getenv(name)

    if not value:
        raise ValueError(f"{name} is required.")

    return value


@asynccontextmanager
async def lifespan(app: FastAPI) -> AsyncIterator[None]:
    load_dotenv()

    endpoint = get_required_environment_value("AZURE_APPCONFIG_ENDPOINT")
    label = get_required_environment_value("AZURE_APPCONFIG_LABEL")

    runtime_configuration = RuntimeConfiguration(endpoint=endpoint, label=label)

    app.state.runtime_configuration = runtime_configuration
    try:
        yield
    finally:
        runtime_configuration.close()


app = FastAPI(
    title="AI-200 Cloud Backend Labs",
    lifespan=lifespan,
)


@app.get("/runtime-configuration",response_model=RuntimeConfigurationResponse)
async def get_runtime_configuration(request:Request) ->RuntimeConfigurationResponse:
    runtime_configuration:RuntimeConfiguration=(
        request.app.state.runtime_configuration
    )

    runtime_configuration.refresh()

    return RuntimeConfigurationResponse(
        label=runtime_configuration.label,
        daily_minutes=runtime_configuration.daily_minutes,
        recommendations_enabled=runtime_configuration.is_feature_enabled("EnableRecommendations")
    )
 


@app.get("/health")
async def health() -> dict[str, str]:
    return {"status": "healthy"}


@app.get("/exam-result", response_model=ExamResult)
async def get_exam_result() -> ExamResult:
    return ExamResult(student="Alice", score=85, passed=False)


@app.post("/exam-result", response_model=ExamResult)
async def add_exam_result(result: ExamResult) -> ExamResult:
    return result


@app.post(
    "/learning-requests",
    response_model=LearningRequestResponse,
    status_code=status.HTTP_202_ACCEPTED,
)
async def create_learning_request(request: LearningRequest) -> LearningRequestResponse:
    service_bus_message = build_learning_request_submitted_message(request)
    print(service_bus_message.model_dump_json())

    return LearningRequestResponse(
        request_id=service_bus_message.request_id,
        status="accepted",
        message="Your learning request has been received and is being processed.",
        request=request,
    )
