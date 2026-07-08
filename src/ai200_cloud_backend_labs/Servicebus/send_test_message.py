from ai200_cloud_backend_labs import message_builder
from ai200_cloud_backend_labs.models import LearningRequest
from ai200_cloud_backend_labs.Servicebus import service_bus_sender


def main() -> None:
    request = LearningRequest(
        student="Bob",
        topic="timeout",
        goal="Prepare for AI-200",
        priority="high",
    )

    message = message_builder.build_learning_request_submitted_message(request)
    service_bus_sender.send_learning_request_message(message)

    print("Message sent to Service Bus successfully.")
    print(message.model_dump_json())


if __name__ == "__main__":
    main()
