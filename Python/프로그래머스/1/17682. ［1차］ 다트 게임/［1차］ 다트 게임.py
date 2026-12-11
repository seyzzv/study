def solution(dartResult):
    scores = []
    num = ""

    for char in dartResult:
        if char.isdigit():
            num += char

        elif char in "SDT":
            score = int(num)

            if char == "S":
                score **= 1
            elif char == "D":
                score **= 2
            elif char == "T":
                score **= 3

            scores.append(score)
            num = ""

        elif char == "*":
            scores[-1] *= 2

            if len(scores) > 1:
                scores[-2] *= 2

        elif char == "#":
            scores[-1] *= -1

    return sum(scores)