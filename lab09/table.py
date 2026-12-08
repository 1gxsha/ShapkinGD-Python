def row_sums(matrix):
    return [sum(row) for row in matrix]


def column_sums(matrix):
    if not matrix:
        return []
    return [sum(column) for column in zip(*matrix)]


def diagonal_pattern(size):
    matrix = []
    for row in range(size):
        before_diagonal = [2] * row
        after_diagonal = [1] * (size - row - 1)
        matrix.append(before_diagonal + [0] + after_diagonal)
    return matrix


def transform(matrix):
    return [[value + 5 if value > 0 else value for value in row] for row in matrix]
