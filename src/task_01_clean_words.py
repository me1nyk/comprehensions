def clean_words(words: list[str]) -> list[str]:
    list1 = [word.strip().lower() for word in words if len(word.strip().lower()) > 0]
    return list1
    """
    Clean and filter a list of words using list comprehension.

    Rules:
    - Strip whitespace from each word
    - Convert each word to lowercase
    - Keep only words that are not empty after stripping

    Args:
        words: A list of strings that may contain leading/trailing spaces

    Returns:
        A new list with cleaned, lowercase, non-empty words

    Example:
        >>> clean_words([" Hello ", "WORLD", "   ", " Python "])
        ["hello", "world", "python"]
    """
    raise NotImplementedError("Implement this function using list comprehension")
