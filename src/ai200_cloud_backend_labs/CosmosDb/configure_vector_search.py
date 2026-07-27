from ai200_cloud_backend_labs.CosmosDb.cosmos_connection import (
    CosmosConnection,
)

VECTOR_PATH = "/embedding"
VECTOR_DIMENSIONS = 3


def configure_vector_search() -> None:
    connection = CosmosConnection()

    try:
        container_properties = connection.container.read()

        print(f"Container id: {container_properties['id']}")
        print(
            "Partition key:",
            container_properties["partitionKey"]["paths"][0],
        )
        print(
            "Vector policy exists:",
            "vectorEmbeddingPolicy" in container_properties,
        )
    finally:
        connection.close()


if __name__ == "__main__":
    configure_vector_search()
