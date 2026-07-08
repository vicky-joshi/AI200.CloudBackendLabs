import os

from azure.servicebus import ServiceBusClient
from dotenv import load_dotenv


def main() -> None:
    load_dotenv()

    connection_string = os.getenv("SERVICE_BUS_CONNECTION_STRING")
    queue_name = os.getenv("SERVICE_BUS_QUEUE_NAME")

    if not connection_string:
        raise ValueError("SERVICE_BUS_CONNECTION_STRING is required.")

    if not queue_name:
        raise ValueError("SERVICE_BUS_QUEUE_NAME is required.")

    sequence_number = 5

    with ServiceBusClient.from_connection_string(connection_string) as client:
        with client.get_queue_receiver(queue_name=queue_name) as receiver:
            messages = receiver.receive_deferred_messages(
                sequence_numbers=[sequence_number]
            )

            if not messages:
                print("No deferred messages found.")
                return

            message = messages[0]

            print("Deferred message received:")
            print(str(message))

            receiver.complete_message(message)
            print("Deferred message completed.")


if __name__ == "__main__":
    main()
