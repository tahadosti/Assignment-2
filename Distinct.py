def solution(A):
    A.sort()
    count = 0

    # Count unique values
    for i in range(len(A)):
        if i == 0 or A[i] != A[i - 1]:
            count += 1

    return count
