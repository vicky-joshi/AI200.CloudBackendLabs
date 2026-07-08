import os

from azure.servicebus import ServiceBusClient, ServiceBusMessage
from dotenv import load_dotenv


def send_learning_event(message_json: str, event_type: str) -> None:
    load_dotenv()

    connection_string = os.getenv("SERVICE_BUS_CONNECTION_STRING")
    topic_name = os.getenv("SERVICE_BUS_TOPIC_NAME")

    if not connection_string:
        raise ValueError("SERVICE_BUS_CONNECTION_STRING is required.")

    if not topic_name:
        raise ValueError("SERVICE_BUS_TOPIC_NAME is required.")

    message = ServiceBusMessage(
        message_json,
        application_properties={
            "event_type": event_type,
        },
    )

    with ServiceBusClient.from_connection_string(connection_string) as client:
        with client.get_topic_sender(topic_name=topic_name) as sender:
            sender.send_messages(message)
