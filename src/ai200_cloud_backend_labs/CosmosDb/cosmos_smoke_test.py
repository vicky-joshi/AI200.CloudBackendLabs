from ai200_cloud_backend_labs.CosmosDb.cosmos_connection import CosmosConnection

connection = CosmosConnection()

try:
    properties = connection.container.read()

    print("Connected to Cosmos DB.")
    print(f"Container id: {properties['id']}")
    print(f"Partition key: {properties['partitionKey']['paths'][0]}")
finally:
    connection.close()
