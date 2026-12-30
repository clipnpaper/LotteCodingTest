# =====================================================================
#  [BOJ 1005] ACM Craft - 빈칸 채우기 (3칸)
#  https://www.acmicpc.net/problem/1005
#  빈칸 : __1__ 은 TODO ① 입니다. 앞뒤 밑줄까지 지우고 답을 적으세요.
#  빈칸이 아닌 코드는 그대로 두세요.
#  채점 : python check.py 2 7 -s
# =====================================================================

from collections import deque


def solution(times, rules, w):
    n = len(times)
    graph = [[] for _ in range(n + 1)]
    indegree = [0] * (n + 1)
    for x, y in rules:
        graph[x].append(y)
        # TODO ① : 누구의 선행 조건이 늘었나
        __1__

    cost = [0] + times
    done = cost[:]
    # TODO ② : 바로 지을 수 있는 건물
    queue = deque(i for i in range(1, n + 1) if __2__)

    while queue:
        x = queue.popleft()
        for y in graph[x]:
            # TODO ③ : 가장 늦은 선행을 기다림
            done[y] = __3__
            indegree[y] -= 1
            if indegree[y] == 0:
                queue.append(y)

    return done[w]
