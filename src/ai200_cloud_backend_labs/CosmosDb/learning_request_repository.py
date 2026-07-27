from ai200_cloud_backend_labs.CosmosDb.cosmos_connection import CosmosConnection
from ai200_cloud_backend_labs.models import LearningRequestDocument


class LearningRequestRepository:
    def __init__(self, connection: CosmosConnection) -> None:
        self.container = connection.container

    def create(self, document: LearningRequestDocument) -> LearningRequestDocument:
        created_item = self.container.create_item(
            body=document.model_dump(mode="json", by_alias=True)
        )

        return LearningRequestDocument.model_validate(created_item)

    def get(self, request_id: str, student_id: str) -> LearningRequestDocument:
        item = self.container.read_item(
            item=request_id,
            partition_key=student_id,
        )

        return LearningRequestDocument.model_validate(item)

    def replace(self, document: LearningRequestDocument) -> LearningRequestDocument:
        replaced_item = self.container.replace_item(
            item=document.id,
            body=document.model_dump(mode="json", by_alias=True),
        )

        return LearningRequestDocument.model_validate(replaced_item)

    def upsert(self, document: LearningRequestDocument) -> LearningRequestDocument:
        upsert_item = self.container.upsert_item(
            body=document.model_dump(mode="json", by_alias=True)
        )

        return LearningRequestDocument.model_validate(upsert_item)

    def delete(self, request_id: str, student_id: str) -> None:
        self.container.delete_item(
            item=request_id,
            partition_key=student_id,
        )

    def list_by_student(self, student_id: str) -> list[LearningRequestDocument]:
        query = """
        SELECT * FROM c
        WHERE c.studentId = @studentId
        """

        items = self.container.query_items(
            query=query,
            parameters=[{"name": "@studentId", "value": student_id}],
            partition_key=student_id,
        )

        return [LearningRequestDocument.model_validate(item) for item in items]

    def list_by_priority_cross_partition(
        self,
        priority: str,
    ) -> list[LearningRequestDocument]:
        query = """
        SELECT * FROM c
        WHERE c.priority = @priority
        """

        items = self.container.query_items(
            query=query,
            parameters=[
                {"name": "@priority", "value": priority},
            ],
            enable_cross_partition_query=True,
        )

        return [LearningRequestDocument.model_validate(item) for item in items]

    def list_by_student_paged(
        self,
        student_id: str,
        page_size: int,
    ) -> list[LearningRequestDocument]:
        query = """
        SELECT * FROM c
        WHERE c.studentId = @studentId
        """

        iterator = self.container.query_items(
            query=query,
            parameters=[
                {"name": "@studentId", "value": student_id},
            ],
            partition_key=student_id,
            max_item_count=page_size,
        ).by_page()

        first_page = next(iterator)

        return [LearningRequestDocument.model_validate(item) for item in first_page]

    def list_by_student_all_pages(
        self,
        student_id: str,
        page_size: int,
    ) -> list[LearningRequestDocument]:
        query = """
        SELECT * FROM c
        WHERE c.studentId = @studentId
        """

        pages = self.container.query_items(
            query=query,
            parameters=[
                {"name": "@studentId", "value": student_id},
            ],
            partition_key=student_id,
            max_item_count=page_size,
        ).by_page()

        documents: list[LearningRequestDocument] = []

        for page_number, page in enumerate(pages, start=1):
            page_items = [
                LearningRequestDocument.model_validate(item) for item in page
            ]

            print(f"Page {page_number} returned {len(page_items)} item(s).")

            documents.extend(page_items)

        return documents

    def get_last_request_charge(self) -> float | None:
        headers = self.container.client_connection.last_response_headers

        if headers is None:
            return None

        request_charge = headers.get("x-ms-request-charge")

        if request_charge is None:
            return None

        return float(request_charge)
