def solution(fees, records):
    answer = []
    total_time = {}
    parking = {}

    for record in records:
        time, car, status = record.split()

        hour, minute = map(int, time.split(':'))
        current_time = hour * 60 + minute

        if status == 'IN':
            parking[car] = current_time

        else:
            duration = current_time - parking[car]
            total_time[car] = total_time.get(car, 0) + duration
            del parking[car]

    for car, start_time in parking.items():
        duration = 23 * 60 + 59 - start_time
        total_time[car] = total_time.get(car, 0) + duration

    for car in sorted(total_time.keys()):
        base_time, base_fee, unit_time, unit_fee = fees

        time = total_time[car]

        if time <= base_time:
            fee = base_fee

        else:
            extra_time = time - base_time
            extra_fee = ((extra_time + unit_time - 1) // unit_time) * unit_fee
            fee = base_fee + extra_fee
        answer.append(fee)

    return answer