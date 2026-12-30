def solution(diffs, times, limit):
    left = 1
    right = max(diffs)

    while left <= right:
        mid = (left + right) // 2
        total = 0

        for i in range(len(diffs)):
            if diffs[i] <= mid:
                total += times[i]
            else:
                total += (diffs[i] - mid) * (times[i] + times[i - 1]) + times[i]

            if total > limit:
                break

        if total <= limit:
            right = mid - 1
        else:
            left = mid + 1

    return left