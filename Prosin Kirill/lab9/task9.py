import math

def main():
    threshold = 60
    levels = [34.5, 62, 60, 65.5, 36, 82, 33.5, 60, 63, 66]
    # threshold = int(input())
    # levels = [int(part) for part in input().split()]
    analyze(levels, threshold)

def analyze(levels, threshold):
    Max = levels[0]
    Min = levels[0]
    S = 0
    S_f = 0
    loud_s = 0
    first_loud_s = -1
    last_loud_s = -1
    curr_start = 0
    curr_len = 0
    best_start = 0
    best_end = 0
    max_len = 0
    fragments = []
    for index in range(0, len(levels)):
        if levels[index] > Max:
            Max = levels[index]
        if levels[index] < Min:
            Min = levels[index]
        S += 10 ** (levels[index] / 10)
        if levels[index] >= threshold:
            if first_loud_s < 0:
                first_loud_s = index
            last_loud_s = index
            loud_s += 1
            if curr_len == 0:
                curr_start = index
            curr_len += 1
            if curr_len > max_len:
                fragments.append(levels[index])
                max_len = curr_len
                best_start = curr_start
                best_end = index
        else:
            curr_len = 0
    for i in fragments:
        S_f += 10 ** (i / 10)
    L_eq_f = 10 * math.log10(S_f / len(fragments))
    L_eq = 10 * math.log10(S / len(levels))
    print(f"Уровень: от {Min:.1f} до {Max:.1f} дБ \n"
          f"Эквивалентный уровень записи: {L_eq:.1f} дБ \n"
          f"Громких секунд: {loud_s} \n"
          f"Первая громкая секунда: {first_loud_s} \n"
          f"Последняя громкая секунда: {last_loud_s} \n"
          f"Самый длинный фрагмент: {best_start} - {best_end} \n"
          f"Эквивалентный уровень фрагмента: {L_eq_f:.1f} дБ")
main()