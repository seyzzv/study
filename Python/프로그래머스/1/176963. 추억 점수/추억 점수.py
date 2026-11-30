def solution(name, yearning, photo):
    answer = []
    
    score = dict(zip(name, yearning))
    
    for people in photo:
        total = 0
        for person in people:
            total += score.get(person, 0)
        answer.append(total)
    
    return answer