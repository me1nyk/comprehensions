def flatten_even_numbers(matrix: list[list[int]]) -> list[int]:

    Flatten_list = []
    for i in matrix:
        for x in i:
            if x % 2 == 0:
                Flatten_list.append(x)
    return Flatten_list
