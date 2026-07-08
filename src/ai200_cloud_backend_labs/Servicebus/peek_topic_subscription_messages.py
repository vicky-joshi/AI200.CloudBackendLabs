import os

from azure.servicebus import ServiceBusClient
from dotenv import load_dotenv


def peek_subscription(subscription_name: str) -> None:
    load_dotenv()

    connection_string = os.getenv("SERVICE_BUS_CONNECTION_STRING")
    topic_name = os.getenv("SERVICE_BUS_TOPIC_NAME")

    if not connection_string:
        raise ValueError("SERVICE_BUS_CONNECTION_STRING is required.")

    if not topic_name:
        raise ValueError("SERVICE_BUS_TOPIC_NAME is required.")

    with ServiceBusClient.from_connection_string(connection_string) as client:
        with client.get_subscription_receiver(
            topic_name=topic_name,
            subscription_name=subscription_name,
        ) as receiver:
            messages = receiver.peek_messages(max_message_count=10)

            print(f"\nSubscription: {subscription_name}")
            print(f"Peeked messages: {len(messages)}")

            for message in messages:
                print("-" * 60)
                print(str(message))
                print(f"Application properties: {message.application_properties}")


def main() -> None:
    subscriptions = [
        "content-indexing-subscription",
        "learning-recommendation-subscription",
        "audit-log-subscription",
    ]

    for subscription_name in subscriptions:
        peek_subscription(subscription_name)


if __name__ == "__main__":
    main()
