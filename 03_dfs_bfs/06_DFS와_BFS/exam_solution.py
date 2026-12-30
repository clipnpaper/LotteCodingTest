# =====================================================================
#  [BOJ 1260] DFS와 BFS - 정답 코드
#  난이도 : 백준 실버 2
#  https://www.acmicpc.net/problem/1260
# =====================================================================

# [흐름도]
#   [준비] 인접 리스트를 번호순 정렬
#      ▼
#   [DFS] dfs(v): 방문 기록 → 작은 번호 이웃부터 재귀
#      ▼
#   [BFS] 큐=[v]
#      ┌▶ now 꺼내 기록
#      │   미방문 이웃을 표시하고 큐에 추가
#      └── 큐가 빌 때까지
#      ▼
#   [답] [DFS 순서, BFS 순서]

# 재귀 한도 조절용
import sys
# BFS 큐
from collections import deque


def solution(n, edges, v):
    # 깊은 재귀에 대비
    sys.setrecursionlimit(10000)
    # 인접 리스트
    graph = [[] for _ in range(n + 1)]
    # 간선 입력
    for a, b in edges:
        # a → b
        graph[a].append(b)
        # b → a
        graph[b].append(a)
    # 모든 정점의 이웃 목록을
    for adj in graph:
        # 작은 번호가 먼저 오도록 정렬
        adj.sort()

    # DFS 방문 순서
    dfs_order = []
    # DFS 방문 여부
    seen = set()

    # now 부터 깊이 우선 탐색
    def dfs(now):
        # 방문 표시
        seen.add(now)
        # 방문 순서 기록
        dfs_order.append(now)
        # 작은 번호부터
        for nxt in graph[now]:
            # 아직 안 갔다면
            if nxt not in seen:
                # 바로 파고든다
                dfs(nxt)

    # DFS 시작
    dfs(v)

    # BFS 방문 순서
    bfs_order = []
    # BFS 는 별도의 방문 기록 사용
    visited = {v}
    # 시작 정점을 큐에
    queue = deque([v])
    # 큐가 빌 때까지
    while queue:
        # 가장 먼저 들어온 정점
        now = queue.popleft()
        # 꺼낸 순서가 방문 순서
        bfs_order.append(now)
        # 이웃 확인
        for nxt in graph[now]:
            # 처음 보는 정점
            if nxt not in visited:
                # 큐에 넣기 전에 표시해 중복 방지
                visited.add(nxt)
                # 다음 차례를 위해 대기
                queue.append(nxt)

    # 두 순서를 함께 반환
    return [dfs_order, bfs_order]
