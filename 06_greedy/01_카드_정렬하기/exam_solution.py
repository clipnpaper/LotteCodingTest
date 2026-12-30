# =====================================================================
#  [BOJ 1715] 카드 정렬하기 - 정답 코드
#  난이도 : 백준 골드 4
#  https://www.acmicpc.net/problem/1715
# =====================================================================

import heapq


def solution(cards):
    heap = list(cards)
    heapq.heapify(heap)
    total = 0

    while len(heap) > 1:
        merged = heapq.heappop(heap) + heapq.heappop(heap)  # 가장 작은 두 묶음
        total += merged
        heapq.heappush(heap, merged)

    return total
