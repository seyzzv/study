def solution(n, arr1, arr2):
    answer = []

    for i in range(n):
        row = arr1[i] | arr2[i]
        binary = format(row, '0{}b'.format(n))
        answer.append(binary.replace('1', '#').replace('0', ' '))

    return answer