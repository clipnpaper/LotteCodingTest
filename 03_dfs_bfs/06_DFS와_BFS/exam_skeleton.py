# =====================================================================
#  [BOJ 1260] DFS와 BFS - 빈칸 채우기 (4칸)
#  https://www.acmicpc.net/problem/1260
#  빈칸 : __1__ 은 TODO ① 입니다. 앞뒤 밑줄까지 지우고 답을 적으세요.
#  빈칸이 아닌 코드는 그대로 두세요.
#  채점 : python check.py 3 6 -s
# =====================================================================

import sys
from collections import deque


def solution(n, edges, v):
    sys.setrecursionlimit(10000)
    graph = [[] for _ in range(n + 1)]
    for a, b in edges:
        graph[a].append(b)
        graph[b].append(a)
    for adj in graph:
        # TODO ① : 번호가 작은 것부터
        __1__

    dfs_order = []
    seen = set()

    def dfs(now):
        seen.add(now)
        dfs_order.append(now)
        for nxt in graph[now]:
            if nxt not in seen:
                # TODO ② : 재귀
                __2__

    dfs(v)

    bfs_order = []
    visited = {v}
    queue = deque([v])
    while queue:
        # TODO ③ : 큐의 앞에서
        now = __3__
        bfs_order.append(now)
        for nxt in graph[now]:
            if nxt not in visited:
                # TODO ④ : 넣기 전에 표시
                __4__
                queue.append(nxt)

    return [dfs_order, bfs_order]
