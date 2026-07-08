import os

from azure.servicebus import ServiceBusClient
from dotenv import load_dotenv

from ai200_cloud_backend_labs.message_processor import process_learning_request_message
from ai200_cloud_backend_labs.models import LearningRequestSubmittedMessage


def main() -> None:
    load_dotenv()
    connection_string = os.getenv("SERVICE_BUS_CONNECTION_STRING")
    queue_name = os.getenv("SERVICE_BUS_QUEUE_NAME")

    if not connection_string:
        raise ValueError("SERVICE_BUS_CONNECTION_STRING is required.")

    if not queue_name:
        raise ValueError("SERVICE_BUS_QUEUE_NAME is required.")

    with ServiceBusClient.from_connection_string(connection_string) as client:
        with client.get_queue_receiver(queue_name=queue_name) as receiver:
            message = receiver.receive_messages(max_message_count=1, max_wait_time=5)

            if not message:
                print("No messages found.")
                return

            message = message[0]
            body = str(message)
            learning_message = LearningRequestSubmittedMessage.model_validate_json(body)

            result = process_learning_request_message(learning_message)

            print(f"Decision: {result.decision}")
            print(f"Reason: {result.reason}")
            print(learning_message.model_dump_json(indent=2))

            if result.decision == "complete":
                receiver.complete_message(message)
                print("Message completed.")

            elif result.decision == "abandon":
                receiver.abandon_message(message)
                print("Message abandoned for retry.")

            elif result.decision == "dead_letter":
                receiver.dead_letter_message(
                    message,
                    reason="Processing failed permanently.",
                    error_description=result.reason,
                )
                print("Message moved to dead-letter queue.")

            elif result.decision == "defer":
                receiver.defer_message(message)
                print(f"Message deferred. Sequence number: {message.sequence_number}")

            else:
                print("Message was not settled.")


if __name__ == "__main__":
    main()
