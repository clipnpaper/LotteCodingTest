# =====================================================================
#  [BOJ 1005] ACM Craft - 정답 코드
#  난이도 : 백준 골드 3
#  https://www.acmicpc.net/problem/1005
# =====================================================================

# [흐름도]
#   [준비] 인접 리스트, 진입 차수, done = 건설 시간
#      ▼
#   [큐] 진입 차수 0 인 건물
#      ▼
#   ┌▶ x = 큐에서 꺼냄 (x 는 완성 시각 확정)
#   │   x 다음 건물 y 마다
#   │       done[y] = max(done[y], done[x] + y의 시간)
#   │       진입 차수 -1
#   │       ◇ 0 이 되었는가? ── 예 ─▶ 큐에 추가
#   └──── 큐가 빌 때까지
#      ▼
#   [답] done[w]

# 위상 정렬에 쓸 큐
from collections import deque


def solution(times, rules, w):
    # 건물 수
    n = len(times)
    # graph[x] : x 가 끝나야 지을 수 있는 건물들
    graph = [[] for _ in range(n + 1)]
    # indegree[y] : 아직 안 끝난 선행 건물 수
    indegree = [0] * (n + 1)
    # 건설 규칙
    for x, y in rules:
        # x → y 방향 등록
        graph[x].append(y)
        # y 의 선행 조건 1개 추가
        indegree[y] += 1

    # 건물 번호(1부터)에 맞춰 앞에 0 추가
    cost = [0] + times
    # done[x] : x 가 완성되는 가장 빠른 시각
    done = cost[:]
    # 선행 조건이 없는 건물은 바로 착공
    queue = deque(i for i in range(1, n + 1) if indegree[i] == 0)

    # 처리할 건물이 있는 동안
    while queue:
        # 선행이 모두 끝나 완성 시각이 확정된 건물
        x = queue.popleft()
        # 그 뒤에 지을 건물들
        for y in graph[x]:
            # 여러 선행 중 가장 늦게 끝나는 것에 맞춘다
            done[y] = max(done[y], done[x] + cost[y])
            # 선행 하나가 처리됨
            indegree[y] -= 1
            # 모든 선행이 끝났다면
            if indegree[y] == 0:
                # 처리 대상에 추가
                queue.append(y)

    # 목표 건물의 완성 시각
    return done[w]
