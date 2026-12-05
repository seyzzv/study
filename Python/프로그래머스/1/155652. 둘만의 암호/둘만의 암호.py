def solution(s, skip, index):
    answer = ''
    
    alphabet = [chr(i) for i in range(ord('a'), ord('z') + 1) if chr(i) not in skip]
    
    for char in s:
        new_idx = (alphabet.index(char) + index) % len(alphabet)
        answer += alphabet[new_idx]
    
    return answer