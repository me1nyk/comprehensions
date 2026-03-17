def build_passed_students_map(records: list[dict]) -> dict[str, int]:
    return {record["name"].strip(): record["score"] for record in records if record["score"] >= 60}