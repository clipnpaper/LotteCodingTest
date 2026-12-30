# =====================================================================
#  [BOJ 1854] K번째 최단경로 찾기 - 정답 코드
#  난이도 : 백준 플래티넘 4
#  https://www.acmicpc.net/problem/1854
# =====================================================================

import heapq


def solution(n, edges, k):
    graph = [[] for _ in range(n + 1)]
    for a, b, c in edges:
        graph[a].append((b, c))

    best = [[] for _ in range(n + 1)]  # 정점별 짧은 거리 k개 (최대 힙)
    best[1].append(0)
    heap = [(0, 1)]

    while heap:
        d, now = heapq.heappop(heap)
        for nxt, c in graph[now]:
            cost = d + c
            if len(best[nxt]) < k:
                heapq.heappush(best[nxt], -cost)
                heapq.heappush(heap, (cost, nxt))
            elif cost < -best[nxt][0]:  # 현재 k번째보다 짧으면 교체
                heapq.heapreplace(best[nxt], -cost)
                heapq.heappush(heap, (cost, nxt))

    return [-h[0] if len(h) == k else -1 for h in best[1:]]
