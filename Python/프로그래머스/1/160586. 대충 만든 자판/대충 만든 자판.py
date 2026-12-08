def solution(keymap, targets):
    answer = []

    min_press = {}

    for key in keymap:
        for i, char in enumerate(key):
            if char not in min_press or min_press[char] > i + 1:
                min_press[char] = i + 1

    for target in targets:
        total = 0

        for char in target:
            if char not in min_press:
                total = -1
                break

            total += min_press[char]

        answer.append(total)

    return answer