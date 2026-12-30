# =====================================================================
#  [BOJ 1916] 최소비용 구하기 - 정답 코드
#  난이도 : 백준 골드 5
#  https://www.acmicpc.net/problem/1916
# =====================================================================

import heapq


def solution(n, buses, start, end):
    graph = [[] for _ in range(n + 1)]
    for u, v, cost in buses:
        graph[u].append((v, cost))

    dist = [float("inf")] * (n + 1)
    dist[start] = 0
    heap = [(0, start)]

    while heap:
        d, now = heapq.heappop(heap)
        if now == end:
            return d
        if d > dist[now]:
            continue  # 더 좋은 경로가 이미 처리됨
        for nxt, cost in graph[now]:
            if d + cost < dist[nxt]:
                dist[nxt] = d + cost
                heapq.heappush(heap, (dist[nxt], nxt))

    return dist[end]
