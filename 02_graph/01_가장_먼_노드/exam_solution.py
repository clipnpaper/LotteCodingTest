# =====================================================================
#  [PGS 49189] 가장 먼 노드 - 정답 코드
#  난이도 : 프로그래머스 Lv.3
#  https://school.programmers.co.kr/learn/courses/30/lessons/49189
# =====================================================================

from collections import deque


def solution(n, edge):
    # 인접 리스트 (노드 번호가 1부터라 n+1 칸)
    graph = [[] for _ in range(n + 1)]
    for a, b in edge:
        graph[a].append(b)
        graph[b].append(a)

    dist = [-1] * (n + 1)  # -1 : 아직 방문 안 함
    dist[1] = 0
    queue = deque([1])

    while queue:
        now = queue.popleft()
        for nxt in graph[now]:
            if dist[nxt] == -1:
                dist[nxt] = dist[now] + 1
                queue.append(nxt)

    return dist.count(max(dist))
