import os

from azure.servicebus import ServiceBusClient, ServiceBusMessage
from dotenv import load_dotenv

from ai200_cloud_backend_labs.models import LearningRequestSubmittedMessage


def send_learning_request_message(
    message: LearningRequestSubmittedMessage,
) -> None:
    load_dotenv()
    connection_string = os.getenv("SERVICE_BUS_CONNECTION_STRING")
    queue_name = os.getenv("SERVICE_BUS_QUEUE_NAME")

    if not connection_string:
        raise ValueError("SERVICE_BUS_CONNECTION_STRING is required.")

    if not queue_name:
        raise ValueError("SERVICE_BUS_QUEUE_NAME is required.")

    with ServiceBusClient.from_connection_string(connection_string) as client:
        with client.get_queue_sender(queue_name=queue_name) as sender:
            sender.send_messages(ServiceBusMessage(message.model_dump_json()))
