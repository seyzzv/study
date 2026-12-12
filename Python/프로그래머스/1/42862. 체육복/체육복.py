def solution(n, lost, reserve):
    answer = 0

    lost_only = set(lost) - set(reserve)
    reserve_only = set(reserve) - set(lost)

    for student in sorted(lost_only):
        if student - 1 in reserve_only:
            reserve_only.remove(student - 1)
            lost_only.remove(student)

        elif student + 1 in reserve_only:
            reserve_only.remove(student + 1)
            lost_only.remove(student)

    answer = n - len(lost_only)

    return answer