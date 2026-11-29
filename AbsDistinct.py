def solution(A):
    values = set()

    # Store unique absolute values
    for number in A:
        values.add(abs(number))

    return len(values)
