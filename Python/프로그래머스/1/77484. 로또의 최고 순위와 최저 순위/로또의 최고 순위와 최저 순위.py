def solution(lottos, win_nums):
    match_count = len(set(lottos) & set(win_nums))
    zero_count = lottos.count(0)
    max_rank = 7 - (match_count + zero_count)
    min_rank = 7 - match_count

    return [min(max_rank, 6), min(min_rank, 6)]