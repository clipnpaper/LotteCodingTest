# =====================================================================
#  [BOJ 1260] DFS와 BFS - 정답 코드
#  난이도 : 백준 실버 2
#  https://www.acmicpc.net/problem/1260
# =====================================================================

import sys
from collections import deque


def solution(n, edges, v):
    sys.setrecursionlimit(10000)  # 정점 1000개 일직선에도 안전하게
    graph = [[] for _ in range(n + 1)]
    for a, b in edges:
        graph[a].append(b)
        graph[b].append(a)
    for adj in graph:
        adj.sort()

    dfs_order = []
    seen = set()

    def dfs(now):
        seen.add(now)
        dfs_order.append(now)
        for nxt in graph[now]:
            if nxt not in seen:
                dfs(nxt)

    dfs(v)

    bfs_order = []
    visited = {v}
    queue = deque([v])
    while queue:
        now = queue.popleft()
        bfs_order.append(now)
        for nxt in graph[now]:
            if nxt not in visited:
                visited.add(nxt)
                queue.append(nxt)

    return [dfs_order, bfs_order]
