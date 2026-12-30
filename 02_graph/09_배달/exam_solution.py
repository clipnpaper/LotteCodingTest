# =====================================================================
#  [PGS 12978] 배달 - 정답 코드
#  난이도 : 프로그래머스 Lv.2
#  https://school.programmers.co.kr/learn/courses/30/lessons/12978
# =====================================================================

import heapq


def solution(N, road, K):
    graph = [[] for _ in range(N + 1)]
    for a, b, c in road:
        graph[a].append((b, c))
        graph[b].append((a, c))  # 양방향

    dist = [float("inf")] * (N + 1)
    dist[1] = 0
    heap = [(0, 1)]

    while heap:
        d, now = heapq.heappop(heap)
        if d > dist[now]:
            continue
        for nxt, c in graph[now]:
            if d + c < dist[nxt]:
                dist[nxt] = d + c
                heapq.heappush(heap, (dist[nxt], nxt))

    return sum(1 for d in dist[1:] if d <= K)
