def build_passed_students_map(records: list[dict]) -> dict[str, int]:
    DICT_who_passed = {}
    for i in records:
        if i["score"] >= 60:
            name = i['name'].strip()
            score = i['score']
            DICT_who_passed.update({name: score})

    return DICT_who_passed
