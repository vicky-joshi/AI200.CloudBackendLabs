import json

from ai200_cloud_backend_labs.Eventgrid.event_grid_models import EventGridEvent


def handle_event_grid_events(events_json: str) -> None:
    events = json.loads(events_json)

    for event_item in events:
        event = EventGridEvent.model_validate(event_item)
        if not should_process_event(event):
            print(f"Skipped event: {event.eventType} - {event.subject}")
            continue

        print("Event received")
        print(f"Type: {event.eventType}")
        print(f"Subject: {event.subject}")
        print(f"Title: {event.data.title}")
        print(f"Tags: {event.data.tags}")

        process_event(event)


def should_process_event(event: EventGridEvent) -> bool:
    return event.eventType == "LearningContentPublished" and event.subject.startswith(
        "/courses/ai-200/"
    )


def process_event(event: EventGridEvent) -> None:
    if event.data.level == "intermediate":
        raise RuntimeError("Simulated handler failure.")
    print("Event processed successfully")


def main() -> None:
    sample_events_json = """
    [
      {
        "id": "event-001",
        "eventType": "LearningContentPublished",
        "subject": "/courses/ai-200/modules/event-grid",
        "eventTime": "2026-06-24T10:00:00Z",
        "data": {
          "content_id": "ai200-eventgrid-001",
          "title": "Event Grid Basics",
          "level": "beginner",
          "tags": ["ai-200", "event-grid", "events"]
        },
        "dataVersion": "1.0"
      },
      {
        "id": "event-002",
        "eventType": "LearningContentPublished",
        "subject": "/courses/az-204/modules/functions",
        "eventTime": "2026-06-24T10:05:00Z",
        "data": {
            "content_id": "az204-functions-001",
            "title": "Azure Functions Basics",
            "level": "beginner",
            "tags": ["az-204", "functions"]
        },
        "dataVersion": "1.0"
}
    ]
    """

    handle_event_grid_events(sample_events_json)


if __name__ == "__main__":
    main()
