def solution(places):
    answer = []
    directions = [(-1, 0), (1, 0), (0, -1), (0, 1)]

    for place in places:
        safe = 1

        for r in range(5):
            for c in range(5):
                if place[r][c] != 'P':
                    continue

                for dr, dc in directions:
                    nr = r + dr
                    nc = c + dc

                    if nr < 0 or nr >= 5 or nc < 0 or nc >= 5:
                        continue

                    if place[nr][nc] == 'P':
                        safe = 0
                        break

                    if place[nr][nc] == 'O':
                        for ddr, ddc in directions:
                            nnr = nr + ddr
                            nnc = nc + ddc

                            if nnr == r and nnc == c:
                                continue

                            if nnr < 0 or nnr >= 5 or nnc < 0 or nnc >= 5:
                                continue

                            if place[nnr][nnc] == 'P':
                                safe = 0
                                break

                        if safe == 0:
                            break

                if safe == 0:
                    break

            if safe == 0:
                break

        answer.append(safe)

    return answer