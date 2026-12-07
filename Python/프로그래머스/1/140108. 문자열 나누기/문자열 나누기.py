def solution(s):
    answer = 0
    same = 0
    diff = 0
    x = ''

    for i in s:
        if same == diff:
            answer += 1
            x = i
            same = 0
            diff = 0

        if i == x:
            same += 1
        else:
            diff += 1

    return answer