# =====================================================================
#  [BOJ 1005] ACM Craft - 정답 코드
#  난이도 : 백준 골드 3
#  https://www.acmicpc.net/problem/1005
# =====================================================================

from collections import deque


def solution(times, rules, w):
    n = len(times)
    graph = [[] for _ in range(n + 1)]
    indegree = [0] * (n + 1)  # 남은 선행 건물 수
    for x, y in rules:
        graph[x].append(y)
        indegree[y] += 1

    cost = [0] + times
    done = cost[:]  # 선행이 없으면 건설 시간이 곧 완성 시각
    queue = deque(i for i in range(1, n + 1) if indegree[i] == 0)

    while queue:
        x = queue.popleft()
        for y in graph[x]:
            done[y] = max(done[y], done[x] + cost[y])
            indegree[y] -= 1
            if indegree[y] == 0:  # 선행 건물이 모두 끝남
                queue.append(y)

    return done[w]
