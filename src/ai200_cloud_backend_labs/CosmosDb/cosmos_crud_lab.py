from azure.cosmos.exceptions import CosmosResourceExistsError

from ai200_cloud_backend_labs.CosmosDb.cosmos_connection import CosmosConnection
from ai200_cloud_backend_labs.CosmosDb.learning_request_repository import (
    LearningRequestRepository,
)
from ai200_cloud_backend_labs.models import LearningRequestDocument

connection = CosmosConnection()
repository = LearningRequestRepository(connection)

document = LearningRequestDocument(
    id="request-001",
    studentId="student-001",
    student="Alice",
    topic="Cosmos DB",
    goal="Prepare for AI-200",
    priority="high",
)

try:
    created = repository.create(document)
    print(f"Created item id: {created.id}")
    print(f"Student id: {created.student_id}")

except CosmosResourceExistsError:
    print("Create failed: item already exists.")
    created = document

    fetched = repository.get(created.id, created.student_id)

    print(f"Fetched item: {fetched.student} - {fetched.topic}")
    print(f"Point read RU charge: {repository.get_last_request_charge()}")

    fetched.status = "completed1"

    replaced = repository.replace(fetched)
    print(f"Replaced item status: {replaced.status}")

    fetched.priority = "medium"

    upserted = repository.upsert(fetched)

    print(f"Upserted item priority: {upserted.priority}")
    new_document = LearningRequestDocument(
        id="request-002",
        studentId="student-001",
        student="Alice",
        topic="Cosmos DB Upsert",
        goal="Practice create side of upsert",
        priority="low",
    )

    new_upserted = repository.upsert(new_document)

    print(f"Upsert created new item id: {new_upserted.id}")
    print(f"Upsert created new item topic: {new_upserted.topic}")

    repository.delete(
        request_id=new_upserted.id,
        student_id=new_upserted.student_id,
    )

    print(f"Deleted item id: {new_upserted.id}")

    student_items = repository.list_by_student("student-001")
    print(f"Single-partition query RU charge: {repository.get_last_request_charge()}")
    print(f"Items found for student-001: {len(student_items)}")

    for item in student_items:
        print(f"{item.id} - {item.topic} - {item.status}")

    medium_priority_items = repository.list_by_priority_cross_partition("medium")

    print(
        "Cross-partition query RU charge: "
        f"{repository.get_last_request_charge()}"
    )
    print(f"Medium priority items found: {len(medium_priority_items)}")

    paged_items = repository.list_by_student_paged(
        student_id="student-001",
        page_size=1,
    )

    print(f"Paged items returned: {len(paged_items)}")

    for item in paged_items:
        print(f"Paged item: {item.id} - {item.topic}")

    all_paged_items = repository.list_by_student_all_pages(
        student_id="student-001",
        page_size=1,
    )

    print(f"Total paged items returned: {len(all_paged_items)}")
finally:
    connection.close()
