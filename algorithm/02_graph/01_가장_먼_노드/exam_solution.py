# =====================================================================
#  [PGS 49189] 가장 먼 노드 - 정답 코드
#  난이도 : 프로그래머스 Lv.3
#  https://school.programmers.co.kr/learn/courses/30/lessons/49189
# =====================================================================

# [흐름도]
#   [준비] 인접 리스트 생성, dist 전부 -1, dist[1]=0, 큐=[1]
#      ▼
#   ┌▶ ◇ 큐가 비었는가? ── 예 ──▶ [답] 최대 거리를 가진 노드 수
#   │     │아니오
#   │   now = 큐 앞에서 꺼냄
#   │   now 의 이웃 nxt 마다
#   │       ◇ 처음 방문? ── 예 ─▶ dist[nxt] = dist[now]+1, 큐에 추가
#   └──── 반복

# BFS 에 쓸 양방향 큐
from collections import deque


def solution(n, edge):
    # graph[x] : x 번 노드와 직접 연결된 노드 목록
    graph = [[] for _ in range(n + 1)]
    # 간선을 하나씩 등록
    for a, b in edge:
        # a 에서 b 로 갈 수 있다
        graph[a].append(b)
        # b 에서 a 로도 갈 수 있다
        graph[b].append(a)

    # dist[x] : 1번에서 x 까지의 최단 거리, -1 은 미방문
    dist = [-1] * (n + 1)
    # 출발 노드의 거리는 0
    dist[1] = 0
    # 탐색을 기다리는 노드들
    queue = deque([1])

    # 더 방문할 노드가 있는 동안
    while queue:
        # 가장 먼저 들어온(=가장 가까운) 노드
        now = queue.popleft()
        # 연결된 노드를 모두 확인
        for nxt in graph[now]:
            # 처음 만난 노드만 처리 (처음 만날 때가 최단 거리)
            if dist[nxt] == -1:
                # 현재 노드보다 한 칸 더 멀다
                dist[nxt] = dist[now] + 1
                # 나중에 이 노드의 이웃을 탐색
                queue.append(nxt)

    # 최댓값과 같은 거리를 가진 노드 개수
    return dist.count(max(dist))
