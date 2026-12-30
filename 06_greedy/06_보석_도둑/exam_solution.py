# =====================================================================
#  [BOJ 1202] 보석 도둑 - 정답 코드
#  난이도 : 백준 골드 2
#  https://www.acmicpc.net/problem/1202
# =====================================================================

import heapq


def solution(jewels, bags):
    jewels = sorted(jewels)  # 무게 오름차순
    candidates = []  # 현재 가방에 들어가는 보석의 가격 (최대 힙)
    total, i = 0, 0

    for bag in sorted(bags):
        while i < len(jewels) and jewels[i][0] <= bag:
            heapq.heappush(candidates, -jewels[i][1])  # 부호를 바꿔 최대 힙
            i += 1
        if candidates:
            total += -heapq.heappop(candidates)

    return total
