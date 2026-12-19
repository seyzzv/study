def solution(record):
    answer = []
    nickname = {}
    result = []

    for r in record:
        data = r.split()
        command = data[0]
        uid = data[1]

        if command == "Enter":
            nickname[uid] = data[2]
            result.append((uid, "님이 들어왔습니다."))

        elif command == "Leave":
            result.append((uid, "님이 나갔습니다."))

        elif command == "Change":
            nickname[uid] = data[2]

    for uid, message in result:
        answer.append(nickname[uid] + message)

    return answer