def solution(A):
    A.sort()

    left = 0
    right = len(A) - 1
    best = float("inf")

    # Find the minimum absolute sum
    while left <= right:
        total = A[left] + A[right]
        best = min(best, abs(total))

        if total < 0:
            left += 1
        elif total > 0:
            right -= 1
        else:
            return 0

    return best
