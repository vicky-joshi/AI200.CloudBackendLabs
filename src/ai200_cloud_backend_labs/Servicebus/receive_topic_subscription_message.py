import os

from azure.servicebus import ServiceBusClient
from dotenv import load_dotenv


def main() -> None:
    load_dotenv()

    connection_string = os.getenv("SERVICE_BUS_CONNECTION_STRING")
    topic_name = os.getenv("SERVICE_BUS_TOPIC_NAME")
    subscription_name = "audit-log-subscription"

    if not connection_string:
        raise ValueError("SERVICE_BUS_CONNECTION_STRING is required.")

    if not topic_name:
        raise ValueError("SERVICE_BUS_TOPIC_NAME is required.")

    with ServiceBusClient.from_connection_string(connection_string) as client:
        with client.get_subscription_receiver(
            topic_name=topic_name, subscription_name=subscription_name
        ) as receiver:
            messages = receiver.receive_messages(max_message_count=1, max_wait_time=5)

            if not messages:
                print("No subscription messages found.")
                return

            message = messages[0]
            print("Received message from audit subscription:")
            print(str(message))

            receiver.complete_message(message)
            print("Audit subscription message completed.")


if __name__ == "__main__":
    main()
