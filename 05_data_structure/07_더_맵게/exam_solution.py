# =====================================================================
#  [PGS 42626] 더 맵게 - 정답 코드
#  난이도 : 프로그래머스 Lv.2
#  https://school.programmers.co.kr/learn/courses/30/lessons/42626
# =====================================================================

import heapq


def solution(scoville, K):
    heap = list(scoville)
    heapq.heapify(heap)
    count = 0

    while heap[0] < K:
        if len(heap) < 2:
            return -1  # 더 섞을 수 없음
        first = heapq.heappop(heap)
        second = heapq.heappop(heap)
        heapq.heappush(heap, first + second * 2)
        count += 1

    return count
