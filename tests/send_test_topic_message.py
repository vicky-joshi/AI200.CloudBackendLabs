from ai200_cloud_backend_labs import message_builder
from ai200_cloud_backend_labs.models import LearningRequest
from ai200_cloud_backend_labs.Servicebus import topic_sender


def main() -> None:
    content_request = LearningRequest(
        student="Bob",
        topic="Service Bus Topics",
        goal="Learn fan-out with topics and subscriptions",
        priority="high",
    )

    recommendation_request = LearningRequest(
        student="Bob",
        topic="AI-200 Learning Plan",
        goal="Create a personalized AI-200 learning recommendation",
        priority="high",
    )

    content_message = message_builder.build_learning_request_submitted_message(
        content_request
    )

    recommendation_message = message_builder.build_learning_request_submitted_message(
        recommendation_request
    )

    topic_sender.send_learning_event(
        content_message.model_dump_json(),
        event_type="ContentSubmitted",
    )

    topic_sender.send_learning_event(
        recommendation_message.model_dump_json(),
        event_type="LearningRequested",
    )

    print("Filtered topic messages sent successfully.")
    print("Sent event_type=ContentSubmitted")
    print("Sent event_type=LearningRequested")


if __name__ == "__main__":
    main()
