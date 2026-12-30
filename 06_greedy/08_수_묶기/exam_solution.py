# =====================================================================
#  [BOJ 1744] 수 묶기 - 정답 코드
#  난이도 : 백준 골드 4
#  https://www.acmicpc.net/problem/1744
# =====================================================================

def solution(numbers):
    positive = sorted((x for x in numbers if x > 1), reverse=True)  # 큰 수부터
    others = sorted(x for x in numbers if x <= 0)  # 작은 수부터
    total = sum(x for x in numbers if x == 1)  # 1 은 그냥 더한다

    for group in (positive, others):
        for i in range(0, len(group) - 1, 2):
            total += group[i] * group[i + 1]
        if len(group) % 2 == 1:
            total += group[-1]  # 짝이 없는 수

    return total
