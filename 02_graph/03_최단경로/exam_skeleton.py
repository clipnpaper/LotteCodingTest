# =====================================================================
#  [BOJ 1753] 최단경로 - 빈칸 채우기 (3칸)
#  https://www.acmicpc.net/problem/1753
#  빈칸 : __1__ 은 TODO ① 입니다. 앞뒤 밑줄까지 지우고 답을 적으세요.
#  빈칸이 아닌 코드는 그대로 두세요.
#  채점 : python check.py 2 3 -s
# =====================================================================

import heapq


def solution(V, edges, k):
    graph = [[] for _ in range(V + 1)]
    for u, v, w in edges:
        graph[u].append((v, w))

    INF = float("inf")
    dist = [INF] * (V + 1)
    dist[k] = 0
    heap = [(0, k)]

    while heap:
        # TODO ① : 가장 가까운 것 꺼내기
        d, now = __1__
        # TODO ② : 이미 낡은 정보라면
        if __2__:
            continue
        for nxt, w in graph[now]:
            cost = d + w
            if cost < dist[nxt]:
                dist[nxt] = cost
                # TODO ③ : 갱신된 정점을 다시 후보로
                __3__

    return [d if d != INF else "INF" for d in dist[1:]]
