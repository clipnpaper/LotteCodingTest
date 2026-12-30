# =====================================================================
#  [PGS 12978] 배달 - 빈칸 채우기 (4칸)
#  https://school.programmers.co.kr/learn/courses/30/lessons/12978
#  빈칸 : __1__ 은 TODO ① 입니다. 앞뒤 밑줄까지 지우고 답을 적으세요.
#  빈칸이 아닌 코드는 그대로 두세요.
#  채점 : python check.py 2 9 -s
# =====================================================================

import heapq


def solution(N, road, K):
    graph = [[] for _ in range(N + 1)]
    for a, b, c in road:
        graph[a].append((b, c))
        graph[b].append((a, c))

    dist = [float("inf")] * (N + 1)
    # TODO ① : 출발지까지의 시간
    dist[1] = __1__
    heap = [(0, 1)]

    while heap:
        d, now = heapq.heappop(heap)
        if d > dist[now]:
            continue
        for nxt, c in graph[now]:
            if d + c < dist[nxt]:
                # TODO ② : 거리 갱신
                __2__
                # TODO ③ : (무엇, 무엇) 순서에 주의
                heapq.heappush(heap, __3__)

    # TODO ④ : '이하'
    return sum(1 for d in dist[1:] if __4__)
