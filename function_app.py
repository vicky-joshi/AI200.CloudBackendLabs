import logging

import azure.functions as func

from ai200_cloud_backend_labs.message_processor import (
    process_learning_request_message,
)
from ai200_cloud_backend_labs.models import LearningRequestSubmittedMessage

app = func.FunctionApp()


@app.function_name(name="ProcessLearningRequest")
@app.service_bus_queue_trigger(
    arg_name="msg",
    queue_name="learning-requests-queue",
    connection="SERVICE_BUS_CONNECTION_STRING",
)
def process_learning_request(msg: func.ServiceBusMessage) -> None:
    body = msg.get_body().decode("utf-8")

    learning_request_message = LearningRequestSubmittedMessage.model_validate_json(body)

    result = process_learning_request_message(learning_request_message)

    logging.info("Processed learning request.")
    logging.info("Decision: %s", result.decision)
    logging.info("Reason: %s", result.reason)
    logging.info("Request ID: %s", learning_request_message.request_id)
    logging.info("Correlation ID: %s", learning_request_message.correlation_id)
    if result.decision != "complete":
        raise RuntimeError(result.reason)


@app.function_name(name="HealthCheck")
@app.route(route="health", methods=["GET"])
def health_check(req: func.HttpRequest) -> func.HttpResponse:
    return func.HttpResponse(
        "AI-200 Functions app is healthy.",
        status_code=200,
    )


@app.function_name(name="DailyStudyReminder")
@app.timer_trigger(
    arg_name="timer",
    schedule="*/6 * * * * *",
)
def daily_study_reminder(timer: func.TimerRequest) -> None:
    logging.info("Timer trigger ran for AI-200 study reminder.")
