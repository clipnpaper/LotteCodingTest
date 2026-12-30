# =====================================================================
#  [BOJ 1753] 최단경로 - 정답 코드
#  난이도 : 백준 골드 4
#  https://www.acmicpc.net/problem/1753
# =====================================================================

import heapq


def solution(V, edges, k):
    graph = [[] for _ in range(V + 1)]
    for u, v, w in edges:
        graph[u].append((v, w))  # 방향 그래프

    INF = float("inf")
    dist = [INF] * (V + 1)
    dist[k] = 0
    heap = [(0, k)]  # (거리, 정점) : 거리가 앞에 있어야 거리순으로 꺼내진다

    while heap:
        d, now = heapq.heappop(heap)
        if d > dist[now]:
            continue
        for nxt, w in graph[now]:
            cost = d + w
            if cost < dist[nxt]:
                dist[nxt] = cost
                heapq.heappush(heap, (cost, nxt))

    return [d if d != INF else "INF" for d in dist[1:]]
