import os

from azure.cosmos import CosmosClient
from dotenv import load_dotenv


class CosmosConnection:
    def __init__(self) -> None:
        load_dotenv()

        endpoint = os.getenv("AZURE_COSMOS_ENDPOINT")
        key = os.getenv("AZURE_COSMOS_KEY")
        database_name = os.getenv("AZURE_COSMOS_DATABASE_NAME")
        container_name = os.getenv("AZURE_COSMOS_CONTAINER_NAME")

        if endpoint is None:
            raise ValueError("AZURE_COSMOS_ENDPOINT is required.")

        if key is None:
            raise ValueError("AZURE_COSMOS_KEY is required.")

        if database_name is None:
            raise ValueError("AZURE_COSMOS_DATABASE_NAME is required.")

        if container_name is None:
            raise ValueError("AZURE_COSMOS_CONTAINER_NAME is required.")

        self.client = CosmosClient(url=endpoint, credential=key)
        self.database = self.client.get_database_client(database_name)
        self.container = self.database.get_container_client(container_name)

    def close(self) -> None:
        self.client.close()
