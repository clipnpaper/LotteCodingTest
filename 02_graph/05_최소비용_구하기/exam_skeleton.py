# =====================================================================
#  [BOJ 1916] 최소비용 구하기 - 빈칸 채우기 (3칸)
#  https://www.acmicpc.net/problem/1916
#  빈칸 : __1__ 은 TODO ① 입니다. 앞뒤 밑줄까지 지우고 답을 적으세요.
#  빈칸이 아닌 코드는 그대로 두세요.
#  채점 : python check.py 2 5 -s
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
        # TODO ① : 목적지를 꺼냈다면 확정
        if __1__:
            return d
        if d > dist[now]:
            continue
        for nxt, cost in graph[now]:
            # TODO ② : 더 싸게 갈 수 있는가
            if __2__:
                # TODO ③ : 새 비용
                dist[nxt] = __3__
                heapq.heappush(heap, (dist[nxt], nxt))

    return dist[end]
