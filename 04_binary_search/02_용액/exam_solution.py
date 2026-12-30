# =====================================================================
#  [BOJ 2467] 용액 - 정답 코드
#  난이도 : 백준 골드 5
#  https://www.acmicpc.net/problem/2467
# =====================================================================

from bisect import bisect_left


def solution(values):
    n = len(values)
    best = float("inf")  # 지금까지의 |합| 최솟값
    answer = []

    for i in range(n - 1):
        x = values[i]
        j = bisect_left(values, -x, i + 1)  # -x 가 들어갈 위치 (i 뒤에서만)
        for k in (j - 1, j):  # 바로 앞과 그 위치를 확인
            if i < k < n and abs(x + values[k]) < best:
                best = abs(x + values[k])
                answer = [x, values[k]]

    return answer
