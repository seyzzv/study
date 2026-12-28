def solution(data, ext, val_ext, sort_by):
    columns = ["code", "date", "maximum", "remain"]

    ext_idx = columns.index(ext)
    sort_idx = columns.index(sort_by)

    answer = [row for row in data if row[ext_idx] < val_ext]
    answer.sort(key=lambda x: x[sort_idx])

    return answer