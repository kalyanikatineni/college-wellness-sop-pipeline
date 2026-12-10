
import json
import re


REQUIRED_FIELDS = [
    "chapter_id",
    "title",
    "content"
]


def validate_json_response(response):

    try:
        data = json.loads(response)

    except json.JSONDecodeError:
        return False, ["Invalid or incomplete JSON"]

    if not isinstance(data, dict):
        return False, ["Response must be a JSON object"]

    missing = [
        field for field in REQUIRED_FIELDS
        if not data.get(field)
    ]

    if missing:
        return False, [
            "Missing required fields: " + ", ".join(missing)
        ]

    return True, []


def validate_content(content):

    issues = []

    if not content or not content.strip():
        issues.append("Content is empty")

    placeholders = re.findall(
        r"\[[^\]]*(INSERT|TODO|TBD|PLACEHOLDER)[^\]]*\]",
        content,
        re.IGNORECASE
    )

    if placeholders:
        issues.append("Unresolved placeholders found")

    if len(content.split()) < 25:
        issues.append("Content is too short")

    return issues
