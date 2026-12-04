import json
import requests

MODEL = "qwen2.5:1.5b"

URL = "http://127.0.0.1:11434/api/generate"

SCHEMA = {
    "type": "object",
    "properties": {
        "title": {"type": "string"},
        "description": {"type": "string"},
        "detail": {"type": "string"}
    },
    "required": [
        "title",
        "description",
        "detail"
    ]
}


def generate_plan(settings, previous=None):

    items = []

    previous = previous or []

    stages = [
        "Registration and welcome",
        "Opening ceremony",
        "Main technical activity",
        "Interactive group activity",
        "Competition or presentation",
        "Awards and closing ceremony"
    ]

    times = [
        "9:00 AM",
        "10:00 AM",
        "11:00 AM",
        "1:00 PM",
        "2:30 PM",
        "4:00 PM"
    ]

    budget = float(settings["budget"]) / 6

    for i, stage in enumerate(stages):

        print(
            f"Generating activity {i + 1}/6...",
            flush=True
        )

        used = previous + [
            item["title"] for item in items
        ]

        prompt = f"""
Create one college event activity.

Event: {settings["name"]}
Category: {settings["category"]}
Venue: {settings["venue"]}
Activity purpose: {stage}
Suggested budget: INR {budget:.2f}

Avoid these titles: {used}

Return a JSON object containing:
title: Unique activity name
description: Two short sentences
detail: Estimated cost and required resources

All values must be strings.
"""

        for attempt in range(3):

            try:

                response = requests.post(
                    URL,
                    json={
                        "model": MODEL,
                        "prompt": prompt,
                        "stream": False,
                        "format": SCHEMA,
                        "options": {
                            "temperature": 0.7,
                            "num_predict": 512
                        }
                    },
                    timeout=180
                )

                response.raise_for_status()

                data = json.loads(
                    response.json()["response"]
                )

                if not isinstance(data, dict):
                    raise ValueError("Invalid JSON object")

                required = [
                    "title",
                    "description",
                    "detail"
                ]

                if not all(
                    isinstance(data.get(key), str)
                    and data[key].strip()
                    for key in required
                ):
                    raise ValueError("Missing AI fields")

                title = data["title"].strip()

                existing = {
                    str(name).strip().lower()
                    for name in used
                }

                if title.lower() in existing:

                    title = f"{stage}: {title}"

                if title.lower() in existing:

                    raise ValueError("Repeated title")

                items.append({
                    "title": title,
                    "description": data["description"],
                    "detail": data["detail"],
                    "time": times[i],
                    "date": settings["date"]
                })

                print(
                    f"Activity {i + 1} generated!",
                    flush=True
                )

                break

            except Exception as error:

                print(
                    f"Attempt {attempt + 1}: {error}",
                    flush=True
                )

                if attempt == 2:

                    raise RuntimeError(
                        f"Activity {i + 1} failed."
                    ) from error

    return items


# Test AI generator

if __name__ == "__main__":

    try:

        settings = {
            "name": "Tech Fest",
            "category": "Workshop",
            "date": "2027-01-20",
            "venue": "Auditorium",
            "budget": 10000
        }

        result = generate_plan(settings)

        print("\nAI connected successfully!")

        print(json.dumps(result, indent=4))

    except Exception as error:

        print("AI generation failed:", error)