def flatten_even_numbers(matrix: list[list[int]]) -> list[int]:
    return [num for row in matrix for num in row if num % 2 == 0]