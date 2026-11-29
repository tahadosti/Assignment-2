def solution(A):
    A.sort()

    # Product of three largest numbers
    p1 = A[-1] * A[-2] * A[-3]

    # Consider two negative numbers
    p2 = A[0] * A[1] * A[-1]

    return max(p1, p2)
