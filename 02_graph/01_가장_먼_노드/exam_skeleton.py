# =====================================================================
#  [PGS 49189] 가장 먼 노드 - 빈칸 채우기 (4칸)
#  https://school.programmers.co.kr/learn/courses/30/lessons/49189
#  빈칸 : __1__ 은 TODO ① 입니다. 앞뒤 밑줄까지 지우고 답을 적으세요.
#  빈칸이 아닌 코드는 그대로 두세요.
#  채점 : python check.py 2 1 -s
# =====================================================================

from collections import deque


def solution(n, edge):
    graph = [[] for _ in range(n + 1)]
    for a, b in edge:
        graph[a].append(b)
        # TODO ① : 양방향 간선입니다
        __1__

    dist = [-1] * (n + 1)
    dist[1] = 0
    queue = deque([1])

    while queue:
        # TODO ② : 먼저 넣은 것을 먼저 꺼내기
        now = __2__
        for nxt in graph[now]:
            if dist[nxt] == -1:
                # TODO ③ : 한 칸 더 멀어짐
                dist[nxt] = __3__
                queue.append(nxt)

    # TODO ④ : 최댓값이 몇 개인지
    return __4__
