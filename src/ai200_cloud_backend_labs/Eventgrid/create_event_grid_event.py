import json

from ai200_cloud_backend_labs.Eventgrid.event_grid_models import (
    EventGridEvent,
    LearningContentPublishedData,
)


def main() -> None:
    event_data = LearningContentPublishedData(
        content_id="ai200-eventgrid-001",
        title="Event Grid Basics",
        level="beginner",
        tags=["ai-200", "event-grid", "events"],
    )

    event = EventGridEvent(
        eventType="LearningContentPublished",
        subject="/courses/ai-200/modules/event-grid",
        data=event_data,
    )

    events = [event.model_dump(mode="json")]
    print(json.dumps(events, indent=2))


if __name__ == "__main__":
    main()
