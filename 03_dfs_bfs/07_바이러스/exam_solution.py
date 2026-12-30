# =====================================================================
#  [BOJ 2606] 바이러스 - 정답 코드
#  https://www.acmicpc.net/problem/2606
# =====================================================================

def solution(n, links):
    graph = [[] for _ in range(n + 1)]
    for a, b in links:
        graph[a].append(b)
        graph[b].append(a)

    infected = {1}
    stack = [1]  # 리스트를 스택으로 사용 (반복문 DFS)

    while stack:
        now = stack.pop()
        for nxt in graph[now]:
            if nxt not in infected:
                infected.add(nxt)
                stack.append(nxt)

    return len(infected) - 1
