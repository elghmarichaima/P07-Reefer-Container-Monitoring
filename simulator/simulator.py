
import json
import random
from datetime import datetime, timedelta, timezone
from pathlib import Path

# Configuration
CONTAINERS = [
    "CONT-001",
    "CONT-002",
    "CONT-003",
    "CONT-004",
    "CONT-005"
]

THRESHOLD = 8.0
NUMBER_OF_READINGS = 30
INTERVAL_SECONDS = 10

def generate_data():
    messages = []

    start_time = datetime.now(timezone.utc)

    for container in CONTAINERS:

        for i in range(NUMBER_OF_READINGS):

            event_time = start_time + timedelta(
                seconds=i * INTERVAL_SECONDS
            )

            # Normal temperature
            temperature = round(random.uniform(3.0, 6.0), 2)

            # Simulate a sustained temperature anomaly
            if container == "CONT-003" and 10 <= i <= 18:
                temperature = round(random.uniform(9.0, 11.0), 2)

            # Simulate network delay
            delay = random.randint(0, 25)

            arrival_time = event_time + timedelta(seconds=delay)

            message_id = f"{container}-MSG-{i:03d}"

            message = {
                "message_id": message_id,
                "container_id": container,
                "temperature": temperature,
                "event_time": event_time.isoformat(),
                "arrival_time": arrival_time.isoformat(),
                "is_duplicate": False,
                "is_over_threshold": temperature > THRESHOLD
            }

            messages.append(message)

            # Simulate duplicated messages (8% probability)
            if random.random() < 0.08:

                duplicate = message.copy()

                duplicate["arrival_time"] = (
                    arrival_time +
                    timedelta(seconds=random.randint(5, 15))
                ).isoformat()

                duplicate["is_duplicate"] = True

                messages.append(duplicate)

    # Sort by arrival time, not event time
    messages.sort(key=lambda x: x["arrival_time"])

    output_path = Path(__file__).resolve().parent / "dataset.json"

    with open(output_path, "w", encoding="utf-8") as file:
        json.dump(messages, file, indent=4)

    print("Dataset generated successfully!")
    print("Number of messages:", len(messages))
    print("Containers:", len(CONTAINERS))
    print("Temperature threshold:", THRESHOLD, "°C")
    print("Output:", output_path)

if __name__ == "__main__":
    generate_data()
