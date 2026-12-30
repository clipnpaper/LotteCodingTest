# =====================================================================
#  [BOJ 1927] 최소 힙 - 정답 코드
#  난이도 : 백준 실버 2
#  https://www.acmicpc.net/problem/1927
# =====================================================================

import heapq


def solution(ops):
    heap = []
    answer = []
    for x in ops:
        if x == 0:
            # 비어 있으면 0, 아니면 최솟값
            answer.append(heapq.heappop(heap) if heap else 0)
        else:
            heapq.heappush(heap, x)
    return answer
