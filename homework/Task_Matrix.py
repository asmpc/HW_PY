from collections import deque

def path_exists(matrix):
    is_empty = True

    for row in matrix:
        if len(row) > 0:
            is_empty = False
            break

    if is_empty:
        raise ValueError("Матрица пустая")

    # if len(matrix) == 0 or all(len(row) == 0 for row in matrix):
    #     raise ValueError("Матрица пустая")

    for row in matrix:
        if len(row) != len(matrix):
            raise ValueError("Матрица не квадратная")
    if matrix[0][0] == 0 or matrix[-1][-1] == 0:
        return False

    queue = deque()
    queue.append((0, 0))
    visited = {(0, 0)}
    while queue:
        row, col = queue.popleft()
        if row == len(matrix) - 1 and col == len(matrix) - 1:
            return True
        for next_row, next_col in (
                (row + 1, col),
                (row - 1, col),
                (row, col + 1),
                (row, col - 1),
            ):
            if (
                    next_row <0
                    or next_row >= len(matrix)
                    or next_col <0
                    or next_col >= len(matrix[next_row])
            ):
                continue
            if matrix[next_row][next_col] == 1 and (next_row, next_col) not in visited:
                queue.append((next_row, next_col))
                visited.add((next_row, next_col))
    return False

try:
    n  = int(input('введите число строк:'))
    matrix = []
    for _ in range(n):
        matrix.append(list(map(int, input().split())))

    result = path_exists(matrix)
    if result:
        print("YES")
    else:
        print("NO")
except ValueError as e:
    print(f"Ошибка: {e}")
