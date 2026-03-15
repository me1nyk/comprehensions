def clean_words(words: list[str]) -> list[str]:
    new_list = []
    for i in words:
        i = i.strip()
        if i != '':
            i = i.lower()
            new_list.append(i)
    return new_list
